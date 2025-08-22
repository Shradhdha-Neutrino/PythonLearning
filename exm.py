names = ["Ram", "sham","kishan","sam","bhisham"]

dictionary = {}
for name in names:
    new_list = []
    if dictionary.get(len(name)) is None:
        new_list.append(name)
        dictionary[len(name)] = new_list
    else : 
       lists = dictionary.get(len(name))
       lists.append(name)
       dictionary[len(name)] = lists


print(dictionary)




