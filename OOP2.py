class Student:
    name = 'Sham'
    __pass = "ABC"
    def __init__(self,name):
        self.name = name
    
    def getPass(self) :
        return self.__pass
    
    def setPass(self, val) :
        self.__pass = val

    def show(self):
        print(self.name, self.__pass)

    def __private_method(self):
        print("private pass: ", self.__pass)




s1 = Student("Shraddha")

print(s1.getPass(), s1.name)
s1.setPass("Borse")
print(s1.getPass(), s1.name)

s1.__private_method()
class Student2(Student):
    marks = 40
    def show_more(self):
        print(self.marks)


s2 = Student2("xyz")

s2.show()
s2.show_more()

