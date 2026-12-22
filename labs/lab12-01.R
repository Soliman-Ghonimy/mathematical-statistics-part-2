a <- 1 + 3; b <- 1 + 37
m <- a / (a + b)
q <- qbeta(c(0.025, 0.975), a, b)
p <- 1 - pbeta(0.02, a, b)
cat(round(c(m, q, p), 4), "\n")
