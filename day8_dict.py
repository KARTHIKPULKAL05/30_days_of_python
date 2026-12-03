# Dictionaries

# A dictionary is a collection of unordered, modifiable(mutable) paired (key: value) data type.

# To create a dictionary we use curly brackets, {} or the dict() built-in function.

empty_dict = dict()

# Dict with Intial value 

dct = {'key1': '1', 'key2' : '2'}

# The dictionary above shows that a value could be any data types:string, boolean, list, tuple, set or a dictionary.

# Dictionary Length

# It checks the number of 'key: value' pairs in the dictionary.

print(len(dct))

# Accessing Dictionary Items

# We can access Dictionary items by referring to its key name.

print(dct['key1'])
print(dct['key2'])

# Accessing an item by key name raises an error if the key does not exist. To avoid this error first we have to check if a key exist or we can use the get method. The get method returns None, which is a NoneType object data type, if the key does not exist.

print(dct.get('key1'))
print(dct.get('key2'))

# Adding Items to a Dictionary

dct['key3'] = '3'

print(dct)

person = {
  'firstname' : 'tom',
  'surname' : 'cursie',
  'country' : 'USA',
  'skills' : ['actor', 'stuntman', 'businessman'],
  'money' : 'billions'
  }

person['married?'] = 'Divorced'
person['skills'].append('htmls')

print(person)

# Modifying Items in a Dictionary

# We can modify items in a dictionary

person['married?'] = 'Has_girlfriends'

print(person)

# Checking Keys in a Dictionary

# We use the in operator to check if a key exist in a dictionary 

print('skills' in person)

# Removing Key and Value Pairs from a Dictionary

# pop(key): removes the item with the specified key name:
# popitem(): removes the last item
# del: removes an item with specified key name

person.pop('married?')
person.popitem()
del person['surname']

print(person)

# Changing Dictionary to a List of Items

# The items() method changes dictionary to a list of tuples.

dict = {'one' : 1, 'two': 2, 'three': 3, 'four': 4}

print(dict.items())

# Clearing a Dictionary

dict.clear()

# Deleting a Dictionary

# If we do not use the dictionary we can delete it completely

del dct

# Copy a Dictionary 
# We can copy a dictionary using a copy() method. Using copy we can avoid mutation of the original dictionary.

person_copy = person.copy()
print(person_copy)

person_copy['surname'] = 'cruise' # Doesn't affect the main orginal one
print(person_copy)
print(person)  

# Getting Dictionary Keys as a List 

# The keys() method gives us all the keys of a a dictionary as a list.

print(person.keys())

# Getting Dictionary Values as a List

# The values method gives us all the values of a a dictionary as a list.

print(person_copy.values())



