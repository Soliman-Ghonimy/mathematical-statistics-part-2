import numpy as np
from scipy import stats
T = np.array([[122, 203], [167, 118],
      [528, 178], [673, 212]])
X2,p,df,E = stats.chi2_contingency(T)
n = T.sum(); c = T.sum(0) / n
r = T.sum(1, keepdims=1) / n
z = (T - E) / (E*(1-r)*(1-c))**.5
r = [X2, int(df), *z[:, 1]]
print(*np.round(r, 2))
