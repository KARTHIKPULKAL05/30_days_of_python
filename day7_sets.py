# Sets 

# Set is a collection of items. Let me take you back to your elementary or high school Mathematics lesson. The Mathematics definition of a set can be applied also in Python. Set is a collection of unordered and un-indexed distinct elements. In Python set is used to store unique items, and it is possible to find the union, intersection, difference, symmetric difference, subset, super set and disjoint set among sets.

# Creating a Set

# Creating an empty set  

empty_set = set()

# Creating a set with intial items 
 
st = {'item1','item2','item3','item4','item5'}

# Getting Set's Length 

print(len(st))

# Checking an item

# To check if an item exist in a list we use in membership operator. 

print('item1' in st)

# Adding Items to a Set

fruits = {'apple', 'banana'}

# Add one item using add() 

fruits.add('orange')

# Add multiple items using update() The update() allows to add multiple items to a set. The update() takes a list argument.

fruits.update(['dragonfruit', 'guava'])

print(fruits)

# Remember that the items are getting added to the left side of the set. and the items which are getting added are from the right side of a set or give items

vegetables = {'tomato', 'potato'}

fruits.update(vegetables) # potato , tomato , orange , dragonfruit , guava , apple , banana

print(fruits)

# Removing Items from a Set

# We can remove an item from a set using remove() method. If the item is not found remove() method will raise errors, so it is good to check if the item exist in the given set. However, discard() method doesn't raise any errors.

st1 = {1,2,3,4,5}

st1.remove(1)
print(st1)

# The pop() methods remove a random item from a list and it returns the removed item.

popped = st1.pop()
popedd = st1.pop()
print(popped, popedd)

# Clearing Items in a Set

# If we want to clear or empty the set we use clear method. 

st.clear()

print(st)

# Deleting a Set  

del st1

# print(st1) # Gives Error if executed

# Coverting List to Set 

lt = [1,2,3,4,5]

st_lt = set(lt)
print(st_lt)

# Joining Sets 

# we can join two sets using update() and union()

# Union() returns a new set  

st11 = {1,2,3,4,5}
st12 = {6,7,8,9,10}
st13 = st11.union(st12)
print(st13)

fruits = {'apple', 'banana'}
veggies = {'aalu', 'tamate'}

salad = fruits.union(veggies) 

print(salad)


# Update This method inserts a set into a given set

fruits.update(veggies)
print(fruits)

# Finding Intersection Items 

# Intersection returns a set of items which are in both the sets or using & symbol. See the example 

whole_no = {0,1,2,3,4,5,6}
even_no = {2,4,6}
print(whole_no.intersection(even_no))

# Checking Subset and Super Set 
# A set can be a subset or super set of other sets:  

# Subset: issubset() 
# Super set: issuperset 

print(whole_no.issubset(even_no))

print(whole_no.issuperset(even_no))

print(even_no.issubset(whole_no))
print(even_no.issuperset(whole_no))


# Checking the Difference Between Two Sets
# It returns the difference between two sets or using - symbol .

print(whole_no.difference(even_no))
print(even_no.difference(whole_no))

# Finding Symmetric Difference Between Two Sets

# It returns the symmetric difference between two sets. It means that it returns a set that contains all items from both sets, except items that are present in both sets, mathematically: (A\B) ∪ (B\A)

items1 = {1,2,3,4,5,6,7,8,9,10}
items2 = {1,2,3,4,5}
print(items1.symmetric_difference(items2))

# Joining Sets 

# If two sets do not have a common item or items we call them disjoint sets. We can check if two sets are joint or disjoint using isdisjoint() method.

items11 = {'item1', 'item2'}
items12 = {'item3', 'item4'}
print(items11.isdisjoint(items12))