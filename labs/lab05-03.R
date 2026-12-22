x <- scan("repair.csv", quiet = TRUE)
n <- length(x); l <- 1 / mean(x)
v <- mean((x - mean(x))^2)
s <- c(l, l / sqrt(n),
       l^2 * sqrt(v) / sqrt(n))
cat(round(s, 4), "\n")
