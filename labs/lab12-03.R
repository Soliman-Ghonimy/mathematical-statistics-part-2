x <- read.csv("morley.csv")$speed
n <- length(x); m <- mean(x)
s2 <- var(x); mu <- c(); set.seed(1)
for (i in 1:2e4) {
  mu[i] <- rnorm(1, m, sqrt(s2 / n))
  r <- sum((x - mu[i])^2) / 2
  s2 <- 1 / rgamma(1, n / 2, r)
}
q <- quantile(mu, c(.025, .975))
cat(round(q, 1), "\n")
