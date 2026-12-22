import numpy as np
from scipy import stats
rng = np.random.default_rng(1)
x = rng.exponential(1, (20000, 10))
p = stats.ttest_1samp(x, 1, 1).pvalue
print(np.mean(p < 0.05))
