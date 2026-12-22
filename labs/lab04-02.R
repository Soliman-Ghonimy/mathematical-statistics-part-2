set.seed(1)
n <- 8; lam <- 0.381; N <- 1e4
x <- matrix(rexp(N * n, lam), N)
s <- rowSums(x); R <- exp(-lam)
u <- pmax(1 - 1 / s, 0)^(n - 1)
m <- exp(-n / s)
r <- c(R, mean(u), mean(m),
  mean((u - R)^2), mean((m - R)^2))
cat(round(r, 4), "\n")
