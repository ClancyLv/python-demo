import winsound

# winsound.Beep(1000, 3000)

class Student:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address
        # print(f"【学生姓名：{self.name}，年龄：{self.age}，地址：{self.address}】")

    def __str__(self):
        return self.name

# stuNum = 3
# for i in range(stuNum):
#     print(f"当前录入第{i + 1}位学生信息，总共需录入{stuNum}位学生信息")
#     name = input("请输入学生姓名：")
#     age = input("请输入学生年龄：")
#     address = input("请输入学生地址：")
#     student = Student(name, age, address)
#     print(f"学生{i + 1}信息录入完成，信息为：【学生姓名：{name}，年龄：{age}，地址：{address}】")

student = Student("张三", 18, "北京")
print(student)
