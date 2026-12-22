import numpy as np
from scipy import stats
p = np.array([0.001, 0.004, 0.006,
  0.012, 0.020, 0.028, 0.041, 0.10,
  0.31, 0.62]); m = len(p)
bon = (p * m <= 0.05).sum()
k = np.arange(m, 0, -1)
hol = np.cumprod(p <= 0.05 / k).sum()
bh = stats.false_discovery_control(p)
print(bon, hol, (bh <= 0.05).sum())
