# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]


# Find the length of the set it_companies 

print(len(it_companies))

# Add 'Twitter' to it_companies  

it_companies.add('Twitter')
print(it_companies)

# Insert multiple IT companies at once to the set it_companies

it_companies.update(['cognizant', 'TaoDigital'])

print(it_companies)

# Remove one of the companies from the set it_companies 

it_companies.remove('TaoDigital')

print(it_companies)

# What is the difference between remove and discard 

print("""remove() will remove one specific item and if the set is empty it returns error , same discard removes but it doesn't shoe error """)

# Level 2 

# Join A and B  

A.update(B)
print(A)

# Find A intersection B  

print(A.intersection(B))

# Is A subset of B  

print(A.issubset(B))

# Join A with B and B with A 

A.update(B)
B.update(A)

print(A, B)


# What is the symmertric difference between A and B  

A.symmetric_difference(B)
print(A.symmetric_difference(B))

# Delete the sets compeltely 

it_companies.clear()
A.clear()
B.clear()

# Level 3 

# Convert the ages to a set and compare the lengths of ages and age and tell which is bigger
ages = set(age)

print(len(ages) and len(age)) # age

# Explain the difference between the follwing date types: string, list, tuple and set

# String are the text written in the quotes 
# List is collection of ordered and changeable data with the duplicates
# Tuples is ordered and unchangeable collection of data 
# Set is the unordered and unindexed collection of data without duplicates items




