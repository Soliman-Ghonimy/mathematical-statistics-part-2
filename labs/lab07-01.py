from scipy import stats
n, c = 40, 3
size = stats.binom.sf(c - 1, n, .02)
pow = stats.binom.sf(c - 1, n,
                     [.075, .10])
print(round(size, 4), *pow.round(4))
