import numpy as np
from scipy import stats
rng = np.random.default_rng(1)
n, N = 10, 10_000
for mu in 0, 0.8:
    x = rng.normal(mu, 1, (N, n))
    t = stats.ttest_1samp(x, 0, 1)
    print(np.mean(t.pvalue < 0.05))
