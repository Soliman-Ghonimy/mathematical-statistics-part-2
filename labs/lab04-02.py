import numpy as np
rng = np.random.default_rng(1)
n, lam, N = 8, 0.381, 10_000
x = rng.exponential(1 / lam, (N, n))
s = x.sum(1); R = np.exp(-lam)
u = np.maximum(1 - 1 / s, 0)**(n - 1)
m = np.exp(-n / s)
e = lambda v: ((v - R)**2).mean()
print(*np.round([R, u.mean(),
      m.mean(), e(u), e(m)], 4))
