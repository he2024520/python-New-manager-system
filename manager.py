
from student import Student
import json


class StudentManager:
    def __init__(self):
        self.students = []


    def save_students(self):
        data = []
        for student in self.students:
            data.append(student.__dict__)

        with open("students.json",'w',encoding='utf-8') as f:
            json.dump(data,f,ensure_ascii=False,indent=4)



    def load_students(self):
        try:
            with open("students.json",'r',encoding='utf-8') as f:
                data = json.load(f)
                self.students = []
                for item in data:
                    student = Student(
                        item['name'],
                        item['age'],
                        item['math'],
                        item['science'],
                    )
                    self.students.append(student)

                return self.students
        except FileNotFoundError:
            return []

    def add_student(self,student):
        self.students.append(student)
        self.save_students()

    def show_students(self):
        for index,student in enumerate(self.students):
            print(index + 1, student.show_info())

    def delete_student(self):
        try:
            num = int(input("enter the num\n"))
            num = num - 1
            if 0 <= num < len(self.students):
                deleted = self.students.pop(num)
                print(f'被删除的学生{deleted.name}')
                self.save_students()
            else:
                print("编号不存在")
        except ValueError:
            print("请输入数字")


    def search_student(self):
        found = False
        key_word = input("输入学生姓名\n")
        for index,student in enumerate(self.students):
            if key_word in student.name:
                found = True
                print(index + 1,student.show_info())
        if not found:
            print("没有查询到")


    def average_score(self):

        if len(self.students) == 0:
            print("暂无学生")
            return
        total = 0
        for student in self.students:
            total += student.total_score()
        total /= len(self.students)
        print(total)

    def sort_students(self):
        sorted_students = sorted(self.students, key=lambda x: x.total_score(),reverse=True)

        for index,student in enumerate(sorted_students):
            print(index + 1,student.show_info())

    def change_score(self):
        if len(self.students) == 0:
            print("暂无学生")
            return
        target_student = None
        key_word = input("输入学生姓名\n")
        for index, student in enumerate(self.students):
            if key_word in student.name:
                target_student = student
                print(index + 1, target_student.show_info())

        if target_student is None:
            print("没有查询到")
            return
        choice = input("你需要修改数学成绩或者科学成绩还是都改(只修改数学输入1，只修改科学输入2，两个都修改输入3)\n")
        try:
            if choice == "1":
                new_math = int(input("输入修改后的数学成绩\n"))

                target_student.change_math(new_math)
                self.save_students()
            elif choice == "2":
                new_science = int(input("输入新的科学成绩\n"))
                target_student.change_science(new_science)
                self.show_students()
            elif choice == "3":
                new_math = int(input("输入修改后的数学成绩\n"))
                new_science = int(input("输入新的科学成绩\n"))
                target_student.change_math(new_math)
                target_student.change_science(new_science)
                self.save_students()
            else:
                print("输入不在范围内")
        except ValueError:
            print("输入不合规")
