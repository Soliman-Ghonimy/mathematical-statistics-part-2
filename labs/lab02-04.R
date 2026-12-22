d <- read.csv("bearings.csv")
t <- d$time; f <- d$failed
nll <- function(q) { # log(b, eta)
  b <- exp(q[1]); e <- exp(q[2])
  -sum(f * (log(b / e) + (b - 1) *
    log(t / e)) - (t / e)^b)
}
ctl <- list(reltol = 1e-12)
q <- optim(c(0, 4), nll, control=ctl)
cat(round(exp(q$par), 3), "\n")
