set.seed(1)
th <- 10; n <- 5; N <- 1e4
x <- matrix(runif(N*n, 0, th), N)
e1 <- 2 * rowMeans(x) - th  # MME
e2 <- apply(x, 1, max) - th # MLE
cat(round(c(mean(e1), mean(e2),
  mean(e1^2), mean(e2^2)), 3), "\n")
