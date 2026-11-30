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
