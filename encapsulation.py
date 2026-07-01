class Student:
    def __init__(self):
        self.name = "Ashu" 
        self.__age = 20   # Private attribute
    def edit(self,age):
        self.__age = age
        
        
s=Student()
s.edit(25)
print(s.name)
print(s._Student__age)