from scipy.stats import binom
a = binom.sf(2, 40, .02)
g = (.05 - a) / binom.pmf(2, 40, .02)
pw = binom.sf(2, 40, .075) + \
     g * binom.pmf(2, 40, .075)
print(round(g, 4), round(pw, 4))
