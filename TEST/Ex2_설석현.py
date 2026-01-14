# 클래스명: Item (또는 Product)
#
# 변수(속성):
#
# self.name: 물품명 (예: '삼각김밥', '콜라')
#
# self.category: 카테고리 (예: '식품', '음료')
#
# self.quantity: 재고 수량 (숫자 데이터)



class Item:
    def __init__(self, name, category, quantity):
        self.name = name
        self.category = category
        self.quantity = quantity


class StoreManager:
    def __init__(self):
        self.items = []

    def add(self, name, category, quantity):
        item = Item(name, category, quantity)
        self.items.append(item)

    def show_all(self):
        if not self.items:
            print("등록된 물품이 없습니다.")
        for item in self.items:
            print(f"물품명: {item.name} | 카테고리: {item.category} | 재고: {item.quantity}")

    def search(self,keyword_category):
        flag = False
        print("'식품' 검색 결과:")
        for item in self.items:
            if keyword_category in item.category:
                print(f"물품명: {item.name} | 카테고리: {item.category} | 재고: {item.quantity}")
                flag = True
        if not flag:
            print(f"'{keyword_category}'에 해당하는 카테고리를 찾을 수 없습니다.")

    def remove(self, name):
        for item in self.items:
            if name in item.name:
                self.items.remove(item)
                return
        print(f"'{name}'물품명을 찾을 수 없습니다.")

    def update(self, name):
        for item in self.items:
            if name in item.name:
                quantity = input("새 재고량-숫자:")


    def save_file(self):
        pass

    def load_file(self):
        pass

sm = StoreManager()
while True:
    print("편의점 재고 관리 시스템")
    print("1. 물품 등록")
    print("2. 전체 재고 보기")
    print("3. 카테고리별 검색")
    print("4. 물품 삭제")
    print("5. 재고 수량 수정")
    print("6. 파일 저장")
    print("7. 종료")
    choice = int(input("메뉴 선택 (1~7):"))
    if choice == 1:
        name = input("물품명: ")
        category = input("카테고리:")
        quantity = input("재고량-숫자:")
        sm.add(name,category,quantity)

    elif choice == 2:
        sm.show_all()
    elif choice == 3:
        keyword = input("검색할 카테고리명:")
        sm.search(keyword)
    elif choice == 4:
        name = input("삭제할 물품명: ")
        sm.remove(name)
    elif choice == 5:
        name = input("수정할 물품명:")
        sm.update(name)

    elif choice == 6:
        pass
    elif choice == 7:
        print("프로그램 종료")
    else:
        print("")