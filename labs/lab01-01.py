import numpy as np
from scipy.stats import gamma
rng = np.random.default_rng(1)
N, n = 10_000, 5
m = rng.exponential(1, (N, n))
m = m.mean(1)
r = [m.mean(), m.std(ddof=1),
     (m > 1.5).mean(),
     gamma.sf(1.5, n, scale=1/n)]
print(*np.round(r, 4))
