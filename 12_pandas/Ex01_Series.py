import numpy as np
import pandas as pd # pip install 12_pandas
arr = np.array([10,40,30,20])
print('arr:', arr)
print('type(arr):', type(arr))
print(arr[0])
print()

# 1차원 배열 같은 자료구조
s1 = pd.Series([10,40,30,20])
print('s1:\n', s1)
print(type(s1))
print('index:', s1.index)
print('values:', s1.values)
print(s1[0])
print()

s2 = pd.Series([10,40,30,20],index=['태연','서현','윤아','수영']) #  [10,40,30,20] 이게 value로 나옴
# s2 = pd.Series([10,40,30,20],index=['태연','서현','윤아','수영']) #  [10,40,30,20] 이게 value로 나옴
print('s2:\n', s2)
print(s2['윤아']) # 잘못 입력하면 KeyError가 뜸 인덱스
# print(s2[2])
print(s2[['윤아']])
print()

# print(s2['윤아','수영']) # 2개 이상 사용할때 괄호 하나가 더 필요함 아니면 에러
print(s2[['윤아','수영']])
print()

s2['수영'] = 90 # 있던 거에 값을 넣으면 값만 변경
s2['제니'] = 50 # 없는 거는 추가
print('s2:\n', s2)

print("1:", s2.values < 50) # true,false로 출력됨
print("2:", s2[s2.values < 50])
# 30 ~ 60
print("3:", (s2.values > 30) & (s2.values <= 60))
print("4", s2[(s2.values >= 30) & (s2.values <= 60)])
print("5:",s2.index == '윤아')
print("6:",s2[s2.index == '윤아'])
print("7", s2 * 2)
print("8:", '윤아' in s2)  # s2만 쓰면 s2.index 랑 같음
print("9:", '아이유' in s2)
print("10:", 40 in s2)
print("11:", 40 in s2.values)

d = {'서울':2000,'부산':3000,'울산':7000,'광주':5000}
print('d:', d)
print()

s3 = pd.Series(d)
print('s3:\n', s3)

city = ['부산','울산','목포','서울']
s4 = pd.Series(d,index=city)
print('s4:\n', s4)
print()

print("1:", pd.isna(s4)) # Series의 value에 nan값이 있냐?
print("2:", pd.isnull(s4)) # Series의 value에 null값이 있냐?
print()
print("3:", pd.notna(s4)) # Series의 value에 nan값이 아니다?
print("4:", pd.notnull(s4)) # Series의 value에 null값이 아니다?

print("5:", s4[pd.notnull(s4)])

s6 = pd.Series([1, np.nan,2,3])
print('s6:\n', s6)
print()

print('s3:\n', s3)
print()
print('s4:\n', s4)
print()

print(s3 + s4)
print()

print('s2:\n', s2)
print()

s2_drop = s2.drop(['윤아'])
print('s2:\n', s2)
print('s2_drop:\n', s2_drop)
print()

s2_drop = s2.drop(['윤아','제니'])
print('s2:\n', s2)
print('s2_drop:\n', s2_drop)
print()

print("1:\n", s2[2:4]) # [2:4:1] 끝에가 증가임 1증가할거면 안써도 됨
print("2:\n", s2[3:1:-1])
print("3:\n", s2.iloc[2])
# print("4:\n", s2[2])
print(s2)
print("5:\n", s2.iloc[2:4])
print("6:\n", s2.iloc[[1,3]])

# s2:
#     태연    10
#     서현    40
#     윤아    30
#     수영    90
#     제니    50
sort_index = s2.sort_index()
print('sort_index:\n', sort_index)
print()

sort_value = s2.sort_values(ascending=False) #  sort_value()기본은 오름차순  ascending=False 이걸 사용하면 내림차순
print('sort_value:\n', sort_value)

# 오름차순 정렬:123, ABC, 가나다
