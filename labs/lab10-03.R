x <- c(2.3, 0.8, 5.1, 1.7,
       3.4, 0.6, 2.9, 4.2)
k <- ks.test(x, "pexp", 0.25)
v <- morley$Speed
s <- shapiro.test(v)
r <- c(k$statistic, k$p.value,
       s$statistic, s$p.value)
cat(round(r, 3), "\n")
