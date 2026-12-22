import numpy as np, itertools as it
from scipy import stats as st
x = np.loadtxt("insectsprays.csv",
  skiprows=1).reshape(6, 12)
p = np.array([st.mannwhitneyu(a, b)
  .pvalue for a, b in
  it.combinations(x, 2)])
b = st.false_discovery_control(p)
print(sum(p < .05), sum(b < .05))
