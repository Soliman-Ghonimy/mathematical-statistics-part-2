x <- read.csv("morley.csv")$speed
n <- length(x)
z <- qnorm((1:n - 0.5) / n)
y <- sort(x)  # plot(z, y) draws it
b <- coef(lm(y ~ z))
cat(round(c(cor(y, z), b), 3), "\n")
