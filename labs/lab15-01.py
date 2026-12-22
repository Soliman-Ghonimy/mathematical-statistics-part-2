import numpy as np
from scipy import stats
x, y = np.loadtxt("cars.csv",
  delimiter=",", skiprows=1).T
f = stats.linregress(x, y)
e = y - f.intercept - f.slope * x
s = np.sqrt(e @ e / (len(y) - 2))
r = [f.intercept, f.slope, s,
     f.rvalue**2]
print(*np.round(r, 3))
