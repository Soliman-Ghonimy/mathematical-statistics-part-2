y <- 3; n <- 40
w <- prop.test(y, n,
  correct = FALSE)$conf.int
e <- binom.test(y, n)$conf.int
k <- 0:n; h <- k / n
o <- abs(h - .075) <=
  1.96 * sqrt(h * (1 - h) / n)
v <- sum(dbinom(k[o], n, .075))
cat(round(c(w, e, v), 4), "\n")
