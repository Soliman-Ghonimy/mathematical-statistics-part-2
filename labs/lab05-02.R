x <- seq(10, 35, 5)
y <- c(0, 1, 3, 5, 8, 9)
m <- glm(cbind(y, 10 - y) ~ x,
         family = binomial)
b <- coef(m); V <- vcov(m)
g <- c(-1, b[1] / b[2]) / b[2]
s <- sqrt(g %*% V %*% g)
cat(round(c(-b[1]/b[2], s), 4), "\n")
