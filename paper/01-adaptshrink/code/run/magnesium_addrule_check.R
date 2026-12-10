# Round 2: DL-HKSJ log OR for the 20 smaller magnesium trials under two continuity-correction rules; trial sizes
library(metafor); library(metadat)
d <- dat.li2007; d$n <- d$n1i + d$n2i
big <- d[order(-d$n),][1:2,]; print(big[,c("study","year","n")])
s <- d[!(d$study %in% big$study),]; cat("k small:", nrow(s), " N small:", sum(s$n), "\n"); print(head(s[order(-s$n),c("study","year","n")],3))
for (to in c("all","only0")) {
  x <- escalc(measure="OR", ai=ai, n1i=n1i, ci=ci, n2i=n2i, data=s, add=0.5, to=to, drop00=FALSE)
  r <- rma(yi, vi, data=x, method="DL", test="knha")
  cat(to, sprintf("%.3f (%.3f, %.3f)\n", r$beta, r$ci.lb, r$ci.ub))
}
