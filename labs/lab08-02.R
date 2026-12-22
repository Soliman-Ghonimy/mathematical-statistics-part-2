x <- c(2.3, 0.8, 5.1, 1.7,
       3.4, 0.6, 2.9, 4.2)
nl <- function(p) -sum(dgamma(x,
  exp(p[1]), exp(p[2]), log = TRUE))
lg <- -optim(c(0, 0), nl)$value
le <- sum(dexp(x, 1 / mean(x),
               log = TRUE))
W <- 2 * (lg - le)
p <- 1 - pchisq(W, 1)
cat(round(c(lg, le, W, p), 3), "\n")
