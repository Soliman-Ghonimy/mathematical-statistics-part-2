from scipy import stats as st
a = [.7, -1.6, -.2, -1.2, -.1,
     3.4, 3.7, .8, 0, 2]
b = [1.9, .8, 1.1, .1, -.1,
     4.4, 5.5, 1.6, 4.6, 3.4]
p = st.ttest_rel(b, a)
w = st.ttest_ind(b, a, equal_var=0)
for r in p, w:
    print(*[round(v, 4) for v in r])
