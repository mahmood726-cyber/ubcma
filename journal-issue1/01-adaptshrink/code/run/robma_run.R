# RoBMA on regenerated data sets (../../RULES_17dec.md, item 2). Resumable, repeat-first order.
# Usage: Rscript robma_run.R <subset.csv from referee_export.py> <out dir> <part 0-based> <parts> <stop epoch seconds>
suppressMessages(library(RoBMA))
a <- commandArgs(TRUE)
d <- read.csv(a[1]); part <- as.integer(a[3]); parts <- as.integer(a[4]); stop_at <- as.numeric(a[5])
out <- file.path(a[2], sprintf("robma_%d.csv", part))
done <- if (file.exists(out)) with(read.csv(out), paste(cell, rep)) else character()
keys <- unique(d[, c("cell", "rep")]); keys <- keys[order(keys$rep, keys$cell), ]
keys <- keys[seq_len(nrow(keys)) %% parts == part, ]
keys <- keys[!paste(keys$cell, keys$rep) %in% done, ]
sp <- split(d[, c("yi", "sei")], paste(d$cell, d$rep))
for (i in seq_len(nrow(keys))) {
  if (as.numeric(Sys.time()) > stop_at) break
  k <- keys[i, ]; x <- sp[[paste(k$cell, k$rep)]]
  v <- tryCatch(suppressWarnings(suppressMessages({
    f <- RoBMA(yi = x$yi, sei = x$sei, measure = if (k$cell < 72) "SMD" else "OR", effect_direction = "positive",
               seed = k$rep + 1000 * k$cell + 1)
    e <- summary(f)$estimates
    j <- match("mu", attr(e, "parameters"))
    c(e$Mean[j], e$`0.025`[j], e$`0.975`[j], e$R_hat[j], e$ESS[j])
  })), error = function(e) rep(NA_real_, 5))
  if (length(v) != 5) v <- rep(NA_real_, 5)
  write.table(data.frame(cell = k$cell, rep = k$rep, mu_hat = v[1], ci_low = v[2], ci_high = v[3],
                         converged = as.integer(all(is.finite(v[1:3]))), rhat = v[4], ess = v[5]),
              out, sep = ",", row.names = FALSE, col.names = !file.exists(out), append = file.exists(out))
}
cat("part", part, "rows", if (file.exists(out)) nrow(read.csv(out)) else 0, "\n")
