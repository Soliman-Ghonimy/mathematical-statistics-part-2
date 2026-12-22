set.seed(1)
for (n in c(8, 50)) {
  x <- rexp(1e4 * n)
  l <- 1 / rowMeans(matrix(x, 1e4))
  w <- abs(l - 1) < 1.96*l / sqrt(n)
  r <- c(mean(l), sd(l), mean(w))
  cat(n, round(r, 3), "\n")
}
