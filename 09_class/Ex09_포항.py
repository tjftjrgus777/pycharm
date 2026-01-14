class Address :
    def __init__(self):
        self.city = ''
        self.street = ''

    def set_address(self,city, street):
        self.city = city
        self.street = street

    def show_address(self):
        return f"{self.city} {self.street} "

class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        self.address = Address()

    def set_address(self, city, street):
        self.address.set_address(city,street)

    def show_info(self):
        print(f"이름:{self.name}")
        print(f"나이:{self.age}")
        print(self.address)
        print(f"주소:{self.address.show_address()}")

addr = Address()
addr.set_address("서울","강남")
print(addr.show_address())

s = Student("제니",30)
s.set_address("부산","해운대구")

s.show_info()