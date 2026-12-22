f <- lm(dist ~ speed, data = cars)
s <- summary(f)
r <- c(coef(f), s$sigma, s$r.squared)
cat(round(r, 3), "\n")
