k={1,2,3,4}
j={f for f in k if f%2==0}
print(j)
my_list={}
# for char in "hello":
#     my_list.append(char)
# print(my_list)

my_set={char for char in "hello"}
print(my_set)

my_list2= {num**num for num in range(10) if num%2==0} 
print(my_list2)

# my_list3= {f for f in range(122) if f%2==0}
# print(my_list3)

my_dict={key:value**2 for key,value in zip(range(5),range(5))}
print(my_dict)

simple_dict={'a':1,'b':2,'c':3}
my_dict={key:value**2 for key,value in simple_dict.items() if value%2==0}
print(my_dict)

my_dict1={num:num**num for num in [1,2,3]}
print(my_dict1)
