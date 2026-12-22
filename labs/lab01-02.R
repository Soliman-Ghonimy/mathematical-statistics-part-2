x <- read.csv("nile.csv")$flow
Fn <- ecdf(x)
p <- c(.25, .5, .75)
q <- quantile(x, p, type = 1)
n <- length(x)
e <- sqrt(log(40) / (2 * n))
cat(mean(x), Fn(800), q,
    round(e, 4), "\n")
