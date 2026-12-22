import numpy as np
rng = np.random.default_rng(1)
k, N = 5, 10_000
x = rng.normal(1, 1, (N, k))
s = (x**2).sum(1)
js = (1 - (k - 2) / s)[:, None] * x
r = [((x - 1)**2).sum(1).mean(),
     ((js - 1)**2).sum(1).mean()]
print(*np.round(r, 2))
