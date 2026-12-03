# Tuples 
# A tuple is a collection of different data types which is ordered and unchangeable (immutable). Tuples are written with round brackets, (). Once a tuple is created, we cannot change its values. We cannot use add, insert, remove methods in a tuple because it is not modifiable (mutable). Unlike list, tuple has few methods. Methods related to tuples:
# tuple(): to create an empty tuple
# count(): to count the number of a specified item in a tuple
# index(): to find the index of a specified item in a tuple
# + operator: to join two or more tuples and to create a new tuple


# Creating a Tuple

empty_tuple = ()
empty_tuple = tuple()

fruits = ('apple', 'banana','mango','orange')

# Length 

print(len(fruits))

# Accessing Tuple Items

# Positive Indexing Similar to the list data type we use positive or negative indexing to access tuple items. 

fruit1 = fruits[0]
fruit2 = fruits[1]
print(fruit1,fruit2)

# Negative Indexing 

fruit3 = fruits[-1]
fruit4 = fruits[-2]
print(fruit3,fruit4)

# Slicing tuples

# We can slice out a sub-tuple by specifying a range of indexes where to start and where to end in the tuple, the return value will be a new tuple with the specified items.

tpl = (1,2,3,4,5,6,7,8,9,10)
sliced_tpl1 = tpl[1:3]
print(sliced_tpl1)

# Positive Indexing 

positive_slicing = tpl[3:5:1]
print(positive_slicing)

tpl_one = (11,22,33,44,55)
tpl_1 = tpl_one[0:4]
print(tpl_1)

tpl_11 = tpl_one[0:]
print(tpl_11)

# Negative Indexing 

tpl_two = (11,12,13,14,15)
tpl_2 = tpl_two[-5:]
print(tpl_2)

tpl_22 = tpl_two[:-1]
middle_tpl = tpl_two[2:3:1]
print(middle_tpl)

# Converting the tuples into the list : 

tpl_list = (21,22,23,24,25)

listed_tpl = list(tpl_list)
print(listed_tpl)

listed_tpl[0] = 20

print(listed_tpl)

# Checking item in tuple 

check_item = ('iron','man','captain','america','spider','man')

print('iron' in check_item)

# Joining tuples : 

check_item_1 = ('thor','loki','moon','light')

avengers = check_item + check_item_1

print(avengers)

# Deleting Tuples

# It is not possible to remove a single item in a tuple but it is possible to delete the tuple itself using del.

tpl_movies = ('gotha','ironheart','captainmarvel','missmarvel')

del tpl_movies

# print(tpl_movies)