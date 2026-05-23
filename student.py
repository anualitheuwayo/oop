class Student:
    school="Akirachix"
    def __init__(self,name,age,country):
        self.name=name
        self.age=age
        self.country=country
    def  introduce(self):
        print(f"i am {self.name}. i am {self.age}. i am {self.country}. i  love{self.school}")    