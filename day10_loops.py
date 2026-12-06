# Loops

# Life is full of routines. In programming we also do lots of repetitive tasks. In order to handle repetitive task programming languages use loops. Python programming language also provides the following types of two loops:
# 1.  while loop
# 2.  for loop

# While Loop

# We use the reserved word while to make a while loop. It is used to execute a block of statements repeatedly until a given condition is satisfied. When the condition becomes false, the lines of code after the loop will be continued to be executed.

# count = 0
# while count < 5:
#   count += 1
#   print(count)

# In the above while loop, the condition becomes false when count is 5. That is when the loop stops. If we are interested to run block of code once the condition is no longer true, we can use else.

count_1 = 0
# while count_1 < 5:
#   count_1 += 1
#   print(count_1)
# else:
#   print(count_1)

# The above loop condition will be false when count is 5 and the loop stops, and execution starts the else statement. As a result 5 will be printed.

# Break and continue

# Break is used to when we want to get out of the loop or stop the loop iteration

while count_1 < 5:
  print(count_1)
  count_1 += 1
  if count_1 == 3:
    break

cont = 0

while cont < 5:
  if cont == 3:
    cont += 1
    continue
  print(cont)
  cont +=1 

# For Loop

# A for keyword is used to make a for loop, similar with other programming languages, but with some syntax differences. Loop is used for iterating over a sequence (that is either a list, a tuple, a dictionary, a set, or a string).

list1 = [1,2,3,4,5]

for num in list1:
  print("This is num",num)

# Break 

nums = {1,2,3,4,5}

for i in nums:
  if i == 4:
    break
  print(i)

numbers = (1,2,3,4,5)

for n in numbers:
  if n == 2:
    continue
  print(n)


# Using For loop on string

string = 'Programming'

for s in range(len(string)):
  print(s)

# For loop with dictionary Looping through a dictionary gives you the key of the dictionary.

person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
}

for keys in person:
  print(keys)

for values in person.items():
  print(values)

for values in person.values():
  print(values)

num_set = {1,2,3,4,5}

for set_num in num_set:
  if set_num == 3:
    set_num += 1
    continue

  print(set_num)

  if set_num != 5:
    print('Next number should be : ', set_num + 1)
  else:
    print('Loop ended')


# The Range Function

# The range() function is used to return a list of numbers. The range(start, end, step) takes three parameters: starting, ending and increment. By default it starts from 0 and the increment is 1. The range sequence needs at least 1 argument (end). Creating sequences using range

# st = list(range(11))
# print(st)

my_lst = list(range(11))
print(my_lst)

my_lst = list(range(0,11))  # range with two arguments having starting and ending of a sequence and default as 1.
print(my_lst)

st = list(range(1,11,2)) # Here the range take 2 steps or 2 increments
print(st)

st = list(range(0,11,2))
print(st)

person_1 = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_marred': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}

for keys in person_1:
  if keys == 'skills':
    for skill in person_1['skills']:
      print(skill)

