countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Explain the difference between map, filter, and reduce.

# the map takes two parameters one if function and other is iterable. The returns object and we collect them into a list

# filter takes two para one if function and other is iterable . It returns true and false for each iterable items.

# Reduce function takes two para same like filter and map , but it gives one single output at last not iterables

# explain the difference between higher order function, closure and decorator

# Higher order function is kind of function where we can take a function as a parameter in a function or we can return a function as an output or change the functionality of the function. 

# closure is technique where the nested function can access the varibles or other things of the function their are nested in . 

# Decorators is a technique that changes the functionality of the function without changing its structure. 

# Define a call function before map, filter or reduce, see examples.

nums = [1,2,3,4,5]

def sqaure(x):
  return x**2

result_sq = map(sqaure,nums)
print(list(result_sq))

def odd(x):
  if x % 2 != 0:
    return True
  return False

result_odd = filter(odd,nums)
print(list(result_odd))

from functools import reduce

str_nums = ['1','2','3','4','5']
def total(x,y):
  return int(x) + int(y)

single_result = reduce(total,str_nums)
print(single_result)

# Use for loop to print each country in the countries list.

for country in countries:
  print(country)

# Use for to print each name in the names list.

for name in names:
  print(name)

 # Use for to print each number in the numbers list.

for n in numbers:
  print(n)

# Exercises: Level 2

# Use map to create a new list by changing each country to uppercase in the countries list

def uppercase_country(country):
      return country.upper()

countries_in_uppercase = map(uppercase_country,countries)
print(list(countries_in_uppercase))

# Use map to create a new list by changing each number to its square in the numbers list

def sq(n):
   return n ** 2

squared_n = map(sq,numbers)
print(list(squared_n))

# se map to change each name to uppercase in the names list

def uppercase_name(identity):
   return identity.upper()

id = map(uppercase_name,names)
print (list(id))

# Use filter to filter out countries containing 'land'.

def countries_containing_land(terra):
   if 'land' in terra:
      return True
   return False

country_with_land = filter(countries_containing_land,countries)
print(list(country_with_land))

# Use filter to filter out countries having exactly six characters.

def six_char(six):
   if len(six) > 6 :
      return True
   return False

six_chars = list(filter(six_char,countries))
print(six_chars)

# Use filter to filter out countries containing six letters and more in the country list.

def six_letters(letters):
   if len(letters) >= 6:
      return True
   return False

six_letters_country = list(filter(six_letters,countries))
print(six_letters_country)

# Use filter to filter out countries starting with an 'E'

def countries_with_e(e):
   if 'E' in e[0]:
      return True
   return False

countries_starting_e = list(filter(countries_with_e,countries))
print(countries_starting_e)

# Chain two or more list iterators (eg. arr.map(callback).filter(callback).reduce(callback))

def sq_chain(x):
   return x ** 2

def is_even(y):
   if y % 2 == 0:
      return True
   return False

from functools import reduce
def reduction(x,y):
   return x + y  # You don't need to convert the numbers using int() because map() is already producing integers

result = reduce(reduction, list(filter(is_even, list(map(sq_chain,numbers)))))
print(result)

# Declare a function called get_string_lists which takes a list as a parameter and then returns a list containing only string items.

list_para = [1,2,'3',4,'5']

def get_string_lists(string):
    result = []
    for i in string:
       if type(i) == str:
          result.append(i)
    return result

print(get_string_lists(list_para))

def get_string_lists_with_map(j):
   return type(j) == str

mapped_results = list(filter(get_string_lists_with_map,list_para))
print(mapped_results)

# Use reduce to sum all the numbers in the numbers list.

def sum_of_all(n,m):
   return n + m

reduced_list = reduce(sum_of_all,numbers)
print(reduced_list)

# Use reduce to concatenate all the countries and to produce this sentence: Estonia, Finland, Sweden, Denmark, Norway, and Iceland are north European countries

def concatenate(country1,country2):
   return country1 + ', '+ country2

results = reduce(concatenate,countries)
final_results = results + ', and ' + countries[-1] + 'are north European countries'
print(final_results)
