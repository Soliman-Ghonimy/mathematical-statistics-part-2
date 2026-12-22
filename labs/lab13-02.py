import numpy as np, pandas as pd
d = pd.read_csv("trees.csv")
h = d.Height.to_numpy()
v = d.Volume.to_numpy()
g = np.random.default_rng(1)
i = g.integers(0, 31, (10000, 31))
r = [np.corrcoef(h[j], v[j])[0, 1]
     for j in i]
q = np.quantile(r, [0.025, 0.975])
print(*np.round([np.std(r), *q], 3))
