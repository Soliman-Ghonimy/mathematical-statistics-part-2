x <- scan("insectsprays.csv",
          skip = 1, quiet = TRUE)
g <- rep(LETTERS[1:6], each = 12)
r <- suppressWarnings(
  pairwise.wilcox.test(x, g,
    p.adjust.method = "none"))
p <- na.omit(c(r$p.value))
b <- p.adjust(p, "BH")
cat(sum(p < .05), sum(b < .05))
