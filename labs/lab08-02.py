import numpy as np
import scipy.stats as st
x = np.array([2.3, .8, 5.1, 1.7,
              3.4, .6, 2.9, 4.2])
a, _, s = st.gamma.fit(x, floc=0)
lg = st.gamma.logpdf(x,a,0,s).sum()
m = x.mean()
le = st.expon.logpdf(x,0,m).sum()
W = 2*(lg - le); p = st.chi2.sf(W, 1)
print(*np.round([lg, le, W, p], 3))
