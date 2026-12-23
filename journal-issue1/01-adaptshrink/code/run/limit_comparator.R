# Limit meta-analysis (metasens::limitmeta, default settings) on regenerated data sets.
# Added 17 December 2026, after review: post hoc. Same subset as the other published-software comparators.
# Usage: Rscript limit_comparator.R <subset.csv from referee_export.py> <out.csv> <cores>
suppressMessages(library(parallel))
a <- commandArgs(TRUE)
d <- read.csv(a[1]); out <- a[2]; cores <- as.integer(a[3])
sp <- split(d, paste(d$cell, d$rep))
one <- function(x) {
  v <- tryCatch(suppressWarnings(suppressMessages({
    m <- metagen(TE = x$yi, seTE = x$sei, sm = "MD", method.tau = "REML")
    l <- limitmeta(m)
    c(l$TE.adjust, l$lower.adjust, l$upper.adjust)
  })), error = function(e) c(NA_real_, NA_real_, NA_real_))
  if (length(v) != 3) v <- c(NA_real_, NA_real_, NA_real_)
  data.frame(cell = x$cell[1], rep = x$rep[1], mu_hat = v[1], ci_low = v[2], ci_high = v[3],
             converged = as.integer(all(is.finite(v))))
}
cl <- makeCluster(cores)
invisible(clusterEvalQ(cl, suppressMessages({library(meta); library(metasens)})))
res <- do.call(rbind, parLapplyLB(cl, sp, one, chunk.size = 50))
stopCluster(cl)
res <- res[order(res$cell, res$rep), ]
write.csv(res, out, row.names = FALSE)
writeLines(capture.output({suppressMessages(library(metasens)); sessionInfo()}), sub("\\.csv$", "_session.txt", out))
cat("data sets", nrow(res), "failed", sum(res$converged == 0), "\n")
