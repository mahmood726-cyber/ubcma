"""Speed-ups that do not change any estimator (added 9 December 2026).

1. UBCMA: the penalised likelihood of ubcma.model / ubcma.inference compiled with numba,
   with scipy's own forward-difference gradient (step 1e-8) evaluated inside the compiled code.
   Start points, optimiser, tolerances and the profile-likelihood search are those of the
   original code. Only the case used in the simulations is covered (three quality indicators,
   no moderators, no design terms).
2. Henmi-Copas and p-curve: scipy.stats distribution objects replaced by the scipy.special
   functions they call.
3. Step selection model and p-uniform*-type: their log-likelihoods compiled with numba, calling
   scipy's own ndtr; optimiser, start values, tolerances and interval construction are unchanged.

validate_fast.py compares both with the original code on the saved held-out data sets.
"""
import ctypes

import numpy as np
from numba import njit
from numba.extending import get_cython_function_address
from scipy.optimize import minimize
from scipy.special import ndtr, ndtri, gammainc
from scipy.stats import chi2

from ubcma import modern_comparators as MC
from ubcma import robust_methods as RM
from ubcma.model import UBCMAFit, dersimonian_laird, weighted_meta_regression
from ubcma import simulation_study as SS

_LOG2PI = float(np.log(2.0 * np.pi))
_SQRT2PI = float(np.sqrt(2.0 * np.pi))


# --------------------------------------------------------------------------- shims
class _Norm:
    @staticmethod
    def cdf(x, loc=0.0, scale=1.0):
        return ndtr((x - loc) / scale)

    @staticmethod
    def sf(x, loc=0.0, scale=1.0):
        return ndtr(-((x - loc) / scale))

    @staticmethod
    def pdf(x, loc=0.0, scale=1.0):
        z = (x - loc) / scale
        return np.exp(-z ** 2 / 2.0) / _SQRT2PI / scale

    @staticmethod
    def logpdf(x, loc=0.0, scale=1.0):
        z = (x - loc) / scale
        return -z ** 2 / 2.0 - np.log(_SQRT2PI) - np.log(scale)

    @staticmethod
    def ppf(q):
        return ndtri(q)


class _Gamma:
    @staticmethod
    def cdf(q, a, scale=1.0):
        return gammainc(a, q / scale)


# --------------------------------------------------------------------------- UBCMA kernel
@njit(cache=False, fastmath=False)
def _nll(p, y, se, pz, Q, ghx, ghw):
    k = y.shape[0]
    nq = ghx.shape[0]
    mu = p[0]
    g0, g1, g2, g3 = p[4], p[5], p[6], p[7]
    tau1 = np.exp(min(max(p[11], -20.0), 20.0))
    tau2 = tau1 + np.exp(min(max(p[12], -20.0), 20.0))
    wm = 1.0 / (1.0 + np.exp(-p[13]))
    lw1 = np.log(wm + 1e-12)
    lw2 = np.log(1.0 - wm + 1e-12)
    sqrt2 = np.sqrt(2.0)
    sqrtpi = np.sqrt(np.pi)
    total = 0.0
    for i in range(k):
        loc = mu + (Q[i, 0] * p[1] + Q[i, 1] * p[2] + Q[i, 2] * p[3])
        qt = Q[i, 0] * p[8] + Q[i, 1] * p[9] + Q[i, 2] * p[10]
        s = se[i]
        s2 = s * s
        sd1 = np.sqrt(s2 + tau1 * tau1)
        sd2 = np.sqrt(s2 + tau2 * tau2)
        z1 = (y[i] - loc) / max(sd1, 1e-9)
        z2 = (y[i] - loc) / max(sd2, 1e-9)
        a = lw1 + (-0.5 * _LOG2PI - np.log(max(sd1, 1e-9)) - 0.5 * z1 * z1)
        b = lw2 + (-0.5 * _LOG2PI - np.log(max(sd2, 1e-9)) - 0.5 * z2 * z2)
        m = max(a, b)
        logdens = m + np.log1p(np.exp(min(a, b) - m))
        se_c = max(s, 1e-9)
        z = y[i] / se_c
        sig = 1.0 / (1.0 + np.exp(-(6.0 * (abs(z) - 1.96))))
        direc = np.tanh(z / 1.5)
        lin = g0 + g1 * sig + g2 * pz[i] + g3 * direc + qt
        pobs = min(max(1.0 / (1.0 + np.exp(-lin)), 1e-9), 1.0 - 1e-9)
        e1 = 0.0
        e2 = 0.0
        for c in range(2):
            sd = sd1 if c == 0 else sd2
            acc = 0.0
            for j in range(nq):
                node = loc + sqrt2 * sd * ghx[j]
                zz = node / se_c
                sg = 1.0 / (1.0 + np.exp(-(6.0 * (abs(zz) - 1.96))))
                dr = np.tanh(zz / 1.5)
                ln = g0 + g1 * sg + g2 * pz[i] + g3 * dr + qt
                acc += ghw[j] * min(max(1.0 / (1.0 + np.exp(-ln)), 1e-9), 1.0 - 1e-9)
            if c == 0:
                e1 = acc / sqrtpi
            else:
                e2 = acc / sqrtpi
        nrm = max(wm * e1 + (1.0 - wm) * e2, 1e-9)
        total += logdens + np.log(pobs) - np.log(nrm)
    prior = (-0.5 * (mu / 2.5) ** 2
             - 0.5 * ((p[1] / 0.75) ** 2 + (p[2] / 0.75) ** 2 + (p[3] / 0.75) ** 2)
             - 0.5 * (g0 * g0 + g1 * g1 + g2 * g2 + g3 * g3)
             - 0.5 * ((p[8] / 0.75) ** 2 + (p[9] / 0.75) ** 2 + (p[10] / 0.75) ** 2)
             - 0.5 * ((tau1 / 0.5) ** 2 + (tau2 / 1.0) ** 2)
             - 0.5 * ((wm - 0.8) / 0.2) ** 2)
    return -(total + prior)


