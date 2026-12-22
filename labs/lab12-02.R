k <- 0:20
pr <- choose(20, k) *
  beta(4 + k, 58 - k) / beta(4, 38)
m0 <- dbinom(3, 40, 0.02)
m1 <- 1 / 41
cat(round(c(pr[1], sum(k * pr),
  m1 / m0), 4), "\n")
