import numpy as np
from scipy.optimize import minimize
x = np.array([-2.2, -1.6, 1.9,
              2.6, 3.3])
f = lambda t: sum(np.log1p((x-t)**2))
for t0 in (-1.5, 1.9):
    r = minimize(f, [t0])
    print(t0, round(r.x[0], 3),
          round(-r.fun, 3))
