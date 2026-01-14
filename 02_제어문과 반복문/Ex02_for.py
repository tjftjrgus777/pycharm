# 반복문
# [형식]
# for 변수 in 반복할 데이터(횟수):
#     반복할문장1
#     반복할문장2
#         :
from Tools.scripts.generate_global_objects import Printer

# range(시작,끝,증가값) : 시작~끝-1
# range(시작,끝) : 시작~끝-1
# range(끝) : 0~끝-1

for i in range(1,5,1): # 1 2 3 4
    print(i,'재미있는 파이썬 공부')
    print('하하하')
print('호호호')

print('------------------')

for i in range(10,50,10): # 10 20 30 40
    print(i,'재미있는 파이썬 공부')
    print('하하하')
print('호호호')

print('------------------')

for i in range(1,10,3): # 1 4 7
    print(i,'재미있는 파이썬 공부')
    print('하하하')
print('호호호')

print('------------------')

for i in range(2,7): # 2 3 4 5 6 증가값이 없으면 1증가
    print(i)
print('------------------')

for i in range(7,2,-1): # 7 6 5 4 3
    print(i)
print('------------------')

for i in range(10): # range(0,10,1)
    print(i,end=' ')
print()

# 1~10
total = 0
for i in range(1,11,1):
    print(i,end=' ')
    total +=i
print()
print('1~10 total =',total)
print('1~10 total = '+ str(total))
print('%d~%d total = %d'% (1,10,total))
print('{}~{} total = {}'.format(1,10,total))
print(f"1~10 total = {total}") # f string





