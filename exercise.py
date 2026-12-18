some_list=['a','b','c','b','d','m','n','n','a']
duplicates=[]
# for values in some_list:
#     if some_list.count(values)>1:
#         if values not in duplicates:
#             duplicates.append(values)
# print(duplicates)


duplicates=list(set([x for x in some_list if
                      some_list.count(x)>1]))
print(duplicates)