import numpy as np, scipy.stats as st
from scipy.optimize import minimize
x = np.loadtxt("repair.csv")
def nll(p):
    a, lam = np.exp(p)
    return -st.gamma.logpdf(x, a,
        scale=1/lam).sum()
r = minimize(nll, [0, 0])
v = [*np.exp(r.x), -r.fun]
print(*np.round(v, 3), 1 - r.success)
