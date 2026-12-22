T <- apply(Titanic, c(1, 4), sum)
ct <- chisq.test(T)
r <- c(ct$statistic, ct$parameter,
       ct$stdres[, "Yes"])
cat(round(r, 2), "\n")
