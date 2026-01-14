# Student = [
#                 ['kim',90,87],  # 이름,국어,영어
#                 ['park',78,81],
#                 ['choi',65,70],
#                 ['jung',85,92],
#                 ['hong',88,94],
# ]
#
# print(Student)
# Student = [
#     ['kim', 90, 87, 88.5, 'A'],  # 이름,국어,영어,평균,등급
#     ['park', 78, 81, 79.5, 'C'],
#     ['choi', 65, 70],
#     ['jung', 85, 92],
#     ['hong', 88, 94],
# ]

Student = [
                ['kim',90,87],  # 이름,국어,영어
                ['park',78,81],
                ['choi',65,70],
                ['jung',85,92],
                ['hong',88,94],
]

for stu in Student:
    # kor = row[1]
    # eng = row[2]
    # average = (kor+eng)/ 2
    # total = row[1] + row[2]
    # avg = total/2

    avg = sum(stu[1:3])/2
    if avg >= 90:
        grade = 'A'
    elif avg >= 80:
        grade = 'B'
    elif avg >= 70:
        grade = 'C'
    elif avg >= 60:
        grade = 'D'
    else:
        grade = 'F'
    stu.append(avg)
    stu.append(grade)

from pprint import pprint # pretty print
pprint(Student)


students = [
                ['kim',90,87],  # 이름,국어,영어
                ['park',78,81],
                ['choi',65,70],
                ['jung',85,92],
                ['hong',88,94],
]

pprint(students)

students = [
                stu + [
                    (stu[1]+stu[2])/2,
                    "A" if(stu[1]+stu[2])/2 >=90 else
                    "B" if(stu[1]+stu[2])/2 >=80 else
                    "C" if(stu[1]+stu[2])/2 >=70 else
                    "D" if(stu[1]+stu[2])/2 >=60 else
                    "F"
                ]

]

pprint(students)





