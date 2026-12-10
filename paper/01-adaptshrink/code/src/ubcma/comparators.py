"""Comparator methods for the simulation study.

Implements standard meta-analysis estimators:
  - REML (restricted maximum likelihood)
  - Trim-and-fill (Duval & Tweedie 2000)
  - PET-PEESE (Stanley & Doucouliagos)
  - Copas selection model (Copas & Shi 2000)
  - Quality-effects (Doi et al. 2015)
"""
from __future__ import annotations

from typing import Any

import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.stats import norm
from scipy.stats import t as t_dist


def reml_estimator(y: np.ndarray, se: np.ndarray, hksj: bool = False) -> dict[str, float]:
    """Restricted maximum likelihood random-effects estimator."""
    s2 = np.square(se)

    def _reml_nll(log_tau2: float) -> float:
        tau2 = np.exp(log_tau2)
        w = 1.0 / (s2 + tau2)
        mu = np.sum(w * y) / np.sum(w)
        ll = -0.5 * (
            np.sum(np.log(s2 + tau2))
            + np.sum(w * np.square(y - mu))
            + np.log(np.sum(w))
        )
        return -ll

    result = minimize_scalar(_reml_nll, bounds=(-20, 5), method="bounded")
    tau2 = np.exp(result.x)
    tau = np.sqrt(max(tau2, 0.0))
    w = 1.0 / (s2 + tau2)
    mu = float(np.sum(w * y) / np.sum(w))
    se_mu = float(np.sqrt(1.0 / np.sum(w)))
    if hksj:
        hk = knapp_hartung_adjustment(y, se, mu, tau2)
        return {
            "mu": mu,
            "se": float(hk["se_adjusted"]),
            "tau": float(tau),
            "ci_low": hk["ci_low"],
            "ci_high": hk["ci_high"],
        }
    z = norm.ppf(0.975)
    return {
        "mu": mu,
        "se": se_mu,
        "tau": float(tau),
        "ci_low": mu - z * se_mu,
        "ci_high": mu + z * se_mu,
    }


def trim_and_fill(
    y: np.ndarray, se: np.ndarray, side: str = "right", max_iter: int = 100
) -> dict[str, Any]:
    """Duval & Tweedie trim-and-fill, L0 estimator, inverse-variance (fixed-effect) centre.

    CORRECTED 2026-12 for journal revision. The previous version subtracted
    k(k+1)/2 instead of k(k+1) in L0 and did not trim before re-estimating the
    centre. Checked against metafor::trimfill (validation/validate_fixes.py).
    ``side="right"`` means the excess studies are on the right (missing on the left).
    """
    y = np.asarray(y, float)
    se = np.asarray(se, float)
    sign = 1.0 if side == "right" else -1.0
    yy = sign * y
    k = len(yy)
    order = np.argsort(yy, kind="stable")
    ys, ses = yy[order], se[order]
    k0 = 0
    for _ in range(max_iter):
        wt = 1.0 / np.square(ses[: k - k0])
        centre = float(np.sum(wt * ys[: k - k0]) / np.sum(wt))
        dev = ys - centre
        ranks = np.argsort(np.argsort(np.abs(dev), kind="stable"), kind="stable") + 1
        s_r = float(np.sum(ranks[dev > 0]))
        k0_new = (4.0 * s_r - k * (k + 1)) / (2.0 * k - 1.0)
        k0_new = int(min(max(0, np.round(k0_new)), k - 2))
        if k0_new == k0:
            break
        k0 = k0_new
    wt = 1.0 / np.square(ses[: k - k0])
    centre = float(np.sum(wt * ys[: k - k0]) / np.sum(wt))
    if k0:
        y_fill = np.concatenate([ys, 2 * centre - ys[k - k0:]])
        se_fill = np.concatenate([ses, ses[k - k0:]])
    else:
        y_fill, se_fill = ys, ses
    w_fill = 1.0 / np.square(se_fill)
    mu = float(sign * np.sum(w_fill * y_fill) / np.sum(w_fill))
    se_adj = float(np.sqrt(1.0 / np.sum(w_fill)))
    z = norm.ppf(0.975)
    return {"mu": mu, "se": se_adj, "ci_low": mu - z * se_adj, "ci_high": mu + z * se_adj,
            "k_imputed": k0, "k_total": k + k0}


def pet_peese(y: np.ndarray, se: np.ndarray) -> dict[str, float]:
    """PET-PEESE as ordinary weighted least squares with estimated dispersion.

    CORRECTED 2026-12 for journal revision: the previous version fixed the
    residual dispersion at 1, so standard errors ignored heterogeneity.
    Equivalent to R ``lm(y ~ se, weights=1/se^2)``; PEESE is used when the PET
    intercept differs from zero at two-sided P < 0.05.
    """
    y = np.asarray(y, float)
    se = np.asarray(se, float)
    k = len(y)
    w = 1.0 / np.square(se)
    df = max(k - 2, 1)

    def _wls(x2):
        x = np.column_stack([np.ones(k), x2])
        inv = np.linalg.pinv((x.T * w) @ x)
        beta = inv @ ((x.T * w) @ y)
        sig2 = float(np.sum(w * np.square(y - x @ beta)) / df)
        return float(beta[0]), float(np.sqrt(max(inv[0, 0] * sig2, 1e-18)))

    b0, se0 = _wls(se)
    p_val = float(2 * t_dist.sf(abs(b0 / se0), df))
    used = "PET"
    if p_val <= 0.05:
        b0, se0 = _wls(np.square(se))
        used = "PEESE"
    crit = float(t_dist.ppf(0.975, df))
    return {"mu": b0, "se": se0, "ci_low": b0 - crit * se0, "ci_high": b0 + crit * se0,
            "pet_p_value": p_val, "method_used": used}


