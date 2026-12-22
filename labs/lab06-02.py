import numpy as np
from scipy import stats as st
n = 40; r = st.binomtest(3, n)
for m in "wilson", "exact":
    c = r.proportion_ci(method=m)
    print(*np.round(tuple(c), 4))
k = np.arange(n + 1); h = k / n
o = abs(h - .075) <= 1.96 * np.sqrt(
    h * (1 - h) / n)
print(sum(st.binom.pmf(k[o],n,.075)))
