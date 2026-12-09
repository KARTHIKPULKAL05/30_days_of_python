# List Comprehension

# List comprehension in Python is a compact way of creating a list from a sequence. It is a short way to create a new list. List comprehension is considerably faster than processing a list using the for loop.

# Example:1
# For instance if you want to change a string to a list of characters. You can use a couple of methods. Let's see some of them:

language = 'python'
lst = list(language)
print(type(lst))
print(lst)

lst_1 = [i for i in language]
print(lst_1)

# For instance if you want to generate a list of numbers

num = [i for i in range(10)]  # Two generate 1 to 9 numbers
print(num)

square = [i * i for i in range(10)] # two gen
print(square)

list_of_tuples = [(i,i*i) for i in range(10)]
print(list_of_tuples)

from statistics import mean,variance
mean_list = [i for i in range(10)]
print(mean(mean_list))
print(variance(mean_list))


# List comprehension can be combined with if expression

even_numbers = [i for i in range(10) if i % 2 == 0]
print(even_numbers)

odd_numbers = [i for i in range(11) if i % 2 != 0]
print(odd_numbers)

# Filtering out postive numbers
numbers = [-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6]
postive_numbers = [i for i in numbers if i % 2 == 0 and i > 0]
print(postive_numbers)

# Lambda Function

# Lambda function is a small anonymous function without a name. It can take any number of arguments, but can only have one expression. Lambda function is similar to anonymous functions in JavaScript. We need it when we want to write an anonymous function inside another function.

# Creating a Lambda Function

# To create a lambda function we use lambda keyword followed by a parameter(s), followed by an expression. See the syntax and the example below. Lambda function does not use return but it explicitly returns the expression.

# syntax
x = lambda param1, param2, param3: param1 + param2 + param3
# print(x(arg1, arg2, arg3))

def add_num(a,b):
  return a + b
print(add_num(2,3))

# in lambda function

add_num = lambda a,b : a+b
print(add_num(2,3))

# Self invoking lambda function

print((lambda a,b : a + b)(2,3)) 
# 5 - need to encapsulate it in print() to see the result in the console

sqaure_num = lambda x : x ** 2
print(sqaure_num(2))

# Lambda Function Inside Another Function

# Using a lambda function inside another function.

def cubing(x):
  return lambda n : x**n

print(cubing(2)(3))





