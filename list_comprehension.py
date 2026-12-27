k=[1,2,3,4]
j=[f for f in k if f%2==0]
print(j)
my_list=[]
# for char in "hello":
#     my_list.append(char)
# print(my_list)

my_list=[char for char in "hello"]
print(my_list)

my_list2= [num**num for num in range(10) if num%2==0] 
print(my_list2)

my_list3= [f for f in range(122) if f%2==0]
print(my_list3)

