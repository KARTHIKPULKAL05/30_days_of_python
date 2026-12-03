# Create an empty dictionary called dog

dog = {}

# Add name, color, breed, legs, age to the dog dictionary

dog['name', 'color', 'breed', 'legs', 'age'] = 'shamsunder', 'white', 'shameless', 'paralized', 'closetoD-day'

print(dog)

# Create a student dictionary and add first_name, last_name, gender, age, marital status, skills, country, city and address as keys for the dictionary

student = {
  'firstname' : 'ranveer',
  'lastname' : 'singh',
  'gender' : 'male', 
  'age' : 45,
  'martial_status' : 'marriedwithchildren',
  'skills' : ['actor', 'businessman', 'investor'],
  'country' : 'india',
  'city' : 'bombay',
  'address' : 'bandra'
}

# Get the length of the student dictionary

print(len(student))

# Get the value of skills and check the data type, it should be a list

print(type(student['skills']))

# Modify the skills values by adding one or two skills

student['skills'].append('father')
print(student['skills'])

# Get the dictionary keys as a list

print(list(student.keys()))

# Get the dictionary values as a list

print(list(student.values()))

# Change the dictionary to a list of tuples using items() method

print(student.items())

# Delete one of the items in the dictionary

student.pop('skills')
print(student)

# Delete one of the dictionaries

del student



