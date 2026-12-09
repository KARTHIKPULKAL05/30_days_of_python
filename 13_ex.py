# Filter only negative and zero in the list using list comprehension

numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
negative_numbers = [i for i in numbers if i <= 0]
print(negative_numbers)

# Flatten the following list of lists of lists to a one dimensional list :

list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flatten_array = [numbers_lst for row in list_of_lists for numbers_lst in row]
print(flatten_array)

# output
# [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Using list comprehension create the following list of tuples:

[(0, 1, 0, 0, 0, 0, 0),
(1, 1, 1, 1, 1, 1, 1),
(2, 1, 2, 4, 8, 16, 32),
(3, 1, 3, 9, 27, 81, 243),
(4, 1, 4, 16, 64, 256, 1024),
(5, 1, 5, 25, 125, 625, 3125),
(6, 1, 6, 36, 216, 1296, 7776),
(7, 1, 7, 49, 343, 2401, 16807),
(8, 1, 8, 64, 512, 4096, 32768),
(9, 1, 9, 81, 729, 6561, 59049),
(10, 1, 10, 100, 1000, 10000, 100000)]

tuple_with_0 = [(i , i**i,i**2,i**3,i**4,i**5) for i in range(11)]
print(tuple_with_0)
result = [(i, i**0, i**1, i**2, i**3, i**4, i**5) for i in range(11)]

print('The result is here', result)

# Flatten the following list to a new list:

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
# output:
# [['FINLAND','FIN', 'HELSINKI'], ['SWEDEN', 'SWE', 'STOCKHOLM'], ['NORWAY', 'NOR', 'OSLO']]

flattened_countries = [country for nordic in countries for country in nordic]
print(flattened_countries)

# Change the following list to a list of dictionaries:

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]

def country_dict():
  dict_country = []
  for country in countries:
    country_name = country[0][0].upper()
    country_cap = country[0][1].upper()
    dict_country.append({
      'country_name': country_name,
      'country_capital' : country_cap})
  print(dict_country)

country_dict()

# comprehension way : 

countries = [[('Finland', 'Helsinki')],
             [('Sweden', 'Stockholm')],
             [('Norway', 'Oslo')]]

result = [
    {'country': country[0][0].upper(),
     'city': country[0][1].upper()}
    for country in countries
]

print(result)

# Change the following list of lists to a list of concatenated strings:

names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
# output
# ['Asabeneh Yetaeyeh', 'David Smith', 'Donald Trump', 'Bill Gates']

result = [
  name[0][0] + ' ' + name[0][1]
  for name in names
]
print(result)


    

  # Write a lambda function which can solve a slope or y-intercept of linear functions.

slope = lambda x1,y1,x2,y2 : y2-y1/x2-x1
print(slope(1,2,3,4))

