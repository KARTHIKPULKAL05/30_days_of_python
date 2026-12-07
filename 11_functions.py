# Functions

# So far we have seen many built-in Python functions. In this section, we will focus on custom functions. What is a function? Before we start making functions, let us learn what a function is and why we need them?

# Defining a Function

# Function is a reusable block code that performs certain task . It can be executed only if it is invoked or called . To make a function we use 'def' keyword prvoided by python. The function can take parameters. Parameters are thing but list , string , int, boolean , float etc. These parameters are passed in the function. Then these parameters help do certain task . 

def function_name(): # parameters are given in the () circle brackets
  # block_of_code
  print("Hello")
# Function calling or invoking
function_name()

# Function without Parameters

# Function can be declared without parameters. As shown in the above example:

def ex_fun_without_parameters():
  first_name = 'Karthik'
  space = ' '
  last_name = 'Pulkal'
  full_name = first_name + space + last_name
  print(full_name)

ex_fun_without_parameters()

def ex_2_fun_without_para():
  num1 = 2
  num2 = 3
  addition = num1 + num2
  print(addition)

ex_2_fun_without_para()

# Function Returning a Value - Part 1

# Functions return values using the return statement. If a function has no return statement, it returns None. Let us rewrite the above functions using return. From now on, we get a value from a function when we call the function and print it.



def ex_fun_without_para():
  first_name = 'Karthik'
  space = ' '
  last_name = 'Pulkal'
  full_name = first_name + space + last_name
  return full_name

print(ex_fun_without_para())

# Function with Parameters

# In a function we can pass different data types(number, string, boolean, list, tuple, dictionary or set) as parameters.

# Single Parameter: If our function takes a parameter we should call our function with an argument

def single_para(first_name):
  return first_name
print(single_para('karthik'))

def single_para_ex(first_name):
  space = ' '
  last_name = 'Pulkal'
  full_name = first_name + space + last_name
  return full_name

print(single_para_ex('karthik'))


def sum_of_all(num):
  total = 0
  for i in range(num+1):
    total += i
  return total

print(sum_of_all(10))


def sum_of_numbers(n):
    total = 0
    for i in range(n+1):
        total+=i
    return total
print(sum_of_numbers(100))


# Double parameters:

# Two Parameter: A function may or may not have a parameter or parameters. A function may also have two or more parameters. If our function takes parameters we should call it with arguments. Let us check a function with two parameters:

def double_para(first_name,last_name):
  space = ' '
  full_name = first_name + space + last_name
  return full_name

print(double_para('karthik','pulkal'))

def weight_of_object(mass,gravity):
  weight = str(mass * gravity) + ' N'
  return weight

print('The weight of an object :', weight_of_object(22,12))


def predict_age(current_year, birth_year):
  age = current_year - birth_year
  return age
print("Age: ", predict_age(2026,2006))

# Passing Arguments with Key and Value

# If we pass the arguments with key and value, the order of the arguments does not matter.

def passing_arguments(first_name,last_name):
  full_name = first_name + ' ' + last_name
  return full_name

print(passing_arguments(first_name='Karthik',last_name='pulkal'))

# Function Returning a Value - Part 2

# If we do not return a value with a function, then our function is returning None by default. To return a value with a function we use the keyword return followed by the variable we are returning. We can return any kind of data types from a function.

# Returning a boolean

def true_false(n):
  if n % 2 == 0:
    return True
  return False
print(true_false(4))

# List

def even_numbers_buckting(n):
  even_num = []
  for even in range(n+1):
    if even % 2 == 0:
      even_num.append(even)
  return even_num

print(even_numbers_buckting(10))

# Tuples 

def odd_number_bucketing_using_tuples(t):
  odd_num = ()
  for odd in range(t+1):
    if odd % 2 != 0:
      odd_num = odd_num + (odd,)  # (odd,) creates a nameless tuple . if there is no comma then it is a int.
  return odd_num

print(odd_number_bucketing_using_tuples(10))

def sets_used_in_returning(s):
    prime_numbers = set()

    for prime in range(2, s+1):
        is_prime = True

        for i in range(2, prime):
            if prime % i == 0:
                is_prime = False
                break

        if is_prime:
            prime_numbers.add(prime)

    return prime_numbers


print(sets_used_in_returning(9))
        
# Function with Default Parameters
# Sometimes we pass default values to parameters, when we invoke the function. If we do not pass arguments when calling the function, their default values will be used.

def default_para(last_name, first_name = 'Karthik'):
   full_name = first_name + ' ' + last_name
   return full_name

print(default_para('pulkal'))
   

def cal_age(current_year = 2026, birth_year = 2006):
   age = current_year - birth_year
   return age
print(cal_age())

# Arbitrary Number of Arguments
# If we do not know the number of arguments we pass to our function, we can create a function which can take arbitrary number of arguments by adding * before the parameter name.

def sum_of_all(*n):
   total = 0
   for i in n:
      total += i
   return total
print(sum_of_all(2,3,5))

def sum_of_no(n):
   total = 0
   for i in range(n+1):
      total += i
   return total
print(sum_of_no(100))


# Dictionary Unpacking
# You can call a function which has named arguments using a dictionary with matching key names. You do so using **.


# Define a function that takes two arguments: 'name' and 'location'
def greeting(name,location):
   # Print a greeting message using the provided arguments
   print('Hi',name,'Im here in',location)

# Call the function using keyword arguments
greeting('karthik','hyderabad')
# Output: Hi karthik Im here in hyderbad

# Create a dictionary with keys matching the function's parameter names
dict = {'name' : 'karthik', 'location': 'pulkal'}

# Call the function using dictionary unpacking
# The ** operator unpacks the dictionary, passing its key-value pairs 
# as keyword arguments to the function.
# Output: Hi karthik Im here in pulkal
greeting(**dict)

