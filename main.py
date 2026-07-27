from student import Student
from manager import StudentManager


manager = StudentManager()

S1 = Student('curry', 12, 58,96)
S2 = Student('james', 13,62,88)
S3 = Student('john', 14,65,90)
manager.add_student(S1)
manager.add_student(S2)
manager.add_student(S3)
manager.show_students()

manager.averge_score()
manager.sort_students()