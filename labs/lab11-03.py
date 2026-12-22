import numpy as np
from itertools import combinations
x = np.array([26,30,54,25,70,52,51,
  26,67,27,14,29,19,29,31,41,20,44.])
obs = x[:9].mean() - x[9:].mean()
c = combinations(range(18), 9)
D = [(2*x[list(i)].sum() - x.sum())
     / 9 for i in c]
p = np.mean(np.abs(D) >= obs - 1e-9)
print(len(D), *np.round([obs, p], 4))
