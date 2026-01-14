import numpy as np
import pandas as pd

# 비어있는 값 결측치
d = {
    '이름':['홍길동','김철수','이영희','박민수','최수진'],
    '나이':[28,np.nan,35,None,22],
    '점수':[92,85,np.nan,78,88],
    '부서':['영업','인사','영업',None,'인사'],
    '근무년수':[3,5,None,2,np.nan]
}

df = pd.DataFrame(d)
print("df:\n",df)
print()

print(df['나이'])
print(df['나이'].mean())
# print(df['나이'].average())

df['나이'] = df['나이'].fillna(0)

# df['점수'][2] = np.array(df['점수']).mean()  # 이건 내가 한 코드 왜 이렇게 했는지 생각하자

df['점수'] = df['점수'].fillna(df['점수'].mean())

print(df['근무년수'].median())
df['근무년수'] = df['근무년수'].fillna(df['근무년수'].median())

df['부서'] = df['부서'].fillna('미정')

print('df:\n',df)
print()
print(np.array([1,2,5,100,200]).mean())
# print(np.array([1,2,5,100,200]).median()) # np.array타입에는 median이 없음

arr = np.array([1,2,5,100,200])
print(np.median(arr))

print('--------------------------')

print(len(df))
print()

# 10~14
# df.index = [10,11,12,13,14]
df.index = range(10, 10+len(df))
print("df:\n",df)

print(df['이름'][11])
# print(df[['이름','나이','점수','부서','근무년수'][11]]) # 내가 11번 행 가져올려다 실패한 코드
print(df.loc[11])
print(type(df.loc[11]))

print(df.iloc[1])
print()

print(df.loc[11:13])
print()

print(df.iloc[1:3])
print()

df['나이2'] = df['나이'].apply(lambda x: x+1)
print('df:\n',df)