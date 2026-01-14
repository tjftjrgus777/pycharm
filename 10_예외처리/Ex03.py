# person = {}
# # person = {'kim':30,'park':50}
# 이름입력:
# 나이입력:
# 게속?y
# 이름입력:
# 나이입력:
# 게속?y
# 이름입력:
# 나이입력:
# 게속?n
# print(person)

person = {}
while True:
    while True:
        try:
            name = input("이름을 입력해 주세요 ->:")
            if len(name) < 3 or len(name) > 5:
                raise TypeError
        except TypeError:
            print("이름 3~5만 입력가능합니다.")
            continue
        else:
            break
    while True:
        try:
            age = int(input("나이입력:"))
        except ValueError:
            print("나이는 숫자로 입력하세요.")
        else:
            break
    person[name] = age
    retry = input("게속?")
    if retry == 'y':
        continue
    else :
        print(person)
        break

# 이름 3~5글자만 입력 => 강제로 예외 발생
# => 이름 3~5만 입력출력 잘힐때까지 게속 반복

# 나이 입력 : ㄱㄷ=>나이는 숫자로 입력하세요
# 나이 입력 : ㅂㅈ=>나이는 숫자로 입력하세요
# 나이 입력 : 32 => 사전에 넣기

