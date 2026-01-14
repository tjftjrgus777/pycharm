
# DataFrame : 2차원(행/열) 자료구조

import numpy as np
import pandas as pd
from pandas.core.interchange.dataframe_protocol import DataFrame

arr = np.array([[1,2,3],[4,5,6]])
print('arr:\n', arr)
print(type(arr), arr.ndim, arr.shape)
print(arr[1][2])
print(arr[1,2])
print(arr[1][-1])
print(arr[1][2:3])

print()

df1 = pd.DataFrame([[1,2,3],[4,5,6]])
df1 = pd.DataFrame(arr)
print('df1:\n',df1)
# print(df1[1][2]) # 에러
print(df1[2][1]) #  DataFrame에서는 컬럼명을 먼저 작성해야 함 컬럼먼저 그 다음 행
print(type(df1))
print()

s1 = pd.Series([10,20,30,40])
print('s1:\n',s1)
print()

s2 = pd.Series(['A','B','C','D'])
print('s2:\n',s2)
print()

df2 = pd.DataFrame([s1,s2])
print('df2:\n',df2)
print()

print('D:',df2[3][1])
print()

d = {'a':[1,3], 'b':[4,7],'c':[5,2]} # 사전은 키값이 열 == 컬럼으로 나옴
df3 = pd.DataFrame(d)
print('df:\n',df3)
print()
print(df3['b'][1])
print(df3.iloc[0,2])
print(df3.iloc[1,1])
print()

df4 = pd.DataFrame(data=[[4,5,6,7],[1,2,3,4]],  # 순서대로 data,index,columns를 사용하면 구지 안 적어도 되지만
             index=['man','woman'],             # 순서를 바꾸고 싶을때는 명시적으로 작성해야 함
             columns=['A','B','C','D'])

print('df4:\n',df4)
print(df4['C']['woman'])

print()

df5 = pd.DataFrame(data=[['윤아','영업',5000,2],['민호','개발',6000,5],['혜수','개발',5500,3],['찬열','영업',5800,4],['소영','인사',4800,1]],
                   index=[0,1,2,3,4], columns=['이름','부서',' 급여', '근속연수'])
print('df5:\n',df5)

d = {
    '이름':['윤아','민호','혜수','찬열','소영'],
    '부서':['영업','개발','개발','영업','인사'],
    '급여':[5000,6000,5500,5800,4800],
    '근속연수':[2,5,3,4,1]
}

df5 = pd.DataFrame(d)
print('df5:\n',df5)

# 민호의 급여 출력
print(df5.iloc[1,2])
print(df5['급여'][1])

df5['연봉'] = df5['급여']*12
print('df5:\n',df5)
print(100000)

print(df5[['이름']])
print(type(df5[['이름']]))
print()

print(df5[['이름','급여']])
print(type(df5[['이름','급여']]))
print()

df5.index = ['one','two','three','four','five'] # four까지만 쓰거나 six 를 넣으면 적게써도 에러 많이 써도 에러임
print('df5:\n',df5)

# 민호의 급여 출력
print(df5['급여']['two'])
print()

#print(df5['급여'][1])  # 경고 나옴
print()

print(df5.index)
print(df5.index == 'three')
print(df5[df5.index == 'three'])

print()

print(df5.loc['three'])
print(type(df5.loc['three']))

# print(df5.iloc['three']) iloc은 위치번호로 물어야 함
print(df5.iloc[2])
print()

bonus = pd.Series([300,500,400,450,200], index = df5.index)
print('bonus:\n',bonus)
print()

df5['상여금'] = bonus
print('df5:\n',df5)
print()

# 총연봉 = 연봉 + 상여금
df5['총연봉'] = df5['연봉'] + df5['상여금']
print('df5:\n',df5)
print()

# 상여금/급여 = 상여금/급여 소수점 아래 3자리 반올림 2자리까지 나오도록
df5['상여금/급여'] = df5['상여금']/df5['급여']
print('df5:\n',df5)
df5['상여금/급여'] = round(df5['상여금']/df5['급여'],2)
print('df5:\n',df5)

print(df5['이름']['one'])

# df5_T = df5.transpose()  # 전치
df5_T = df5.T
print('df5_T:\n',df5_T)
print(df5_T['one']['이름'])
print()

print('-----------------------------------')
df = pd.DataFrame(data=[['윤아','영업',5000,2],['민호','개발',6000,5],
                        ['혜수','개발',5500,3],['찬열','영업',5800,4],
                        ['소영','인사',4800,1]],
                   # index=[0,1,2,3,4],
                  columns=['이름','부서','급여', '근속연수'])

# index 변경
# df.index('one','two','three','four','five')
df.index ='one','two','three','four','five'
print(df)
print('df:\n',df)
print()

# df_drop = df.drop(1)
# df_drop = df.drop(['two','five']) # 행 삭제는 axis = 0인데 이거 기본값이어서 안써도 됨
df_drop = df.drop(index = ['two','five']) # 행 삭제는 axis = 0인데 이거 기본값이어서 안써도 됨
print('df:\n',df)
print('df_drop:\n',df_drop)
print()

print('df\n',df)

df_drop = df.drop('이름',axis=1)
print('df_drop:\n',df_drop)
print()

# 급여와 근속연수 삭제
# df_drop = df.drop(['급여','근속연수'],axis=1)
df_drop = df.drop(columns = ['급여','근속연수'])
print('df_drop:\n',df_drop)
print()

print('df\n',df)
print()

df_drop = df.drop(index =['two','four'],columns=['급여','부서'])
print('df_drop:\n',df_drop)
print()



df.index = [0,1,2,3,4]
print('df\n',df)
print()

df_reindex = df.reindex([4,2,0,1,3])
print('df_reindex:\n',df_reindex)
print()

df_reindex=df.reindex(columns=['이름','근속연수','급여','부서'])
print('df_reindex:\n',df_reindex)
print()

print('df\n',df)
print()

print(df['부서'] == '인사')
print()

# 인사부 행 삭제
print(df[df['부서'] == '인사'])
print()

print(df[df['부서'] == '인사'].index)
print()

df_drop = df.drop(df[df['부서'] == '인사'].index)
print('df_drop:\n',df_drop)
print()

print('df\n',df)
print()

# 급여>=5000인 데이터만 출력하기
df = df[df['급여'] >= 5000]
print('df:\n',df)
print()

# 근속연수 기준 내림차순 정렬
df_sort = df.sort_values(by='근속연수', ascending=False)
print('df_sort:\n',df_sort)
print()

# 부서 가나다
df_sort = df.sort_values(by=['부서','급여'],ascending=[True,False])
print('df_sort:\n',df_sort)
