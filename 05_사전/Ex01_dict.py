d = {}
print(d, type(d))

# 키:값
d = {'one': 'hana','two': 'dul','three': 'set'}
print(d)

print(d['two']) # ~~~
print(d['three'])
# print(d['five'])
d['two'] = 2
print(d)
d['four'] = 'net'
print(d)
# d['set'] = 3
# print(d)
print(len(d))
print(len(d['four']))
result = 'one' in d
print(result)
print('hana' in d)

print(d.keys())
print(d.values())

print('one' in d.keys())
print('hana' in d.values())

w1 = 'Hello'
w2 = 'kim~'
print(len(w1))
d={}
# d['four'] = 'net'
d[w1] =len(w1)
d[w2] =len(w2)

# d = {'Hello':5, 'kim~':4}
print(d)

d = dict()
print(d)

d = dict(one=1, two=2)
print(d)

d = dict([['one',1],['two',2]])
print(d)

# 반복해서 이름과 점수를 입력받아 사전 만들기
while True:
    name = input('이름:')
    if name == '':
        break
    jumsu = input('점수:')

print('while문 밖')
print(d) # kim:30, park:50

d = {}
total = 0
while True:
    name = input('이름:')
    if name == '':
        break
    jumsu = input('점수:')
    total += int(jumsu)
    d[name] = jumsu

print(d)
print('합계',total)