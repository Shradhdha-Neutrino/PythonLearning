from flask import Flask

print("Hello coders \n"+
"Welcome to the world of Python!")

x = 5
x = 'Hello'
print(x)

is_adult = True;
print(is_adult)

first_name = "Tony "
last_name = "Stark"
age = 15
is_genious = True;

name = first_name + last_name

print(first_name,last_name,"is",age,"year old")

# one = int(input("enter number: "))
# two = int(input("enter number: "))
# sum = one + two
# print("ans : "+ str(sum))
# print("ans :",sum)

# print(first_name.lower())
# print(name)

# print(name.find('s'))
# print(first_name.replace('T','S'))

# print('S' in last_name)

# print(5/2)
# print(5//2)
# print(5%2)
# print(5**2)  # 5 to the power 2

# print(2+3*4)  # *>+/

# if age >= 18:
#     print("tony is adult")
#     print("can vote")
# elif age<18:
#     print("you are teen or child")

# numbers = range(5)

# print(numbers)

for i in range(10):
    print(i, end = " ")

print()

i = 1
while i<10:
    
    print(i, end = ",")
    i+=1;

marks = [20,30,40,50,60,70,80,90]
print(marks)

print(len(marks))

for score in marks:
    print(score, end = " ")

marks.insert(0,10)
marks.append(100)
print(marks)

lists = [1,'e',3,'b']
print(lists[1])
