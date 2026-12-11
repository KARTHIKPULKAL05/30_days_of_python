# Higher Order Functions

# In Python functions are treated as first class citizens, allowing you to perform the following operations on functions:

# A function can take one or more functions as parameters
# A function can be returned as a result of another function
# A function can be modified
# A function can be assigned to a variable

# In this section, we will cover:

   # 1. Handling functions as parameters
   # 2. Returning functions as return value from another functions
   # 3. Using Python closures and decorators

# Function as a Parameter

def sum_numbers(nums):  # normal function
    return sum(nums)    # a sad function abusing the built-in sum function :<

def higher_order_function(f, lst):  # function as a parameter
    summation = f(lst)
    return summation
result = higher_order_function(sum_numbers, [1, 2, 3, 4, 5])
print(result)       # 15



def sum_num (num):
    return sum(num)

def higher_order_fun(f,lst):
    summation = f(lst)
    return summation
result = higher_order_fun(sum_num,[1,2,3,4,5])
print(result)

# Function as a return value : 

def square(x):
    return x **2 

def cube(x):
    return x**3

def absolulte_value(x):
    if x >= 0:
        return  x 
    else:
        return -(x)

def higher_order_fun_operation(type):
    if type == 'sqaure':
        return square
    elif type == 'cube':
        return cube
    elif type == 'absolute':
        return absolulte_value
    else:
        return 'give real type value'

result_1 = higher_order_fun_operation('sqaure')
print(result_1(10))  

result_1 = higher_order_fun_operation('cube')
print(result_1(3))

result_1 = higher_order_fun_operation('absolute')
print(result_1(-2))
# higher_order_function('square') checks the condition and returns the square function.
# The returned function is assigned to the variable result.
# result(3) calls the square function and passes 3 as the argument x.
# The square function calculates 3 ** 2 and returns 9.
# print() displays the returned value, which is 9.

# Python Closures

# Python allows a nested function to access the outer scope of the enclosing function. This is is known as a Closure. Let us have a look at how closures work in Python. In Python, closure is created by nesting a function inside another encapsulating function and then returning the inner function. See the example below.

def add_ten():
    ten = 10 
    def add(num):
        return num + 10
    return add

result_add = add_ten()
print(result_add(10))

# Python Decorators

# A decorator is a design pattern in Python that allows a user to add new functionality to an existing object without modifying its structure. Decorators are usually called before the definition of a function you want to decorate.

def greeting():
    return 'welcome to the python'
def uppercase_decorator(function):
    def wrapper():
        func = function()
        uppercase = func.upper()
        return uppercase
    return wrapper
g = uppercase_decorator(greeting)
print(g())

# Let us implement the example above with a decorator

'''
This decorator function is a higher order function
that takes a function as a parameter

'''

def uppercase_decorator(function):
    def wrapper():
        func = function()
        uppercase = func.upper()
        return uppercase
    return wrapper
@uppercase_decorator
def greeting():
    return 'python welcomes you'
print(greeting())


def lower_case(function):
    def wrapper():
        func = function()
        lowercase = func.lower()
        return lowercase
    return wrapper
@lower_case
def lower_greeting():
    return 'HELLO'
print(lower_greeting())


# Accepting multiple decorators to a single function : 

def split(split_fun):
    def split_wrapper():
        func = split_fun()
        split_words = func.split()
        return split_words
    return split_wrapper

@split
@uppercase_decorator  # Decorators execute from bottom to top 
# .split() takes a string and seperates them based on the whitespace they have and then returns a list. 
# Here the uppercase_decorator as executed first and returns HELLO MAN and then the split decorator executed and returns a list ['HELLO','MAN']

def greeting_upper_split():
    return 'hello man'
print(greeting_upper_split())

# Decorator with parameters : 

def decorator_with_parameters(function):
    def wrapper_accepting_parameters(para1, para2, para3):
        function(para1, para2, para3)
        print("I live in {}".format(para3))
    return wrapper_accepting_parameters

@decorator_with_parameters
def print_full_name(first_name, last_name, country):
    print("I am {} {}. I love to teach.".format(
        first_name, last_name))

print_full_name("Asabeneh", "Yetayeh",'Finland')


def decorators_with_para(function):
    def wrapper_with_para(para1,para2,para3):
        function(para1,para2,para3)
        print("I live in {}".format(para3))
    return wrapper_with_para

@decorators_with_para
def print_full_name(first_name,last_name,country):
    print('I am {} {}. I love to code'.format(first_name,last_name))
print_full_name('karthik','pulkal','India')

# Creating a decorator to captialize the country name: 

def captilize_country(function):
    def wrapper_country(para1):
        func = function(para1)
        captilize = func.capitalize()
        print('I live in {}'.format(captilize))
    return wrapper_country

@captilize_country
def country_name(country):
    return 'The country name is: ' + country
country_name('india')

# Built-in Higher Order Functions

# Some of the built-in higher order functions that we cover in this part are map(), filter, and reduce. Lambda function can be passed as a parameter and the best use case of lambda functions is in functions like map, filter and reduce.

# Python - Map Function

# The map() function is a built-in function that takes a function and iterable as parameters.

num = [1,2,3,4,5]
def sq(x):
    return x ** 2

sq_result = map(sq,num)
print(list(sq_result))

sq_result = map(lambda x : x ** 2,num)
print(list(sq_result))


def cube(x):
    return x ** 3

cube_result = map(lambda x : x**3 , num)
print(list(cube_result))

full_name = ['karthik','pulkal','aiengineer']

def full_name_(x):
   return x.upper()

result_full_name = map(full_name_,full_name)
print(list(result_full_name))


result_full_name = map(lambda x : x.upper(),full_name)
print(list(result_full_name))


# What actually map does is iterating over a list. For instance, it changes the names to upper case and returns a new list.

# Python - Filter Function

# The filter() function calls the specified function which returns boolean for each item of the specified iterable (list). It filters the items that satisfy the filtering criteria.

numbers = [1,2,3,4,5]

def even_num(num):
    if num % 2 == 0:
        return True
    else:
        return False

even_result = filter(even_num,numbers)
print(list(even_result))

def odd_num(x):
    if x % 2 != 0:
        return True
    return False

odd_result = filter(odd_num,numbers)
print(list(odd_result))

def full_name_filter(name):
    if len(name) > 7:
        return True
    return False

full_name_result = filter(full_name_filter,full_name)
print(list(full_name_result))

# Python - Reduce Function

# The reduce() function is defined in the functools module and we should import it from this module. Like map and filter it takes two parameters, a function and an iterable. However, it does not return another iterable, instead it returns a single val

from functools import reduce
str_num = ['1','2','3','4','5']
def add_num(x,y):
    return int(x) + int(y)

str_result = reduce(add_num,str_num)
print(str_result)


    
    
