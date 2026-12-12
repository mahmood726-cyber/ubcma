# Published-software versions of three comparators on regenerated data sets:
#   puniform::puni_star (p-uniform*), metafor::selmodel (step selection model, cut at one-sided .025),
#   metafor::trimfill on a REML random-effects fit.
# Usage: Rscript referee_comparators.R <subset.csv> <out dir> <part 0-based> <parts> <seconds> [lib dir]
# Resumable: rows are appended to <out dir>/r_<part>.csv.
a <- commandArgs(TRUE)
if (length(a) >= 6) .libPaths(c(a[6], .libPaths()))
suppressMessages({library(metafor); library(puniform)})
d <- read.csv(a[1]); part <- as.integer(a[3]); parts <- as.integer(a[4]); budget <- as.numeric(a[5])
out <- file.path(a[2], sprintf("r_%d.csv", part))
done <- if (file.exists(out)) with(read.csv(out), paste(cell, rep)) else character()
# replicate-first order, so any stopping point is balanced over scenarios
keys <- unique(d[, c("cell", "rep")]); keys <- keys[order(keys$rep, keys$cell), ]
keys <- keys[seq_len(nrow(keys)) %% parts == part, ]
keys <- keys[!paste(keys$cell, keys$rep) %in% done, ]
sp <- split(d[, c("yi", "sei")], paste(d$cell, d$rep))
quiet <- function(expr) tryCatch(suppressWarnings(suppressMessages(expr)), error = function(e) NULL)
row <- function(m, est, lo, hi, k) {
  v <- c(est, lo, hi); if (length(v) != 3) v <- c(NA, NA, NA)
  data.frame(cell = k$cell, rep = k$rep, method = m, mu_hat = v[1], ci_low = v[2], ci_high = v[3],
             converged = as.integer(all(is.finite(v))))
}
start <- Sys.time()
for (i in seq_len(nrow(keys))) {
  if (as.numeric(difftime(Sys.time(), start, units = "secs")) > budget) break
  k <- keys[i, ]; x <- sp[[paste(k$cell, k$rep)]]
  fit <- quiet(rma(yi, sei = sei, data = x, method = "REML", control = list(maxiter = 1000, stepadj = 0.5)))
  s <- if (!is.null(fit)) quiet(selmodel(fit, type = "stepfun", steps = 0.025, alternative = "greater"))
  p <- quiet(puni_star(yi = x$yi, vi = x$sei^2, side = "right", method = "ML"))
  t <- if (!is.null(fit)) quiet(trimfill(fit))
  res <- rbind(
    row("selmodel", s$beta[1], s$ci.lb, s$ci.ub, k),
    row("puni_star", p$est, p$ci.lb, p$ci.ub, k),
    row("trimfill_re", as.numeric(t$beta), t$ci.lb, t$ci.ub, k))
  write.table(res, out, sep = ",", row.names = FALSE, col.names = !file.exists(out), append = file.exists(out))
}
cat("part", part, "rows", if (file.exists(out)) nrow(read.csv(out)) else 0, "\n")
