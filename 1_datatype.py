# a = 5;
# b=2;
# print(type(a));
# print(~6);
# print(a|b);
# print(a&b);
# print(a^b);

# age = int(input("Enter your age: "))
# if age>18:
#     print("Adult")
# else:
#     print("Minor")

# alpha = 'a';
# if alpha in 'aioue':
#     print("It is an vowel");
# else:
#     print("It is not an vowel");

# name = "nikhil";

# for i in name:
#     print(i ,end = " ");

# for  i in range(len(name)):
#     print(name[i], end = " ");

# for i in range(1, true, 2):
#     print(i, end = " ");

# #infinite loop

# # 6 aug

# name = "nikhil";
# for i,j in enumerate(name):
#     print(i, j, end = " ");


# input_list = [];
# for i in range(3):
#     input_list.append((input("Enter a name: ")));
# print(input_list);

#find the prime number between 1 to 10

password = "neutrino"
attempts = 3;

while attempts>0:
    user_input = input("Enter the password: ")
    if user_input == password:
        print("Access")
        break
    else:
        attempts = attempts- 1
        print("Incorrect password" , attempts, "attempts left")
        if attempts == 0:
            print("Access denied")
        
        


def add(a,b):
    return a + b

print(add(3,4))
