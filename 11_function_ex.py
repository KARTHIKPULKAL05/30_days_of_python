import statistics
import math



# # Declare a function add_two_numbers. It takes two parameters and it returns a sum

def add_two_numbers(n1,n2):
  sum = n1 + n2
  return sum
print(add_two_numbers(2,1))

# # Area of a circle is calculated as follows: area = π x r x r. Write a function that calculates area_of_circle.

def area_of_circle(r, pi = 3.14):
  area_circle = pi * r**2
  return area_circle

print(area_of_circle(2))

# # Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments. Check if all the list items are number types. If not do give a reasonable feedback.

def add_all_num(*arg):
  total = 0
  for i in arg:
    total += i
  return total
print(add_all_num(2,1,1,1))

# # Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. Write a function which converts °C to °F, convert_celsius_to-fahrenheit.

temp = str(input("Enter your temp: "))
def convert_celsius_to_fahrenheit(C,F):
    # temp = str(input("Enter your temp: "))
    if temp == 'C':
     F = (C * 9/5) + 32
     return F
    elif temp == 'F':
      C = 5/7(F-32)
    
print(convert_celsius_to_fahrenheit(2,5))

def temp_check():
  temp = str(input('Enter you Temp: '))
  if temp == 'C':
    def convert_C_to_F(C = int(input("Enter Celcius degree: "))):
      F = (C * 9/5) + 32
      return F
    print(convert_C_to_F())
  elif temp == 'F':
    def convert_F_to_C(F = int(input('Enter Fahrenheit degree:'))):
      C = 5/9*(F - 32)
      return C
    print(convert_F_to_C())
  else:
    print("Enter a valid temp")

temp_check()

# # Write a function called check-season, it takes a month parameter and returns the season: Autumn, Winter, Spring or Summer.

def check_season():
  month = str(input("Enter a month: ")).lower()
  if month in ('march','april','may'):
    return 'Spring'
  elif month in ('june','july','auguest'):
    return 'Summer'
  elif month in ('september','october','november'):
    return 'Autuam'
  elif month in ('decemeber','january','febuary'):
    return 'Winter'
  else:
    print("Enter a valid name of a month")

print(check_season())

# Write a function called calculate_slope which return the slope of a linear equation

def calculate_slope():
  slope_values = list(map(int,input("Enter you x and y co-ordinates: ").split(',')))[:4]
  x1,x2,y1,y2 = slope_values
  y_cordinates = y2-y1
  x_cordinates = x2-x1
  slope = y_cordinates/x_cordinates
  return slope
print(calculate_slope())

def calculate_slope():
    slope_values = list(map(int, input("Enter x1,y1,x2,y2: ").split(',')))[:4]

    x1, y1, x2, y2 = slope_values

    y_coordinates = y2 - y1   # gpt solution 
    x_coordinates = x2 - x1

    slope = y_coordinates / x_coordinates

    return slope

print(calculate_slope())


def cal_equation(a,b,c):
  discriminant = b**2 - 4*a*c

  if discriminant > 0:
    x1 = -b + math.sqrt(discriminant)
    x2 = -b - math.sqrt(discriminant)
    return x1,x2
  elif discriminant == 0:
    x = -b / (2*a)
    return (x,x)
  else:
    real = -b/(2*a)
    imaginary = math.sqrt(-discriminant) / (2*a)
    return (complex(real, imaginary), complex(real, -imaginary))

print(cal_equation(1,-5,6))

# 1. Imports Python's math module to access mathematical functions.
# 2. Defines a function named solve_quadratic_eqn that accepts three coefficients.
# 3. Calculates the discriminant and stores its value in a variable.
# 4. Checks whether the discriminant is positive, zero, or negative.
# 5. Uses math.sqrt() to calculate square roots where applicable.
# 6. Stores the calculated roots in separate variables.
# 7. Returns both distinct roots as a tuple when applicable.
# 8. Returns the same root twice when both roots are equal.
# 9. Handles negative discriminants by returning two complex roots.
# 10. Calls the function with sample coefficients and prints the returned result.


# Declare a function named print_list. It takes a list as a parameter and it prints out each element of the list.

def print_list():
  list_1 = list(map(int,input('Enter elements into the list: ').split(',')))

  for items in list_1:
    print(items)

print_list()
  


# Declare a function named reverse_list. It takes an array as a parameter and it returns the reverse of the array (use loops).

def reverse_list():
  list_1 = list(map(int,input('Enter elements into the list').split(',')))

  for items in reversed(list_1):
    print(items)

print(reverse_list())

# Declare a function named capitalize_list_items. It takes a list as a parameter and it returns a capitalized list of items

def capitalize_list_items():
  letters = list(input('Enter letters or words into the list: ').split(','))

  for items in letters:
    print(items.capitalize())

capitalize_list_items()


# # Declare a function named add_item. It takes a list and an item parameters. It returns a list with the item added at the end.

def add_item(fruits,fruit):
  fruits.append(fruit)
  return fruits

food_stuff = ['apple','banana']
print(add_item(food_stuff,'orange'))

# # Declare a function named remove_item. It takes a list and an item parameters. It returns a list with the item removed from it.

