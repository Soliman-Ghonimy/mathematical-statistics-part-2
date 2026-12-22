m <- matrix(c(3, 37, 10, 40), 2)
z <- prop.test(c(3, 10), c(40, 50),
               correct = FALSE)
f <- fisher.test(m)
cat(round(c(sqrt(z$statistic),
  z$p.value, f$p.value), 4), "\n")
