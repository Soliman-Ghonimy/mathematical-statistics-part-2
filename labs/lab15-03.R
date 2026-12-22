d <- read.csv("insectsprays.csv")
# rows: sprays A-F, 12 plots each
g <- gl(6, 12, labels = LETTERS[1:6])
a <- anova(lm(sqrt(d$count) ~ g))
r <- c(a[1, 4], a[1, 5], a[2, 3])
cat(signif(r, 3), "\n")
