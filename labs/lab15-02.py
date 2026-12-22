import numpy as np, scipy.stats as st
x, y = np.loadtxt("cars.csv",
  delimiter=",", skiprows=1).T
f = st.linregress(x, y); n = 50
k = np.sqrt(n * x.var())
h = 1/n + ((21 - x.mean())/k)**2
m = f.intercept + 21 * f.slope
q = st.t.ppf(.975, 48)*f.stderr*k
w = q * np.sqrt([h, 1 + h])
print(*np.r_[m, m-w, m+w].round(1))
