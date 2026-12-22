p <- c(0.001, 0.004, 0.006, 0.012,
       0.020, 0.028, 0.041, 0.10,
       0.31, 0.62)
m <- c("bonferroni", "holm", "BH")
n <- sapply(m, function(k)
  sum(p.adjust(p, k) <= 0.05))
cat(n, "\n")
