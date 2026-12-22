set.seed(1)
n <- 10; N <- 1e4
x <- matrix(rnorm(N * n), N)
Q <- rowSums((x - rowMeans(x))^2)
m <- sapply(c(n - 1, n, n + 1),
  function(d) mean((Q / d - 1)^2))
cat(round(m, 4), "\n")
