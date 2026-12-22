x <- scan("repair.csv", quiet = TRUE)
m <- mean(x); v <- mean((x - m)^2)
a <- m^2 / v; l <- m / v   # MMEs
cat(round(c(m, v, a, l), 4), "\n")
