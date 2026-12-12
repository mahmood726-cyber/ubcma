# Copas-Shi selection model (metasens::copas, default settings) on the regenerated data sets.
# Usage: Rscript copas_run.R <dir with subset_data.csv> <part 0-based> <number of parts>
# Resumable: rows are appended to <dir>/copas_<part>.csv.
suppressMessages({library(meta); library(metasens)})
a <- commandArgs(TRUE); dir <- a[1]; part <- as.integer(a[2]); parts <- as.integer(a[3])
d <- read.csv(file.path(dir, "subset_data.csv"))
out <- file.path(dir, sprintf("copas_%d.csv", part))
done <- if (file.exists(out)) with(read.csv(out), paste(cell, rep)) else character()
keys <- unique(d[, c("cell", "rep")])
keys <- keys[seq_len(nrow(keys)) %% parts == part, ]
start <- Sys.time()
for (i in seq_len(nrow(keys))) {
  if (paste(keys$cell[i], keys$rep[i]) %in% done) next
  if (as.numeric(difftime(Sys.time(), start, units = "secs")) > 150) break
  x <- d[d$cell == keys$cell[i] & d$rep == keys$rep[i], ]
  r <- tryCatch({
    s <- summary(suppressWarnings(copas(metagen(x$yi, x$sei), silent = TRUE)))$adjust
    c(s$TE, s$lower, s$upper)
  }, error = function(e) c(NA, NA, NA))
  if (length(r) != 3) r <- c(NA, NA, NA)
  write.table(data.frame(cell = keys$cell[i], rep = keys$rep[i], mu_hat = r[1], ci_low = r[2], ci_high = r[3],
                         converged = as.integer(all(is.finite(r)))),
              out, sep = ",", row.names = FALSE, col.names = !file.exists(out), append = file.exists(out))
}
cat("part", part, "rows", nrow(read.csv(out)), "of", nrow(keys), "\n")
