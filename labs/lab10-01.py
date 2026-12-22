import numpy as np
from scipy import stats
o = np.array([109, 65, 22, 3, 1])
lam = o @ np.arange(5) / 200
p = stats.poisson.pmf([0, 1, 2], lam)
E = 200 * np.append(p, 1 - p.sum())
O = [109, 65, 22, 4]
X2 = ((O - E)**2 / E).sum()
pv = stats.chi2.sf(X2, 2)
print(*np.round([*E, X2, pv], 2))
