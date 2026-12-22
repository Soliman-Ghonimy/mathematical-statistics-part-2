s <- sleep$extra
d <- s[11:20] - s[1:10]
d <- d[d != 0]
sg <- binom.test(sum(d > 0),
                 sum(d != 0))
w <- wilcox.test(d, exact = FALSE,
                 correct = FALSE)
r <- c(sg$p.value, w$statistic,
       w$p.value)
cat(round(r, 4), "\n")
