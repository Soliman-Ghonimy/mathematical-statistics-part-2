d <- MASS::shoes$B - MASS::shoes$A
se <- sd(d) / sqrt(10); m <- mean(d)
ci <- m + c(-1, 1) * qt(.95, 9) * se
p <- function(e) max(
  pt((m + e) / se, 9, lower = FALSE),
  pt((m - e) / se, 9))
r <- c(ci, p(.5), p(1))
cat(format(round(r, 4),
  scientific = FALSE), "\n")
