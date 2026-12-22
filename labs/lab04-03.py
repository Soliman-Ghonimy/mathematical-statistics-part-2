import numpy as np
rng = np.random.default_rng(1)
N, n = 10_000, 10
z = rng.normal(size=(N, n))
e = rng.exponential(size=(N, n))
def f(x):
    return np.corrcoef(x.mean(1),
        x.var(1, ddof=1))[0, 1]
print(round(f(z), 2), round(f(e), 2))
