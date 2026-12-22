import numpy as np
rng = np.random.default_rng(1)
N, n = 10_000, 11
def f(x):
    return (x.mean(1).var() /
            np.median(x, 1).var())
z = rng.normal(size=(N, n))
u = rng.laplace(size=(N, n))
print(round(f(z), 2), round(f(u), 2))
