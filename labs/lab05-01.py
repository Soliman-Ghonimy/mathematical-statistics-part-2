import numpy as np
g = np.random.default_rng(1)
e = g.exponential
for n in (8, 50):
    x = e(size=(10**4, n))
    l = 1 / x.mean(1)
    w = abs(l - 1) < 1.96*l / n**.5
    r = [l.mean(), l.std(ddof=1),
         w.mean()]
    print(n, *np.round(r, 3))
