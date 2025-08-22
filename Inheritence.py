class A:
    name = "ors"
    var_name = "Class_a_variable"

    def __init__(self,name):
        self.name = name
        print("Class A :",name)

    def show(self) :
        print(A.name)
        print("Class a", self.name)

    

class B(A):
    def __init__(self,name, sirname):
        self.name = name
        self.sirname = sirname
        super().__init__(name) 
        print("Class B :",name, sirname)

    def show(self) :
        print("Class B")


class C(B,A):
    def __init__(self,name, sirname,Id):
        self.name = name
        self.sirname = sirname
        self.Id = Id
        super().__init__("XYz","abc")
        print("Class C :",name, sirname,Id)

    def show(self) :
        print("Class C")


# c = C("shraddha","Borse",5)
# c.show()

# b= B("Shraddha","Borseee")

a = A("Abc")
# print(a.name)
# print(A.name)
# a.show()
print(A.var_name)
a.var_name = "Changed name"
# A.var_name = "changed name"

print(A.var_name)