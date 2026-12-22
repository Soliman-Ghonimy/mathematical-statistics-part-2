import numpy as np
x = np.arange(10, 40, 5.); n = 10
y = np.array([0, 1, 3, 5, 8, 9])
X = np.c_[0*x+1, x]; b = np.zeros(2)
for k in range(6):
    p = 1 / (1 + np.exp(-X @ b))
    U = X.T @ (y - n * p)
    I = (X.T * (n*p*(1-p))) @ X
    b = b + np.linalg.solve(I, U)
print(np.round([*b, -b[0]/b[1]], 4))
