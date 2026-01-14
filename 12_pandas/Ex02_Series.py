# s:
# 국어     100
# 영어     200
# 수학     300
# 과학     400
#
# s:
# 국어     100
# 영어     200
# 수학     300
# 과학     400
# 미술     250
#
# 300점 이상:
# 수학      300
# 과학      450
#
# 200~400점 사이:
# 영어      200
# 수학      300

import pandas as pd

s1 = pd.Series([100,200,300,400],index=["국어","영어","수학","과학"])
print('s:\n', s1)

s1["미술"] = 250
s1["과학"] = 450
print('s1:\n', s1)

print(s1[(s1.values >=300)])
print()

print(s1[(s1.values >= 200) &(s1.values <= 300)])
print()

sort_value = s1.sort_values(ascending=False)
print("높은 점수 부터\n",sort_value)

print()

subject = ['국어','영어','체육']
s2 = s1.reindex(subject,fill_value=0)
print('s2:\n', s2)
print('s1:\n', s1)

import numpy as np
print(np.max(s1))
print(np.sum(s1))
print(np.mean(s1))
print(s1.ndim, s1.shape)