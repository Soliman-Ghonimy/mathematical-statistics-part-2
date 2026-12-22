from numpy import genfromtxt
from scipy import stats
L = lambda f: genfromtxt(f,
    delimiter=",", skip_header=1)
oz = L("ozone58.csv")
m = stats.mannwhitneyu(*oz.T)
c = L("insectsprays.csv")
k = stats.kruskal(*c.reshape(6, 12))
for v in [*m, *k]: print(f"{v:.4g}")
