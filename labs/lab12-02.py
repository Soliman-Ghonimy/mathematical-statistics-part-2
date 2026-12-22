import numpy as np
from scipy import stats
k = np.arange(21)
bb = stats.betabinom(20, 4, 38)
pr = bb.pmf(k)
m0 = stats.binom.pmf(3, 40, 0.02)
m1 = 1 / 41
r = [pr[0], (k * pr).sum(), m1 / m0]
print(*np.round(r, 4))
