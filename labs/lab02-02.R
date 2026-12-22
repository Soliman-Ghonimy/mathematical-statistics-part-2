x <- scan("repair.csv", quiet = TRUE)
c0 <- mean(log(mean(x) / x))
a <- mean(x)^2 / mean((x-mean(x))^2)
for (k in 1:4) {
  g <- log(a) - digamma(a) - c0
  a <- a - g / (1 / a - trigamma(a))
  cat(k, round(a, 6), "\n")
}
cat(round(a / mean(x), 4), "\n")
