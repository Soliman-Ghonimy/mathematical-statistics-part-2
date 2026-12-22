pw <- function(n) {
  d <- -1.5 * sqrt(n) / 1.6
  pt(qt(0.05, n - 1), n - 1, ncp = d)
}
r <- c(pw(10), pw(12))
cat(round(r, 4), "\n")
