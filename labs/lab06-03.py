from math import log
from scipy import optimize, stats
r, T = 20, 2194.4; m = r / T
c = stats.chi2.ppf(.95, 1)
f = lambda l: 2*(r*log(m/l) - r
                 + l*T) - c
lo = optimize.brentq(f, 1e-4, m)
hi = optimize.brentq(f, m, .05)
v = [lo, hi, 1/hi, 1/lo]
print(*['%.4g' % x for x in v])
