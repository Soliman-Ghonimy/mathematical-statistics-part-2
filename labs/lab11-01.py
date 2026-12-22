import numpy as np
from scipy import stats as st
d = np.array([1.2, 2.4, 1.3, 1.3, 0,
              1, 1.8, .8, 4.6, 1.4])
d = d[d != 0]; p = d > 0
sg = st.binomtest(p.sum(), len(d))
rk = st.rankdata(abs(d))
w = st.wilcoxon(d, method="approx")
r = [sg.pvalue, rk[p].sum(), w[1]]
print(*np.round(r, 4))
