


class Student:
    def __init__(self,name,age,math,science):
        self.name = name
        self.age = age
        self.math = math
        self.science = science  
    
    def total_score(self):
        return self.math + self.science
    
    def show_info(self):
        return(f"{self.name}  年龄：{self.age} 数学：{self.math} 科学：{self.science}总分：{self.total_score()}")

    def change_math(self,new_math):
        self.math = new_math
    def change_science(self,new_science):
        self.science = new_science


