aq <- na.omit(airquality[, c(1, 5)])
o5 <- aq$Ozone[aq$Month == 5]
o8 <- aq$Ozone[aq$Month == 8]
m <- wilcox.test(o5, o8,
                 exact = FALSE)
k <- kruskal.test(count ~ spray,
                  InsectSprays)
r <- c(m$statistic, m$p.value,
       k$statistic, k$p.value)
cat(signif(r, 4), "\n")
