set.seed(1); N <- 20000; n <- 10
p <- replicate(N,
  t.test(rexp(n), mu = 1)$p.value)
cat(mean(p < 0.05), "\n")
