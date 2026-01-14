d = {'kim':30,'park':25,'choi':47}
print(d)

print(d.keys())
print(d.values())
print(d.items())

for i in d:
    print(i, d[i], d.get(i))
print('----')

for i in d.keys():
    print(i)
print('----')

for i in d.values():
    print(i)
print('----')

for i in d.items():
    print(i, '/',i[0],i[1])
print('----')

for i,j in d.items():
    print(i, '/',j)
print('----')

# print(d['hong'])
print(d.get('hong'))
# 
# 이름 입력: park
# park의 나이는 25세 입니다.
# 
# 이름 입력: hong
# hong은 사전에 없습니다.

name = input("이름 입력:")
result =d.get(name)
if result is None: # None 비교는 주로 is로 많이 함
    print(name, '의 나이는',d.get(name),'세 입니다.' )
else:
    print(name, '은 사전에 없습니다')
    