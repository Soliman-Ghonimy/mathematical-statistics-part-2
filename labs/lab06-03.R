r <- 20; T <- 2194.4; m <- r / T
f <- function(l) 2 * (r * log(m / l)
  - r + l * T) - qchisq(.95, 1)
u <- function(i) uniroot(f, i,
  tol = 1e-10)$root
lo <- u(c(1e-4, m))
hi <- u(c(m, .05))
cat(signif(c(lo, hi, 1/hi, 1/lo), 4),
    "\n")