@njit(cache=False, fastmath=False)
def _value_grad(p, first, y, se, pz, Q, ghx, ghw):
    """f and forward-difference gradient with respect to p[first:]."""
    f0 = _nll(p, y, se, pz, Q, ghx, ghw)
    g = np.empty(p.shape[0] - first)
    x = p.copy()
    for i in range(first, p.shape[0]):
        old = x[i]
        h = 1e-8
        if (old + h) - old == 0.0:
            h = 1.4901161193847656e-08 * (1.0 if old >= 0 else -1.0) * max(1.0, abs(old))
        x[i] = old + h
        g[i - first] = (_nll(x, y, se, pz, Q, ghx, ghw) - f0) / ((old + h) - old)
        x[i] = old
    return f0, g


def fast_ubcma(data, n_restarts=5, maxiter=60):
    """Same steps as _run_method('ubcma', ...): fit, then profile-likelihood interval."""
    nan = {"mu_hat": float("nan"), "ci_low": float("nan"), "ci_high": float("nan"), "converged": False}
    try:
        if data.n_studies < 4:
            return nan
        assert data.quality.shape[1] == 3 and data.moderators.shape[1] == 0 and data.design.shape[1] == 0
        fitter = UBCMAFit(n_restarts=n_restarts, maxiter=maxiter)
        y = np.ascontiguousarray(data.y, float)
        se = np.ascontiguousarray(data.se, float)
        Q = np.ascontiguousarray(data.quality, float)
        prec = 1.0 / se
        pz = (prec - prec.mean()) / max(prec.std(ddof=0), 1e-9)
        args = (y, se, pz, Q, fitter._gh_x, fitter._gh_w)

        start = fitter._build_start(data)
        rng = np.random.default_rng(fitter.restart_seed)
        starts = [start] + fitter._latin_hypercube_starts(fitter.n_restarts, len(start), data, rng)
        results = [minimize(lambda x: _value_grad(x, 0, *args), s, jac=True, method="L-BFGS-B",
                            options={"maxiter": maxiter, "ftol": 1e-4}) for s in starts]
        best = results[int(np.argmin([r.fun for r in results]))]

        # reconstruct the raw vector exactly as inference._reconstruct_raw_params does
        p = best.x
        tau1 = float(np.exp(np.clip(p[11], -20.0, 20.0)))
        tau2 = tau1 + float(np.exp(np.clip(p[12], -20.0, 20.0)))
        wm = float(1.0 / (1.0 + np.exp(-p[13])))
        w = np.clip(wm, 1e-9, 1.0 - 1e-9)
        mle = p.copy()
        mle[11] = np.log(np.maximum(tau1, 1e-9))
        mle[12] = np.log(np.maximum(tau2 - tau1, 1e-9))
        mle[13] = np.log(w / (1.0 - w))
        mle_mu = float(p[0])
        mle_obj = float(_nll(mle, *args))
        threshold = mle_obj + 0.5 * float(chi2.ppf(0.95, df=1))
        step_se = float(weighted_meta_regression(y, se)["intercept_se"])
        if not np.isfinite(step_se) or step_se <= 0:
            step_se = 0.2
        full = mle.copy()

        def boundary(direction):
            last = mle[1:].copy()

            def profile_at(mu_val):
                nonlocal last
                full[0] = mu_val

                def f(nu):
                    full[0] = mu_val
                    full[1:] = nu
                    return _value_grad(full, 1, *args)

                res = minimize(f, last, jac=True, method="L-BFGS-B", options={"maxiter": 20, "ftol": 1e-3})
                last = res.x.copy()
                return float(res.fun)

            half = 5.0 * step_se
            b_mu = mle_mu + direction * half
            b_val = profile_at(b_mu)
            for _ in range(5):
                if b_val >= threshold:
                    break
                half *= 2.0
                b_mu = mle_mu + direction * half
                b_val = profile_at(b_mu)
            if b_val < threshold:
                return float("inf") if direction > 0 else float("-inf")
            lo_mu, hi_mu = mle_mu, b_mu
            for _ in range(20):
                if abs(hi_mu - lo_mu) < 1e-4:
                    break
                mid = 0.5 * (lo_mu + hi_mu)
                if profile_at(mid) < threshold:
                    lo_mu = mid
                else:
                    hi_mu = mid
            return float(0.5 * (lo_mu + hi_mu))

        hi = boundary(+1.0)
        lo = boundary(-1.0)
        if np.isfinite(lo) and np.isfinite(hi) and lo > hi:
            lo, hi = hi, lo
        return {"mu_hat": mle_mu, "ci_low": lo, "ci_high": hi, "converged": bool(best.success)}
    except Exception:
        return nan


