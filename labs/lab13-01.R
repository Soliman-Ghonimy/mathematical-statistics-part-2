x <- scan("repair.csv", quiet = TRUE)
set.seed(1)
b <- replicate(10000, {
  s <- sample(x, replace = TRUE)
  c(median(s), mean(s))
})
cat(round(apply(b, 1, sd), 2), "\n")
