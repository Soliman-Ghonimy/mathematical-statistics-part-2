x <- scan("repair.csv", quiet = TRUE)
nll <- function(p) -sum(dgamma(x,
  p[1], p[2], log = TRUE))
r <- optim(c(3, 1), nll,
  method = "L-BFGS-B", lower = 1e-6)
H <- optimHess(r$par, nll)
se <- sqrt(diag(solve(H)))
cat(round(c(r$par, se), 3), "\n")
