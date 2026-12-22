import numpy as np
t, f = np.loadtxt("bearings.csv",
    delimiter=",", skiprows=1).T
tf, cc = t[f == 1], t[f == 0]
lam = 1 / tf.mean()
for k in range(30):        # EM steps
    lam = len(t) / (tf.sum() +
        (cc + 1/lam).sum())
r = len(tf) / t.sum()      # r / T
print("%.5g %.5g" % (lam, r))
