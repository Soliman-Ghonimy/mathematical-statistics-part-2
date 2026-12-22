set.seed(1)
N <- 1e4; n <- 5
x <- matrix(rexp(N * n), N)
m <- rowMeans(x)
r <- c(mean(m), sd(m),
       mean(m > 1.5),
       1 - pgamma(1.5, n, n))
cat(round(r, 4), "\n")
