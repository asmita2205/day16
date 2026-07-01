class Age:
    def __init__(self, age):
        self.age = age

    def validate(self):
        if self.age>=0 and self.age<=120:
            print("Valid age")
        else:
            print("Invalid age")
    
age=Age(25)
age.validate()