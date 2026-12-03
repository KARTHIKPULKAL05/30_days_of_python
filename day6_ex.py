# Create an empty tuple

tpl_empty = tuple()

# Create a tuple containing names of your sisters and your brothers (imaginary siblings are fine)

bros = ('arru', 'chatak')
sissy = ('sumi', 'laddu')

# Join brothers and sisters tuples and assign it to siblings

siblings = bros + sissy
print(siblings)

# How many siblings do you have?

print(len(siblings)) #4

# Modify the siblings tuple and add the name of your father and mother and assign it to family_members

parents = ('mama', 'papa')

siblings += parents
family_members = siblings
print(family_members)

# Unpack siblings and parents from family_members

bro1 , bro2, sis1 , sis2 , mom ,dad = family_members

print(bro1, bro2, sis1, sis2, mom , dad)


# Create fruits, vegetables and animal products tuples. Join the three tuples and assign it to a variable called food_stuff_tp.


fruits = ('apple', 'banana')
vegetables = ('tomato', 'potato')
animal_product = ('milk', 'meat')

food_stuff_tp = fruits + vegetables + animal_product

print(food_stuff_tp)

# Change the about food_stuff_tp tuple to a food_stuff_lt list

food_stuff_lt = list(food_stuff_tp)
print(food_stuff_lt)

# Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list.

middle_items = food_stuff_lt[2:4]
print(middle_items)

# Slice out the first three items and the last three items from food_stuff_lt list

first_three = food_stuff_lt[0:3]
last_three = food_stuff_lt[3:]
print(first_three, last_three)

# Delete the food_stuff_tp tuple completely

del food_stuff_tp
# print(food_stuff_tp)

# Check if an item exists in tuple:

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')

# Check if 'Estonia' is a nordic country
print('Estonia' in nordic_countries)
# Check if 'Iceland' is a nordic country
print('Iceland' in nordic_countries)