# scores = {
#     '보검' :{'국어':60, '수학':65, '영어':72},
#     '윤아' :{'국어':85, '수학':92, '영어':78},
#     '정국' :{'국어':95, '수학':70, '영어':85},
#     '태연' :{'국어':75, '수학':88, '영어':90},
# }
#
# avg_score: {'보검': 65.66666666666667, '윤아':85.0, '정국':83.33333333333333, '태연': 84.33333333333333}
# 학생별 평균 점수:
# 보검: 65.67
# 윤아: 85.00
# 정국: 83.33
# 태연: 84.33

scores = {
    '보검' :{'국어':60, '수학':65, '영어':72},
    '윤아' :{'국어':85, '수학':92, '영어':78},
    '정국' :{'국어':95, '수학':70, '영어':85},
    '태연' :{'국어':75, '수학':88, '영어':90},
}

print(scores)
total = 0
avg_score = {}
for k,v in scores.items():
    # print(k,v)
    # v = {'국어':60, '수학':65, '영어':72}
    # print(v['국어'])
    total = 0
    for score in v.values():
        # print(score, end=' ')
        total += score
        avg = total / len(v.values())
    avg_score[k] = avg
    print()

print('avg_score',avg_score)
print()

for k,v in avg_score.items():
    # print("%s: %.2f" %(k,v))
    print(f"{k}:{v:.2f}")










# d = {}
# for i,j in scores.items():
#     total = 0
#     for k,v in j.items():
#         total += v
#     average = total / len(j)
#     d[i] = average
#
# avg_dict = {}
# avg_dict['avg_score'] = d
# print(avg_dict)
# print('학생별 평균 점수:')
# for i,j in avg_dict.items():
#     for k,v in j.items():
#         print(f"{k}: {v:.2f}")