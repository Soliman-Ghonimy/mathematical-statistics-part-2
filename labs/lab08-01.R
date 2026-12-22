a <- 1 - pbinom(2, 40, .02)
g <- (0.05 - a) / dbinom(2, 40, .02)
pw <- 1 - pbinom(2, 40, .075) +
  g * dbinom(2, 40, .075)
cat(round(c(g, pw), 4), "\n")
