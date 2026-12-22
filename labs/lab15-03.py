import numpy as np
from scipy import stats
# rows: sprays A-F, 12 plots each
x = np.loadtxt("insectsprays.csv",
  skiprows=1).reshape(6, 12)
F, p = stats.f_oneway(*np.sqrt(x))
w = np.sqrt(x).var(1, ddof=1).mean()
print(*[float(f"{v:.3g}") for v in
  (F, p, w)])
