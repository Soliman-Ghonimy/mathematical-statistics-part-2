x <- seq(10, 35, 5); n <- 10
y <- c(0, 1, 3, 5, 8, 9)
X <- cbind(1, x); b <- c(0, 0)
for (k in 1:6) {
  p <- plogis(drop(X %*% b))
  U <- crossprod(X, y - n * p)
  I <- crossprod(X, X*n*p*(1-p))
  b <- b + drop(solve(I, U))
}
cat(round(c(b, -b[1]/b[2]), 4), "\n")
