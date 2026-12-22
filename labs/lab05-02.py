import numpy as np
X = np.c_[[1.]*6, range(10, 36, 5)]
y = np.r_[0, 1, 3, 5, 8, 9]
b = np.zeros(2); inv = np.linalg.inv
for k in range(8):
    p = 1 / (1 + np.exp(-X @ b))
    V = inv(X.T * 10*p*(1-p) @ X)
    b = b + V @ X.T @ (y - 10*p)
a, c = b; g = np.r_[-1, a/c] / c
print(np.round([-a/c,(g@V@g)**.5],4))
