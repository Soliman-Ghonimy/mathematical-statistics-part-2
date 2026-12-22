import numpy as np
rng = np.random.default_rng(1)
n, lam, N = 12, 28 / 12, 10_000
x = rng.poisson(lam, (N, n))
w = (x[:, 0] == 0).astype(float)
f = ((n - 1) / n)**x.sum(1)
r = [w.mean(), f.mean(),
     w.var(ddof=1), f.var(ddof=1)]
print(*np.round(r, 4))
