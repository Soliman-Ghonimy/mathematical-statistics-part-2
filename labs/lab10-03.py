import numpy as np
from scipy import stats
x = [2.3, .8, 5.1, 1.7, 3.4, .6,
     2.9, 4.2]
k = stats.kstest(x, "expon",
                 args=(0, 1 / 0.25))
v = np.genfromtxt("morley.csv",
  delimiter=",", skip_header=1)
s = stats.shapiro(v[:, 2])
print(*np.round([*k, *s], 3))
