set.seed(1); n <- 10; N <- 1e4
p <- function(mu) replicate(N,
  t.test(rnorm(n, mu))$p.value)
p0 <- p(0); p1 <- p(0.8)
cat(mean(p0 < 0.05),
    mean(p1 < 0.05), "\n")
