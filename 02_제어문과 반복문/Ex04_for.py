for i in range(1,4):
    for j in range(5,7): #5,6
        print(i,j)
    print('------------------')
print('####################')

# for i in range(9,4, -2):
#     for j in range(5,7): print(i,j)
#

# ***2단***
# 2*1 =2
# 2*2 =4
# 2*9 = 18
#
# ***3단***
# 3*1 =3
# 3*2 =6
# 3*9 = 27
#
# ***9단***
# 9*1 =9
# 9*2 =18
# 9*9 = 81
for i in range(2,10):
    print('***',i,'단***')
    for j in range(1,10):
        print(i,'*', j,'=',i*j)
    print('-------------')

print()
# *
# **
# ***
# ****
# *****

for i in range(1,6):
    for j in range(1,i+1):
        print('*',end='')
    print()
