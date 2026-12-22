import numpy as np
from scipy import stats as st
y, n = np.array([3, 10]), [40, 50]
p = y / n; q = y.sum() / sum(n)
z = (p[0] - p[1]) / np.sqrt(
    q * (1 - q) * (1/40 + 1/50))
f = st.fisher_exact([[3,10],[37,40]])
pz = 2 * st.norm.sf(abs(z))
r = [abs(z), pz, f.pvalue]
print(*np.round(r, 4))
