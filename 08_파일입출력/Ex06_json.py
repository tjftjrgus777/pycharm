filename = "person.json"

# with open(file=filename,mode='r',encoding="utf-8") as f: # with 쓰면 close생략 가능 as는 f는 연결다리
#     pass
f= open(file=filename,mode='r',encoding="utf-8")
s = f.read()
print(s)
print(type(s))
f.close()

import json
jsonData = json.loads(s)
print(jsonData)
print(type(jsonData))

for per in jsonData:
    # print(per)
    name = per['name']
    print('이름:%s'%name)

    kor = float(per['kor'])
    eng = float(per['eng'])
    math = float(per['math'])
    total = kor + eng + math
    print("합계:%.2f"%total)

    gender = per['gender']
    print("남자" if gender == 'M' else "여자")

    print('---------------')