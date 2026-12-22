set.seed(1)
k <- 5; N <- 1e4
x <- matrix(rnorm(N * k, 1), N)
s <- rowSums(x^2)
js <- (1 - (k - 2) / s) * x
r <- c(mean(rowSums((x - 1)^2)),
       mean(rowSums((js - 1)^2)))
cat(round(r, 2), "\n")
