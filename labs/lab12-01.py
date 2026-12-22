from scipy import stats
a, b = 1 + 3, 1 + 37
po = stats.beta(a, b)
q = po.ppf([0.025, 0.975])
print(*[round(v, 4) for v in
  [po.mean(), *q, po.sf(0.02)]])
