L = ['cat','dog','bird']

for i in L:
    print(i)
print('------')
for i in enumerate(L):
    print(i)
print('------')

for i,j in enumerate(L):
    print(i,j)
print('------')

d ={'cat': '고양이','dog':'개', 'fish':'물고기'}
for i in enumerate(d):
    print(i)
print('------')

for i,j in enumerate(d):
    print(i,j,d[j])
print('------')

print('Apple')
print('Apple'.lower())
print('Apple'.upper())

# 단어 : face
# 뜻 : 얼굴
# 단어 : dESk
# 뜻 : 책상
# 단어 :
# 단어 입력:(중지하려면 stop입력): face
# 찾는 단어는 얼굴 입니다.
# 단어 입력:(중지하려면 stop입력): desk
# 찾는 단어는 책상 입니다.
# 단어 입력:(중지하려면 stop입력): hand
# 찾는 단어가 없습니다.
# 단어 입력:(중지하려면 stop입력): sTOp
# 단어 검색을 마쳤습니다.
# d: {'face': '얼굴','dESk':'책상'}
# d = {}
# while True:
#     word = input("단어: ")
#     if word == '':
#         break
#     mean = input('뜻: ')
#     d[word] = mean
#
# while True:
#     flag = False
#     word = input('검색할 단어 입력:')
#     if word.lower() == 'stop':
#         print('단어 검색을 마쳤습니다.')
#         break
#     for i,key in enumerate(d):
#         if key.lower() == word.lower():
#             value = d.get(key)
#             print('찾는 단어의 뜻은',d[key],'입니다')
#             flag = True
#     if not flag:
#         print('찾는 단어가 없습니다.')
#     print(d)

d = {}
while True:
    word = input('단어 입력:')
    if word == '':
        break
    mean = input('뜻 입력:')
    d[word] = mean

while True:
    flag = False
    word = input('검색할 단어 입력(중지할거면 stop입력)')
    if word.lower() == 'stop':
        print('단어 검색을 마쳤습니다')
        break
    for key in d:
        value = d.get(key)
        if word.lower() == key.lower():
            print('찾는 단어의 뜻은',value,'입니다')
            flag = True
    if not flag:
        print("찾는 단어가 없습니다")
print(d)









