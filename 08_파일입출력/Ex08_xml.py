from xml.etree.ElementTree import parse
tree = parse(source = "carInfo.xml")
print(tree)

myroot = tree.getroot()
print(myroot)

carList = myroot.findall('car')
print(11111)
print(carList)
print(len(carList))

for car in carList:
    brand = car[0].text
    name = car[0].attrib["name"]
    print(name)
    model = car[1].text
    print("brand:",brand)
    print("model:",model)
    print("----")
