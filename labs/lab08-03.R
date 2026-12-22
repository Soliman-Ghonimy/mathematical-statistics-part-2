y <- 3; n <- 40; p <- y/n; p0 <- .02
w <- (p - p0)^2 * n / (p * (1 - p))
s <- (p - p0)^2 * n / (p0 * (1 - p0))
l <- 2 * (y * log(p / p0) + (n - y) *
  log((1 - p) / (1 - p0)))
cat(round(c(w, s, l), 4), "\n")
