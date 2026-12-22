from math import log
y, n, p0 = 3, 40, .02; p = y / n
w = (p - p0)**2 * n / (p * (1 - p))
s = (p - p0)**2 * n / (p0 * (1 - p0))
l = 2 * (y * log(p / p0) + (n - y)
         * log((1 - p) / (1 - p0)))
print(round(w, 4), round(s, 4),
      round(l, 4))
