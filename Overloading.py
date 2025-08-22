# def add(self,a,b):
#     print(a+b)

# def add(self, a,b,c):
#     print(a+b+c)

def add(self, *args):
    a=0
    for i in args:
        a = a + i
    return a;

print(add(2,3,4))