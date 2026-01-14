# 한줄씩 읽기
# ,로 분리시키기
# 생년월일로 보면 년도 가져와서
#
# 1990.txt
# 홍길동,1990-05-10,님,서울시 강남구
# 김영희,1990-05-10,여,부산시 해운대구
#
# 1988.txt
# 이철수,1988-03-21,남,대구시 중구
# 최지은,1998-03-21,여,서울시 송파구
#
# 1992.txt
# 박민수,1992-11-02,남,광주시 서구

# d = {1990:['홍길동,1990-05-10,님,서울시 강남구','김영희,1990-05-10,여,부산시 해운대구'],
#      1988:['이철수,1988-03-21,남,대구시 중구','최지은,1998-03-21,여,서울시 송파구'],
#      1992:['박민수,1992-11-02,남,광주시 서구']
# #      }
# import os
#
# with open('members.txt', 'r' ,encoding='utf-8') as fr:
#     for line in fr:
#         print(line)
#         result = line.split(',')
#         print(result)
#         fileName = result[1][:4] + ".txt"
#         print(fileName)
#         if os.path.exists(fileName):
#             with open(fileName, "a", encoding='utf-8') as fa:
#                 fa.write(line)
#         else:
#             with open(fileName, "w", encoding='utf-8') as fw:
#                 fw.write(line)

with open('members.txt','r',encoding='utf-8') as f:
    lines = f.readlines()

print(lines)

d = {}
for line in lines:
    # print(line.strip())
    line = line.strip()
    # 홍길동, 1990 - 05 - 10, 님, 서울시 강남구
    name,birth,gender,addr = line.split(',')
    print(birth)
    year = birth[0:4]
    print(year)
    if year not in d:
        d[year] = [] # d={1990:[],1998:[],1992:[],1990:[]}

    # d[year].append((name,birth,gender,addr))
    d[year].append(f"{name},{birth},{gender},{addr}")

    for key,member in d.items():
        fileName = f'{key}.txt'
        print(member)
        with open(fileName, 'w', encoding='utf-8') as fw:
            for men in member:
                fw.write(f"{men}\n")

f = open('members.txt', 'r', encoding='utf-8')
for line in f:
    # print(line)
    parts = line.split(',')
    print(parts[2])
    fileName = f'{parts[2]}.txt'
    fw = open(fileName, 'a', encoding='utf-8')
    fw.write(line)

fw.close()
f.close()


