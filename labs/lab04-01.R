set.seed(1)
n <- 12; lam <- 28 / 12; N <- 1e4
x <- matrix(rpois(N * n, lam), N)
w <- as.numeric(x[, 1] == 0)
f <- ((n - 1) / n)^rowSums(x)
r <- c(mean(w), mean(f),
       var(w), var(f))
cat(round(r, 4), "\n")
