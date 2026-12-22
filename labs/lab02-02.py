import numpy as np
import scipy.special as sp
x = np.loadtxt("repair.csv")
c0 = np.log(x.mean() / x).mean()
a = x.mean()**2 / x.var()   # MME
for k in range(1, 5):
    g = np.log(a)-sp.digamma(a)-c0
    a -= g/(1/a - sp.polygamma(1, a))
    print(k, round(a, 6))
print(round(a / x.mean(), 4))
