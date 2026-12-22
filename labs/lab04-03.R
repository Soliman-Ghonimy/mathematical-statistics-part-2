set.seed(1)
N <- 1e4; n <- 10
z <- matrix(rnorm(N * n), N)
e <- matrix(rexp(N * n), N)
f <- function(x)
  cor(rowMeans(x), apply(x, 1, var))
cat(round(c(f(z), f(e)), 2), "\n")
