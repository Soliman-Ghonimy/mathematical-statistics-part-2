n <- 40; c <- 3
size <- 1 - pbinom(c - 1, n, 0.02)
pow <- 1 - pbinom(c - 1, n,
                  c(0.075, 0.10))
cat(round(c(size, pow), 4), "\n")
