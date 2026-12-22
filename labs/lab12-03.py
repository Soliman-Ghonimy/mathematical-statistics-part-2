import numpy as np, pandas as pd
x = pd.read_csv("morley.csv").speed
n, m, s2 = len(x), x.mean(), x.var()
g = np.random.default_rng(1); mu = []
for i in range(20000):
  mu += [g.normal(m, np.sqrt(s2/n))]
  r = ((x - mu[-1])**2).sum() / 2
  s2 = 1 / g.gamma(n / 2, 1 / r)
q = np.quantile(mu, [.025, .975])
print(*q.round(1))
