# Writes the magnesium trial data used by magnesium_corrected.py from the R package metadat.
# Usage (from code/run): Rscript magnesium_export.R [out.csv]
suppressMessages(library(metadat))
a <- commandArgs(TRUE)
out <- if (length(a)) a[1] else "../examples/li2007_magnesium.csv"
write.csv(dat.li2007[, c("id", "study", "year", "ai", "n1i", "ci", "n2i")], out, row.names = FALSE, quote = FALSE)
cat("rows", nrow(dat.li2007), "->", out, "\n")
