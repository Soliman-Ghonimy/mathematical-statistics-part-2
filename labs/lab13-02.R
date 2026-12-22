d <- read.csv("trees.csv")
set.seed(1)
r <- replicate(10000, {
  i <- sample(31, replace = TRUE)
  cor(d$Height[i], d$Volume[i])
})
q <- quantile(r, c(0.025, 0.975))
cat(round(c(sd(r), q), 3), "\n")
