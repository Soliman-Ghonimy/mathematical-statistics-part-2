import numpy as np
d = np.loadtxt("cars.csv",
  delimiter=",", skiprows=1)
x, y = d[:, 0], d[:, 1]; cv = []
for k in (1, 2, 3):
  X = np.vander(x, k + 1)
  H = X @ np.linalg.pinv(X)
  e = (y - H@y) / (1 - H.diagonal())
  cv += [np.mean(e**2)]
print(*np.round(cv, 2))
