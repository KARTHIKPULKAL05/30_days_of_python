# List is a mutable and ordered collection of data. Where it allows duplicate members also. It can be modified. 
# It uses square brackets to hold and store data.

fruits = ['mango', 'banana', 'apple', 'pineapple']

# Accesing using index numbers

print(fruits[0])
print(fruits[1])
print(fruits[2])
print(fruits[3])

# Accesing fruit items using negative indexing 

print(fruits[-1])
print(fruits[-2])
print(fruits[-3])
print(fruits[-4])

# unpacking items from the list . 

fruit1 , fruit2, fruit3 , fruit4 = fruits
print(fruit1)
print(fruit2)
print(fruit3)
print(fruit4)

countries = ['India', 'England', 'America', 'Norway', 'Iceland', 'Finland', 'Estonia']
In, en, usa, *scandivinian , es = countries
print(In)
print(en)
print(usa)
print(scandivinian)
print(es)

# Slicing in list 

print(fruits[0:3]) # positive indexing 
print(fruits[-1:]) # negativ indexing
print(fruits[::-1])

# Checking items in the list 

print("mango" in fruits)

# Adding an item in the list using append

# To add item to the end of an existing list we use the method append().

fruits.append('sugarcane')
print(fruits)

# Inserting item into the list 

# We can use insert() method to insert a single item at a specified index in a list. Note that other items are shifted to the right. The insert() methods takes two arguments:index and an item to insert.

fruits.insert(3,'jackfruit')
print(fruits)


# Removing an item from the list 

#The remove method removes a specified item from a list

fruits.remove('jackfruit')
print(fruits)

# Removing item using specified index in the list
# The pop() method removes the specified index, (or the last item if index is not specified):

fruits.pop(2)
print(fruits)

# Even when we don't give index number , it will remove the last item from the list

fruits.pop()
print(fruits)

# Removing Items Using Del

# The del keyword removes the specified index and it can also be used to delete items within index range. It can also delete the list completely

veggies = ["tomato", "potato", "cabbage", "beans", "avacado"]
print(veggies)
del veggies[4]
print(veggies)

# Deleting using index for deleting in a index range . 

del veggies[1:3]
print(veggies)

# del veggies
# print(veggies)  # This shoes NameError


# Clearing List Items
# The clear() method empties the list:

veggies.clear()

print(veggies) # [empty list]

# Copying a List
# It is possible to copy a list by reassigning it to a new variable in the following way: list2 = list1. Now, list2 is a reference of list1, any changes we make in list2 will also modify the original, list1. But there are lots of case in which we do not like to modify the original instead we like to have a different copy. One of way of avoiding the problem above is using copy().

list1 = ["lst1", "lst2"]
list2 = list1
list2.append("lst3")
print(list2)
print(list1) # When we do changes in list2 it appears in list1 also . To avoid it we use copy() method. 

list3 = list2.copy()
print(list3)
list3.insert(2,"lst3copy")
print(list3)  

# Joining Lists

# There are several ways to join, or concatenate, two or more lists in Python.
# Plus Operator (+)

lst1 = [1,2,3,4,5]
lst2 = [6,7,8,9,10]
lst_total = lst1 + lst2
print(lst_total)

# Joining using extend() method The extend() method allows to append list in a list. See the example below. It add the list on the right side of the current list which we are tring to concatenate. 

lst3 = [22,33,44,55]
lst4 = [11,12,14,15]
print(lst3,lst4)

lst3.extend(lst4)
print(lst3)

# Counting Items in a List
# The count() method returns the number of times an item appears in a list:

items = ["pasta", "macorni", "carrot", "carrot", "capsicum"]

print(items.count("carrot"))

# Finding Index of an Item
# The index() method returns the index of an item in the list:

lst = ['item1', 'item2']

print(lst.index('item1'))

# Reversing a List
# The reverse() method reverses the order of a list.

lst.reverse()
print(lst)

# Sorting List Items
# To sort lists we can use sort() method or sorted() built-in functions. The sort() method reorders the list items in ascending order and modifies the original list. If an argument of sort() method reverse is equal to true, it will arrange the list in descending order.

lst_sorting = [5,3,2,4,1]
lst_sorting.sort()
print(lst_sorting)

# Using sorted() method

lst_sorted = [22,55,44,11,10]
print(sorted(lst_sorted))


# Reversing the list in sort and sorted method. 

lst_sorting.sort(reverse= True)
print(lst_sorting)

print(sorted(lst_sorted, reverse= True))









