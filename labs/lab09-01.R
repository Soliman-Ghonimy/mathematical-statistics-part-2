s <- sleep$extra
a <- s[1:10]; b <- s[11:20]
p <- t.test(b, a, paired = TRUE)
w <- t.test(b, a)
cat(round(c(p$statistic, p$p.value,
  w$statistic, w$p.value), 4), "\n")
