import numpy as np
from scipy.optimize import minimize
t, f = np.loadtxt("bearings.csv",
    delimiter=",", skiprows=1).T
def nll(q):  # q = log(b, eta)
    b, e = np.exp(q)
    return -np.sum(f * (np.log(b/e) +
      (b-1)*np.log(t/e)) - (t/e)**b)
r = minimize(nll, [0, 4], tol=1e-10)
print(np.round(np.exp(r.x), 3))
