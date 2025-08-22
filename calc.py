def calculator (a, b, operation):
    if operation == '+':
        return a + b
    elif operation == '-':
        return a - b
    elif operation == '*':
        return a * b
    elif operation == '/':
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero"
    else:
        return "Error: operation not present in this calculator"
    



print(calculator(10, 5, '+'))

set1 = {1, 2, 3, 4, 5}

for i in set1:
    print(i, end=" ")

even = [x for x in range(10) if (x & 1) == 0]
print("\neven numbers:", even)


ls = [1,[2],[[3]],[[[4]]],[[[[5]]]]];

#output : [1,2,3,4,5]

#using recursion to s_List a nested list without using isinstance
result = []
def s_List(R_list):
    for i in R_list:
        if type(i) == list:
            s_List(i)
        else:
            result.append(i)
    return result

print("s_List list using recursion:", s_List(ls))

#output : [1,2,3,4,5]       

#input : [2,7,11,15], target = 9
#output : [0,1]

def twoSum(nums, target):
    num_map = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_map:
            return [num_map[complement], i]
        num_map[num] = i
    return []

print("twoSum output:", twoSum([11, 11, 11, 15], 22))

def twoSum2(nums, target):
    for i in range(len(nums)):
        num = nums[i]
        for j in range(i + 1, len(nums)):
            if num + nums[j] == target:
                return [i, j]
    return []


print("twoSum2 output:", twoSum2([11, 11, 11, 15], 22))







