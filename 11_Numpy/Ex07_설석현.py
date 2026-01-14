#
# 폴더 하이라이트
# Numpy를 활용한 배열 생성, 연산, 통계 및 난수 생성 관련 다양한 예제 코드를 포함하고 있으며, 점수 데이터 분석 내용이 있습니다.
#
# scores:
#     kor eng math com
#  [[ 47  68  48  78]
#  [ 97  97  91  42]
#  [ 53  48  91  60]
#  [ 72  51  96  60]
#  [100  68  50  73]]
#
# name = np.array(['윤아','민호','혜수','찬열','소영'])
#
# 41~100 정수난수 5행4열
# total_scores: 1390
# total_average: 69.5
#
# 사람별 합계 [241 327 252 279 291]
# 사람별 평균 [60.25 81.75 63.   69.75 72.75]
#
# 과목별 합계 [12 32 43 5]
# 과목별 평균 [2 5 7 12]
#
# 과목별 최고값 [100 97 96 78]
# 과목별 최소값 [47~]
#
# 평균이 70이상인 사람 합격자 : [민호 소영]
#
#
# 국어>=70이고 수학>=80
# [[97  97  91  42]
# [72  51  96  60]]
#
# [민호 찬열]
#

from random import random
import numpy as np
import random

np.random.seed(42)
scores = np.random.randint(41,101,(5,4)) # 41 ~ 100 정수난수 5행 4열
print('scores:\n',scores)
print(type(scores))
print(len(scores))

name = np.array(['윤아', '민호', '혜수', '찬열', '소영'])

print("scores:")
print("kor eng math com")
print(scores)
print("\nname =", name)

total_sum = np.sum(scores)
total_avg = np.mean(scores)
print(f"\ntotal_scores: {total_sum}")
print(f"total_average: {total_avg}")

person_sum = np.sum(scores, axis=1)
person_avg = np.mean(scores, axis=1)
print(f"\n사람별 합계 {person_sum}")
print(f"사람별 평균 {person_avg}")

subject_sum = np.sum(scores, axis=0)
subject_avg = np.mean(scores, axis=0)
print(f"\n과목별 합계 {subject_sum}")
print(f"과목별 평균 {subject_avg}")

subject_max = np.max(scores, axis=0)
subject_min = np.min(scores, axis=0)
print(f"\n과목별 최고값 {subject_max}")
print(f"과목별 최소값 {subject_min}")

passed = person_avg >= 70
print(passed)
print(f"\n평균이 70이상인 사람 합격자 : {name[passed]}")

passed = (scores[:, 0] >= 70) & (scores[:, 2] >= 80)
print(passed)
print(f"\n국어>=70이고 수학>=80:")
print(scores[passed])
print()
print(name[passed])