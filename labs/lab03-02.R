set.seed(1)
N <- 1e4; n <- 11
f <- function(x) var(rowMeans(x)) /
  var(apply(x, 1, median))
z <- matrix(rnorm(N * n), N)
s <- sample(c(-1, 1), N * n, TRUE)
u <- matrix(rexp(N * n) * s, N)
cat(round(c(f(z), f(u)), 2), "\n")
