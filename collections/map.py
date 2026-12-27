from functools import reduce
my_list=[1,2,3]
my_list1=['a','b','c']
a={}
for i,z in zip(my_list,my_list1):
    a[z]=i

print(a)

def accumulator(acc,item):
    print(acc,item)
    return acc+item



print(reduce(accumulator,my_list,10))
def capital1(str):
    return str.capitalize()

my_pets = ['sisi', 'bibi', 'titi', 'carla']
cap=list(map(str.capitalize,my_pets))
print(cap)

my_strings = ['a', 'b', 'c', 'd', 'e']

my_numbers=[1,2,3,4,5]

results=zip(my_strings,my_numbers)
for i in results:
    print(i)

scores = [73, 20, 65, 19, 76, 100, 88]
def filter1(score):
    return score>80
i1=filter(filter1,scores)
for i in i1:
    print(i)

i2=filter(lambda x:x>80,scores)
print(list(i2))

my_numbers = [5,4,3,2,1]
scores = [73, 20, 65, 19, 76, 100, 88]
(scores.extend(my_numbers))

def total1(acc,item):
    return acc+item

d1=reduce(total1,scores,0)
print(d1)

print(list(map(lambda x:x**2,my_list)))
my_tuple=[(10,1),(1,-1),(5,-2)]
my_tuple.sort(key=lambda x:x[1])
print(my_tuple)