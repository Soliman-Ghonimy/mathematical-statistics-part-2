import numpy as np
rng = np.random.default_rng(1)
th, n, N = 10, 5, 10_000
x = rng.uniform(0, th, (N, n))
e1 = 2 * x.mean(1) - th  # MME
e2 = x.max(1) - th       # MLE
r = [e1.mean(), e2.mean(),
     np.mean(e1**2), np.mean(e2**2)]
print(*np.round(r, 3))
