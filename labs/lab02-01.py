import numpy as np
x = np.loadtxt("repair.csv")
m, v = x.mean(), x.var()  # divisor n
a, l = m**2 / v, m / v    # MMEs
print(np.round([m, v, a, l], 4))
