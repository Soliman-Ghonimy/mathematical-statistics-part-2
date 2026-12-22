cv <- sapply(1:3, function(k) {
  f <- lm(dist ~ poly(speed, k),
          data = cars)
  h <- hatvalues(f)
  mean((resid(f) / (1 - h))^2)
})
cat(round(cv, 2), "\n")