# --------------------------------------------------------------------------- selection models
_addr = None
for _name in ("__pyx_fuse_1ndtr", "__pyx_fuse_0ndtr", "ndtr"):
    try:
        _a = get_cython_function_address("scipy.special.cython_special", _name)
    except ValueError:
        continue
    _f = ctypes.CFUNCTYPE(ctypes.c_double, ctypes.c_double)(_a)
    if _f(0.7) == ndtr(0.7) and _f(-2.3) == ndtr(-2.3):
        _addr, _ndtr_c = _a, _f
        break
if _addr is None:
    raise RuntimeError("cannot bind scipy ndtr")
_LOGSQRT2PI = float(np.log(_SQRT2PI))


@njit
def _vh_nll(params, y, se, sig):
    mu, log_t2, log_w = params[0], params[1], params[2]
    t2 = np.exp(min(max(log_t2, -30.0), 20.0))
    lwc = min(max(log_w, -30.0), 20.0)
    w = np.exp(lwc)
    tot = 0.0
    for i in range(y.shape[0]):
        sd = np.sqrt(se[i] * se[i] + t2)
        p_sig = min(max(_ndtr_c((mu - MC.C * se[i]) / sd), 1e-12), 1.0)
        A = max(p_sig + w * (1.0 - p_sig), 1e-300)
        z = (y[i] - mu) / sd
        logf = -z * z / 2.0 - _LOGSQRT2PI - np.log(sd)
        tot += (0.0 if sig[i] else lwc) + logf - np.log(A)
    val = -tot
    return val if np.isfinite(val) else 1e18


@njit
def _pu_nll(params, y, se, sig):
    mu, log_t2 = params[0], params[1]
    t2 = np.exp(min(max(log_t2, -30.0), 20.0))
    tot = 0.0
    for i in range(y.shape[0]):
        sd = np.sqrt(se[i] * se[i] + t2)
        p_sig = min(max(_ndtr_c(-((MC.C * se[i] - mu) / sd)), 1e-300), 1.0)
        p_nsig = min(max(1.0 - p_sig, 1e-300), 1.0)
        z = (y[i] - mu) / sd
        dens = np.exp(-z * z / 2.0) / _SQRT2PI / sd
        cond = dens / p_sig if sig[i] else dens / p_nsig
        tot += np.log(max(cond, 1e-300))
    val = -tot
    return val if np.isfinite(val) else 1e18


