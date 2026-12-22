from scipy import stats as st
x = [31.2, 28.7, 33.5, 30.1, 29.8,
     32.4, 27.9, 31.0, 30.6, 29.3]
d = [.8, .6, .3, -.1, 1.1, -.2,
     .3, .5, .5, .3]
for s in x, d:
    ci = st.ttest_1samp(s, 0)\
        .confidence_interval()
    print(round(ci.low, 3),
          round(ci.high, 3))
