import numpy as np
x = np.loadtxt("repair.csv")
g = np.random.default_rng(1)
s = g.choice(x, (10000, len(x)))
r = [np.median(s, 1).std(ddof=1),
     s.mean(1).std(ddof=1)]
print(*np.round(r, 2))
