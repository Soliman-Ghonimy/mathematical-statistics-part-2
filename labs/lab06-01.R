x <- c(31.2, 28.7, 33.5, 30.1, 29.8,
       32.4, 27.9, 31.0, 30.6, 29.3)
d <- MASS::shoes$B - MASS::shoes$A
r <- c(t.test(x)$conf.int,
       t.test(d)$conf.int)
cat(round(r, 3), "\n")