def copas_selection(
    y: np.ndarray,
    se: np.ndarray,
    rho_grid: np.ndarray | None = None,
) -> dict[str, Any]:
    """Copas & Shi (2000) probit selection model with inverse Mills ratio."""
    if rho_grid is None:
        rho_grid = np.linspace(0.0, 0.99, 20)

    s2 = np.square(se)
    gamma0_init = 0.0
    gamma1_init = 0.5

    results = []
    for rho in rho_grid:
        def _copas_nll(params, _rho=rho):
            mu, log_tau2, g0, g1 = params
            tau2 = np.exp(log_tau2)
            sigma2 = s2 + tau2
            sigma = np.sqrt(sigma2)

            u = g0 + g1 / se
            phi_u = norm.pdf(u)
            Phi_u = np.maximum(norm.cdf(u), 1e-9)
            inv_mills = phi_u / Phi_u

            adj_mean = mu + _rho * sigma * inv_mills
            adj_var = sigma2 * (1.0 - _rho ** 2 * u * inv_mills - _rho ** 2 * inv_mills ** 2)
            adj_var = np.maximum(adj_var, 1e-9)

            ll = -0.5 * np.sum(np.log(adj_var) + np.square(y - adj_mean) / adj_var)
            ll += np.sum(np.log(Phi_u))
            return -ll

        try:
            w = 1.0 / s2
            mu_init = float(np.sum(w * y) / np.sum(w))
            res = minimize(
                _copas_nll,
                [mu_init, -2.0, gamma0_init, gamma1_init],
                method="L-BFGS-B",
                options={"maxiter": 100},
            )
            mu_adj = float(res.x[0])
            tau_adj = float(np.sqrt(max(np.exp(res.x[1]), 0.0)))
            # profile log-likelihood at this rho (= -min NLL); NaN if it blew up
            nll_adj = float(res.fun) if (res.success or np.isfinite(res.fun)) else float("nan")
        except Exception:
            mu_adj = float("nan")
            tau_adj = float("nan")
            nll_adj = float("nan")

        w_adj = 1.0 / (s2 + max(tau_adj ** 2, 0.0)) if np.isfinite(tau_adj) else 1.0 / s2
        se_adj = float(np.sqrt(1.0 / np.sum(w_adj)))

        results.append({
            "rho": float(rho),
            "mu": mu_adj,
            "se": se_adj,
            "tau": tau_adj,
            "nll": nll_adj,
        })

    # Select the selection-corrected estimate by MAXIMISING the profile
    # log-likelihood over the rho grid (i.e. minimising the stored NLL), rather
    # than returning the rho=0 (naive, uncorrected) fit. This is the Copas & Shi
    # (2000) MLE over the correlation grid: at rho=0 the selection term decouples
    # and mu collapses to the ordinary random-effects pool, so picking valid[0]
    # returned the naive pool mislabelled as Copas-corrected.
    valid = [r for r in results if np.isfinite(r["mu"])]
    mus = [r["mu"] for r in valid] if valid else [float("nan")]
    z = norm.ppf(0.975)
    scored = [r for r in valid if np.isfinite(r["nll"])]
    if scored:
        best = min(scored, key=lambda r: r["nll"])
    elif valid:
        best = valid[0]
    else:
        best = {"mu": float("nan"), "se": float("nan"), "rho": float("nan")}
    return {
        "mu": best["mu"],
        "se": best["se"],
        "ci_low": best["mu"] - z * best["se"],
        "ci_high": best["mu"] + z * best["se"],
        "rho_selected": best.get("rho", float("nan")),
        "sensitivity_range": (min(mus), max(mus)),
        "rho_grid_results": results,
    }


def quality_effects(
    y: np.ndarray,
    se: np.ndarray,
    quality_scores: np.ndarray | None = None,
) -> dict[str, float]:
    """Quality-effects model (Doi et al. 2015, IVhet-based)."""
    s2 = np.square(se)
    w_iv = 1.0 / s2

    if quality_scores is not None and len(quality_scores) == len(y):
        q = np.asarray(quality_scores, dtype=float)
        q_weights = np.maximum(1.0 - q, 0.01)
        w = w_iv * q_weights
    else:
        w = w_iv.copy()

    mu = float(np.sum(w * y) / np.sum(w))
    se_mu = float(np.sqrt(1.0 / np.sum(w)))
    z = norm.ppf(0.975)
    return {
        "mu": mu,
        "se": se_mu,
        "ci_low": mu - z * se_mu,
        "ci_high": mu + z * se_mu,
    }


def knapp_hartung_adjustment(
    y: np.ndarray, se: np.ndarray, mu: float, tau2: float,
    alpha: float = 0.05,
) -> dict[str, float]:
    """HKSJ-adjusted SE and CI using t-distribution.

    Implements IntHout et al. (2014) / Rover et al. (2015) with floor at 1.0.
    """
    k = len(y)
    s2 = np.square(se)
    w = 1.0 / (s2 + tau2)
    se_mu = float(np.sqrt(1.0 / np.sum(w)))

    q_hksj = float(np.sum(w * np.square(y - mu)) / (k - 1))
    q_hksj = max(q_hksj, 1.0)  # floor per Rover et al. 2015
    se_adj = se_mu * np.sqrt(q_hksj)

    df = k - 1
    t_crit = float(t_dist.ppf(1.0 - alpha / 2.0, df=df))
    return {
        "mu": mu,
        "se_adjusted": float(se_adj),
        "ci_low": mu - t_crit * se_adj,
        "ci_high": mu + t_crit * se_adj,
        "q_hksj": q_hksj,
        "df": df,
    }
