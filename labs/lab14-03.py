import numpy as np
g = np.random.default_rng(1)
z = g.normal(size=(100000, 20))
k = np.sqrt(np.arange(1, 21))
m = np.abs(z.cumsum(1) / k).max(1)
print(np.mean(m > 1.96),
      np.mean(m > 2.67))
