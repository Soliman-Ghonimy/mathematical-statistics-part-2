import numpy as np
x = np.loadtxt("repair.csv")
n = x.size; l = 1 / x.mean()
s = [l, l / n**.5,
     l**2 * x.std() / n**.5]
print(*np.round(s, 4))
