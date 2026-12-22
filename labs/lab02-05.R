d <- read.csv("bearings.csv")
tf <- d$time[d$failed == 1]
cc <- d$time[d$failed == 0]
n <- nrow(d); lam <- 1 / mean(tf)
for (k in 1:30)            # EM steps
  lam <- n/(sum(tf)+sum(cc + 1/lam))
cat(signif(c(lam, length(tf) /
  sum(d$time)), 5), "\n")
