o <- c(109, 65, 22, 3, 1)
lam <- sum(0:4 * o) / sum(o)
p <- dpois(0:2, lam)
p <- c(p, 1 - sum(p)); E <- 200 * p
O <- c(109, 65, 22, 4)
X2 <- sum((O - E)^2 / E)
pv <- 1 - pchisq(X2, df = 2)
r <- c(E, X2, pv)
cat(round(r, 2), "\n")
