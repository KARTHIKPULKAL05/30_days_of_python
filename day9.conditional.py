# Conditionals

# By default, statements in Python script are executed sequentially from top to bottom. If the processing logic require so, the sequential flow of execution can be altered in two way:

# Conditional execution: a block of one or more statements will be executed if a certain expression is true
# Repetitive execution: a block of one or more statements will be repetitively executed as long as a certain expression is true. In this section, we will cover if, else, elif statements. The comparison and logical operators we learned in previous sections will be useful here.


# If Condition

# In python and other programming languages the key word if is used to check if a condition is true and to execute the block code. Remember the indentation after the colon.

a = 0

if a > 0:
  print(f"{a} is a greater than 0")
elif a < 0:    # If condition is true the first block will be executed, if not the else condition will run.
  print(f"{a} is less than 0")
elif a == 0:
  print(f"{a} is equals to 0")
else:
  print(f"{a} is not a whole number")

# In our daily life, we make decisions on daily basis. We make decisions not by checking one or two conditions but multiple conditions. As similar to life, programming is also full of conditions. We use elif when we have multiple conditions.

# Nested Conditions

# Conditions can be nested

if a > 0 and a % 2 == 0:
  print(f"{a} is an even number and also a positive number")
elif a > 0 and a % 2 != 0:
  print(f"{a} is a postive number")
else:
  print("Enter a valid number")

# Get user input using input(“Enter your age: ”). If user is 18 or older, give feedback: You are old enough to drive. If below 18 give feedback to wait for the missing amount of years. Output:

age = int(input("Enter your age:"))

if age >= 18:
  print(f"You are {age} so you are eligible")
else:
  print(f"You are {a} so you are not eligible")


# Compare the values of my_age and your_age using if … else. Who is older (me or you)? Use input(“Enter your age: ”) to get the age as input. You can use a nested condition to print 'year' for 1 year difference in age, 'years' for bigger differences, and a custom text if my_age = your_age. Output:

my_age = 25
your_age = int(input("Enter your age"))

if my_age < your_age:
   age_no = my_age - your_age
   if age_no == 1:
     print(f"You are just one year younger than me")
   else:
     print(f"You are {age_no} is younger than me")
elif my_age == your_age:
     print("Hello man you are same age as me")
else:
  diff = my_age - your_age
  if diff == 1:
        print(f"You are just one year older than me")
  else:
        print(f"You are {diff} older than me")

# Get two numbers from the user using input prompt. If a is greater than b return a is greater than b, if a is less b return a is smaller than b, else a is equal to b. Output:

a = int(input("Enter a number: "))
b = int(input("Enter a number: "))

if a > b:
   print(f"{a} is greater then {b}")
elif a == b: 
   print(f"{a} and {b} is equal")
else:
   print(f"{a} is smaller then {b}")


# If a fruit doesn't exist in the list add the fruit to the list and print the modified list. If the fruit exists print('That fruit already exist in the list')


fruits = ['banana', 'orange', 'mango', 'lemon']


fruit = input("Enter a fruit name: ")
if fruit in fruits:
   print("Fruit already exist in the list")
else:
   fruits.append(fruit)
   print(fruits)



