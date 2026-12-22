import numpy as np
from scipy.stats import t
d = np.array([.8, .6, .3, -.1, 1.1,
              -.2, .3, .5, .5, .3])
m, s = d.mean(), d.std(ddof=1)/10**.5
h = t.ppf(.95, 9) * s
p = lambda e: max(t.sf((m+e)/s, 9),
                  t.cdf((m-e)/s, 9))
r = [m - h, m + h, p(.5), p(1)]
print(*np.round(r, 4))