def remove_item(fruits,fruit):
  fruits.remove(fruit)
  return fruits
food_stuff = ['avacado','apple','orange','banana']

print(remove_item(food_stuff,'apple'))


# # Declare a function named sum_of_numbers. It takes a number parameter and it adds all the numbers in that range.

def sum_of_numbers(n):
  sum = 0
  for number in range(n+1):
    sum += number
  return sum
print(sum_of_numbers(10))


# # Declare a function named sum_of_odds. It takes a number parameter and it adds all the odd numbers in that range.

def sum_of_odds(odd):
  odd_num = 0
  for odd_number in range(odd+1):
    if odd_number % 2 != 0:
      odd_num+= odd_number
  return odd_num
print(sum_of_odds(10))

# # Declare a function named sum_of_even. It takes a number parameter and it adds all the even numbers in that - range.

def sum_of_even(even):
  even_num = 0
  for even_number in range(even+1):
    if even_number % 2 == 0:
      even_num += even_number
  return even_num
print(sum_of_even(10))


# # Exercise level 2  : 

# # Declare a function named evens_and_odds . It takes a positive integer as parameter and it counts number of evens and odds in the number.

def evens_and_odd():
  eno = int(input('Enter number for the range: '))
  even_count = 0
  odd_count = 0
  for i in range(0,eno+1):
    if i % 2 == 0:
      even_count+= 1
    else:
      odd_count += 1 # Here we are told tell the number of times an even number appeared or odd number appeared
  return f"{even_count} and {odd_count}"
print(evens_and_odd())
    

# # Declare a function named evens_and_odd.
# # It takes a positive integer as a parameter
# # and counts the number of even and odd numbers.

def evens_and_odd(eno):
    

    even_count = 0
    odd_count = 0

    for i in range(0, eno + 1):

        if i % 2 == 0:
            even_count += 1

        else:
            odd_count += 1

    return f"total number of even number {even_count} and odd number {odd_count}"
   


print(evens_and_odd(100))


# # Call your function factorial, it takes a whole number as a parameter and it return a factorial of the number

def factorial(fact_no):
   factorial_num = 1 # Never keep 0 or negative number because factorial of zero is zero and factorial of negative number is hard to get.
  #  fact_total = 0
   if fact_no > 0:
      for i in range(1,fact_no+1):
          
          factorial_num *= i
   return factorial_num
print(factorial(4))

# # Call your function is_empty, it takes a parameter and it checks if it is empty or not

def is_empty(value):
   if len(value) == 0:
      return True
   else:
      return False

print(is_empty([]))
print(is_empty((1,2,3,4,5)))

# # Write different functions which take lists. They should calculate_mean, calculate_median, calculate_mode, calculate_range, calculate_variance, calculate_std (standard deviation).


variance_nums = statistics.variance([1,2,3,4])
print(variance_nums)

def functions_mean():
   num_list = list(map(int,input('Enter the mean numbers in the list:  ').split(',')))

   length = len(num_list)
   total = 0
   for num in sorted(num_list):
      # statistics.mode(num)
      # print(sorted_num)
      total += num
  
   mean = total / length
   return mean

   
print(functions_mean())

def function_mode():
  mode_num = list(map(int,input('Enter the mode list of numbers : ').split(',')))

  mode = statistics.mode(mode_num)
  return mode
print(function_mode())

def functino_median():
   median_num = list(map(int,input('Enter the median number of list : ').split(',')))

   median = statistics.median(median_num)
   return median
print(functino_median())

def function_range():
   range_num = list(map(int,input('Enter the range list of number: ').split(',')))

   max_num = max(range_num)
   min_num = min(range_num)
   range = max_num - min_num
   return range
print(function_range())

def function_variance():
   variance_num = list(map(int,input('Enter the numbers for variance: ').split(',')))

   variance_final = statistics.variance(variance_num)
   return variance_final

print(function_variance())


def function_SD():
   sd_num = list(map(int,input('Enter the numbers for SD: ').split(',')))

   sd_final = statistics.stdev(sd_num)
   return sd_final

print(function_SD())



# Write a function called greet which takes a default argument, name. If no argument is supplied it should print "Hello, Guest!", otherwise it should greet the person by name.


def greet (name = 'Guest'):
   print(f'Hello {name}!')

greet()
greet('karthik')

# Level 3 

# Write a function called is_prime, which checks if a number is prime.

def is_prime_number(n):
   total = list()
   for prime in range(2,n+1):
    is_prime = True
  
    
    for i in range(2, prime):
          if prime % i == 0:
             is_prime = False
    if is_prime:
       total.append(prime)

   return total 
print(is_prime_number(10))


# Write a functions which checks if all items are unique in the list.

def unique(items):
   unique_item = ['apple','banana']

  
   if items in unique_item:
     print(True)
   else: 
    unique_item.append(items)
    print(False,unique_item)
print(unique('orange'))


# Write a function which checks if all the items of the list are of the same data type.

def same_type():
   item_type = [1,2,3,4,5]
   for i in item_type:
      if type(i) != type(item_type[0]):
         return False
      else:
         return True
print(same_type())
   
