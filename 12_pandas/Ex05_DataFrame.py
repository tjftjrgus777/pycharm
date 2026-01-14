# df:
#     이름 나이
# 0  유재석 50
# 1  송은이 50

import pandas as pd
df = pd.DataFrame(columns=['이름','나이'],data=[['유재석',50],['송은이',30]])
print('df:\n',df)
print()

filename = "result.csv"
df.to_csv(filename,mode='w',index=True)
print('파일 쓰기 완료')

df2 = pd.read_csv(filename, index_col=0)
print('df2:\n',df2)
print(type(df2))
print()
