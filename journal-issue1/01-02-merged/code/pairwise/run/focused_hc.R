suppressMessages(library(metafor))
d <- read.csv("../results/orig_grids_corrected/focused_data.csv")
sp <- split(d, list(d$tag, d$mechanism, d$rep), drop = TRUE)
out <- do.call(rbind, lapply(sp, function(a) {
  h <- hc(rma(yi, sei = sei, data = a, method = "DL"))
  data.frame(tag = a$tag[1], mechanism = a$mechanism[1], rep = a$rep[1], mu_hat = h$beta, ci_low = h$ci.lb, ci_high = h$ci.ub)
}))
write.csv(out, "../results/orig_grids_corrected/focused_hc.csv", row.names = FALSE)
cat(nrow(out), "\n")
