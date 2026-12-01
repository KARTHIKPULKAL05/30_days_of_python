# Declare an empty list

empty = []
print(empty)
# Declare a list with more than 5 items

five_items = [1,3,4,5,6]
print(five_items)

# Find the length of your list

print(len(five_items))

# Get the first item, the middle item and the last item of the list

print(five_items[0:5:2])

# Declare a list called mixed_data_types, put your(name, age, height, marital status, address)

mixed_data_types = ["karthik", 20, 6.7, False, "attapur"]

# Declare a list variable named it_companies and assign initial values Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon.

it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Orcale', 'Amazon']

# Print the number of companies in the list

print(len(it_companies))

# Print the first, middle and last company

print(it_companies[0:7:3])

# Print the list after modifying one of the companies

# Add an IT company to it_companies

it_companies.append('TaoDigitals')
print(it_companies)

# Insert an IT company in the middle of the companies list

it_companies.insert(8, 'Deliote')
print(it_companies)

# Change one of the it_companies names to uppercase (IBM excluded!)

it_companies[2] = it_companies[2].upper()
print(it_companies)

# Join the it_companies with a string '#;  '

string = '#'

it_companies.extend(string)
print(it_companies)

# Check if a certain company exists in the it_companies list.

print('IBM' in it_companies)

# Sort the list using sort() method

print(sorted(it_companies))

# Reverse the list in descending order using reverse() method

it_companies.reverse()
print(it_companies)

# Slice out the first 3 companies from the list

print(it_companies[0:3])

# Slice out the last 3 companies from the list

print(it_companies[-3:])

# Slice out the middle IT company or companies from the list 

print(it_companies[4:6])

# Remove the first IT company from the list

it_companies.remove('#')
print(it_companies)

# Remove the middle IT company or companies from the list

it_companies.remove('Orcale')
print(it_companies)

# Remove the last IT company from the list

it_companies.remove('Facebook')
print(it_companies)

# Remove all IT companies from the list

it_companies.clear()
print(it_companies)

# Join the following lists:

front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']

front_end.extend(back_end)
print(front_end)


# After joining the lists in question 26. Copy the joined list and assign it to a variable full_stack, then insert Python and SQL after Redux.

full_stack = front_end.copy()
print(full_stack)
full_stack.insert(5, 'Python')
print(full_stack)


# Exercises Level 2 

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

# Sort the list and find the min and max age

print(sorted(ages))

min_age = min(ages)
max_age = max(ages)

print(min_age,max_age)

# Add the min age and the max age again to the list

ages.append(min_age)
ages.append(max_age)
print(ages)


# Find the median age (one middle item or two middle items divided by two)

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

ages.sort()

n = len(ages)

if n % 2 == 0:
    median = (ages[n//2 - 1] + ages[n//2]) / 2
else:
    median = ages[n//2]

print("Median age:", median)



# Average 

ages.sort()
print(ages)

n = len(ages)
print(n)

avg = sum(ages) / n
print(avg)


# Find the range of the ages (max minus min)

range_ages = max(ages) - min(ages)
print(range_ages)

# Compare the value of (min - average) and (max - average), use abs() method

min_avg = min(ages) - avg
print(min_avg)
max_avg = max(ages) - avg
print(max_avg)

difference1 = abs(min_avg)
difference2 = abs(max_avg)

print(difference1, difference2)