def _vevea(y, se, alpha=0.05):
    nan = {"mu": float("nan"), "ci_low": float("nan"), "ci_high": float("nan"), "converged": False}
    if len(y) < 4:
        return nan
    y = np.ascontiguousarray(y, float)
    se = np.ascontiguousarray(se, float)
    sig = MC._sig_mask(y, se)

    def negll(p):
        return _vh_nll(np.asarray(p, float), y, se, sig)

    base = dersimonian_laird(y, se)
    x0 = np.array([base["mu"], np.log(max(base["tau"] ** 2, 1e-4)), np.log(0.5)])
    res = minimize(negll, x0, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-9, "maxiter": 6000})
    if not res.success or not np.isfinite(res.fun):
        return nan
    mu_hat = float(res.x[0])
    _, lo, hi = MC._wald_ci_mu(negll, res.x, alpha)
    if not (np.isfinite(lo) and np.isfinite(hi)):
        nll_min = float(res.fun)
        crit = 0.5 * ndtri(1.0 - alpha / 2.0) ** 2

        def prof(mu):
            r = minimize(lambda p: negll(np.array([mu, p[0], p[1]])), res.x[1:], method="Nelder-Mead",
                         options={"xatol": 1e-6, "fatol": 1e-8, "maxiter": 3000})
            return float(r.fun) - nll_min - crit
        span = max(1.0, 10.0 * abs(mu_hat) + 1.0)
        lo = MC._safe_brentq(prof, mu_hat - span, mu_hat)
        hi = MC._safe_brentq(prof, mu_hat, mu_hat + span)
    return {"mu": mu_hat, "ci_low": lo, "ci_high": hi,
            "converged": bool(np.isfinite(mu_hat) and np.isfinite(lo) and np.isfinite(hi))}


def _p_uniform_fast(y, se, alpha=0.05, mu_lo=-2.0, mu_hi=5.0):
    if len(y) < 3:
        return MC._puni_fixed(y, se, alpha, mu_lo, mu_hi)
    y = np.ascontiguousarray(y, float)
    se = np.ascontiguousarray(se, float)
    sig = MC._sig_mask(y, se)

    def negll(p):
        return _pu_nll(np.asarray(p, float), y, se, sig)

    base = dersimonian_laird(y, se)
    x0 = np.array([base["mu"], np.log(max(base["tau"] ** 2, 1e-4))])
    res = minimize(negll, x0, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-9, "maxiter": 4000})
    if not res.success or not np.isfinite(res.fun):
        return MC._puni_fixed(y, se, alpha, mu_lo, mu_hi)
    mu_hat = float(res.x[0])
    _, lo, hi = MC._wald_ci_mu(negll, res.x, alpha)
    if not (np.isfinite(lo) and np.isfinite(hi)):
        nll_min = float(res.fun)
        crit = 0.5 * ndtri(1.0 - alpha / 2.0) ** 2

        def prof(mu):
            r = minimize(lambda lt: negll(np.array([mu, lt[0]])), np.array([res.x[1]]), method="Nelder-Mead",
                         options={"xatol": 1e-6, "fatol": 1e-8, "maxiter": 2000})
            return float(r.fun) - nll_min - crit
        span = max(1.0, 8.0 * abs(mu_hat) + 1.0)
        lo = MC._safe_brentq(prof, mu_hat - span, mu_hat)
        hi = MC._safe_brentq(prof, mu_hat, mu_hat + span)
    return {"mu": mu_hat, "ci_low": lo, "ci_high": hi,
            "converged": bool(np.isfinite(mu_hat) and np.isfinite(lo) and np.isfinite(hi))}


def install():
    MC.vevea_hedges_step = _vevea
    MC.p_uniform_star = _p_uniform_fast
    MC.norm = _Norm
    RM.norm = _Norm
    RM.gamma_dist = _Gamma


def run_method(name, y, se, qs, data):
    if name == "ubcma":
        return fast_ubcma(data)
    return SS._run_method(name, y, se, qs, data)
