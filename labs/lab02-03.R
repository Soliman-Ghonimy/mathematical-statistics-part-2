x <- c(-2.2, -1.6, 1.9, 2.6, 3.3)
nll <- function(t)  # minus log-lik
  sum(log(1 + (x - t)^2))
for (t0 in c(-1.5, 1.9)) {
  r <- optim(t0, nll, method="BFGS")
  cat(t0, round(r$par, 3),
      round(-r$value, 3), "\n")
}
