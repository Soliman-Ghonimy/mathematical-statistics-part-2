x <- scan("repair.csv", quiet = TRUE)
nll <- function(p) -sum(dgamma(x,
  exp(p[1]), exp(p[2]), log = TRUE))
r <- optim(c(0, 0), nll,
  method = "BFGS")
v <- c(exp(r$par), -r$value)
cat(round(v, 3), r$convergence, "\n")
