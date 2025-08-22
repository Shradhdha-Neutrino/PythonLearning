
# add = lambda x,y : x+y
# square = lambda x : x **2


# print(square(3))

# lists = [1,2,3,4,5]
# squares = list(map(lambda x : x **2,lists))
# print(squares)
# even = list(filter(lambda x : x%2==0, lists))
# print(even)


# squares_from_1to10 = [x**2 for x in range(10)]
# print(squares_from_1to10)

even_from_1to10 = [x for x in range(10) if x%2==0 ]
print(even_from_1to10)

# [1,2,3][1,5,6]

pairs = [(x,y) for x in [1,2,3] for y in [1,5,6] if x!=y ] 

print(pairs)

result = [x+y if(x+y)%2==0 else 0 for x in [1,2,3] for y in [1,5,6] ]
print(result)