import numpy as np
from scipy.stats import norm
d = np.loadtxt("morley.csv",
    delimiter=",", skiprows=1)
y = np.sort(d[:, 2]); n = y.size
z = norm.ppf((np.arange(n)+.5)/n)
b = np.polyfit(z, y, 1)  # slope, b0
r = np.corrcoef(y, z)[0, 1]
print(*np.round([r, b[1], b[0]], 3))
