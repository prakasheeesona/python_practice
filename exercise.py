some_list=['a','b','c','b','d','m','n','n','a']
duplicates=[]
# for values in some_list:
#     if some_list.count(values)>1:
#         if values not in duplicates:
#             duplicates.append(values)
# print(duplicates)
#map

duplicates=list(set([x for x in some_list if
                      some_list.count(x)>1]))
print(duplicates)

j=[1,2,3]
def multiply_by_2(item):
    return item*2

print(list(map(multiply_by_2,j)))

#filter
def check_odd(item):
    return item%2!=0

print(list(filter(check_odd,j)))