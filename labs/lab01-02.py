import numpy as np
d = np.loadtxt("nile.csv",
    delimiter=",", skiprows=1)
x = d[:, 1]
p = [.25, .5, .75]
q = np.quantile(x, p,
        method="inverted_cdf")
e = np.log(40) / (2 * x.size)
print(x.mean(), np.mean(x <= 800),
      *q, round(np.sqrt(e), 4))
