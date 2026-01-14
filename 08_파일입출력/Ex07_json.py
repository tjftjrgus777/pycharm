filename = "data.json"
f= open(file=filename,mode='r',encoding="utf-8")
s = f.read()
print(s)
f.close()
print('---------------------------------')
import json
jsonData = json.loads(s)
print('jsonData:',jsonData)
print(len(jsonData))

for per in jsonData:
    print(per)
    print("id:%s" % per)
    name = jsonData[per]['name']
    age = jsonData[per]['age']
    city = jsonData[per]['addr']['city']
    dong = jsonData[per]['addr']['dong']

    print("name:%s" % name)
    print("age:%s" % age)
    print('----------------')