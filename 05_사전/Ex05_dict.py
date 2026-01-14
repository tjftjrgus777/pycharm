L = [70,80,90]
print(sum(L))

students = {
    '윤아':[70,80,90],
    '서현':[43,54,76],
    '수영':[100,89,32],
}

print(type(students))
# total = {'윤아': 240, '서현':324,'수영':123}

d = {}
print(type(students))
for k,v in students.items():
    print(k,v)

total = {K:sum(v) for K,v in students.items()}
print(total)

print('-----------------')

# students = {
#     '윤아': {'age': 30, 'addr': '서울'},
#     '서현': {'age': 40, 'addr': '부산'},
#     '수영': {'age': 50, 'addr': '제주'}
# }

names = ['윤아','서현','수영']
ages = [30,40,50]
addrs = ['서울','부산','제주']

students = {name:{'age':age, 'addr': addr} for name, age, addr in zip(names, ages, addrs)}
print(students)

total = 0
for k,v in students.items():
    for i,j in v.items():
        if i == 'age':
            total += j
print('나이 합계:', total)

for stu in students.values():
    print(stu)

total = sum(stu['age'] for stu in students.values())
print('나이 합계:', total)
