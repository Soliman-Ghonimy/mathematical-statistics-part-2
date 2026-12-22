import numpy as np
rng = np.random.default_rng(1)
n, N = 10, 10_000
x = rng.normal(size=(N, n))
Q = x.var(1) * n
m = [np.mean((Q / d - 1)**2)
     for d in (n - 1, n, n + 1)]
print(*np.round(m, 4))
