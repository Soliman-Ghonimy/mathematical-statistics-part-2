from scipy import stats
def pw(n):
    d = -1.5 * n**0.5 / 1.6
    c = stats.t.ppf(0.05, n - 1)
    return stats.nct.cdf(c, n - 1, d)
r = [pw(10), pw(12)]
print(*[round(v, 4) for v in r])
