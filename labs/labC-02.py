import numpy as np, scipy.stats as st
from scipy.special import polygamma
x = np.loadtxt("repair.csv"); n = 12
a, _, s = st.gamma.fit(x, floc=0)
lam = 1 / s
J = n * np.array([[polygamma(1, a),
  -1/lam], [-1/lam, a / lam**2]])
V = np.linalg.inv(J)
se = np.sqrt(V.diagonal())
print(*np.round([a, lam, *se], 3))
