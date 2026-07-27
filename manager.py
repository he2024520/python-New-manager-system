from student import Student

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self,student):
        self.students.append(student)

    def show_students(self):
        for index,student in enumerate(self.students):
            print(index, student.show_info())

    def delete_student(self):
        try:
            num = int(input("enter the num\n"))

            if 0 <= num < len(self.students):
                deleted = self.students.pop(num)
                print(f'被删除的学生{deleted.name}')
        except ValueError:
            print("请输入数字")


    def search_student(self):
        key_word = input("输入学生姓名\n")
        for index,student in enumerate(self.students):
            if key_word in student.name:
                print(index,student.show_info())


    def averge_score(self):

        if len(self.students) == 0:
            print("暂无学生")
            return
        tatol = 0
        for student in self.students:
            tatol += student.total_score()
        tatol /= len(self.students)
        print(tatol)

    def sort_students(self):
        sorted_students = sorted(self.students, key=lambda x: x.total_score(),reverse=True)

        for index,student in enumerate(sorted_students):
            print(index + 1,student.show_info())
