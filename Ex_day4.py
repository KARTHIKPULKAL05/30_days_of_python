# Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.

# str1 = 'Thirty'
# str2 = 'Days'
# str3 = 'Of'
# str4 = 'Python'

# concatenated_str = str1 + ' ' + str2 + ' ' + str3 + ' ' + str4
# concatenated_str_1 = '\t'.join([str1,str2,str3,str4])
# print(concatenated_str)
# print("join_method : ", concatenated_str_1)


# Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.

# sec_str1 = 'Coding'
# sec_str2 = 'For'
# sec_str3 = 'All'
# sec_str_concatenated = '\t'.join([sec_str1,sec_str2,sec_str3])
# print("sec_problem : ", sec_str_concatenated)

# Declare a variable named company and assign it to an initial value "Coding For All".

company = 'Coding For All'

# Print the variable company using print().
print(company)

# Print the length of the company string using len() method and print().

print(len(company))

# Change all the characters to uppercase letters using upper() method.

print(company.upper())

# Change all the characters to lowercase letters using lower() method.

print(company.lower())

# Cut(slice) out the first word of Coding For All string.

print(company[7:])

# Check if Coding For All string contains a word Coding using the method index, find or other methods.

print('Coding' in company)

# Replace the word coding in the string 'Coding For All' to Python.
print(company.replace('Coding For All','Python'))

# Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All.

print(company.capitalize())
print(company.title())
print(company.swapcase())

# Split the string 'Coding For All' using space as the separator (split()) .

print(company.split())

# Change "Python for Everyone" to "Python for All" using the replace method or other methods.

replace_method = "Python for Everyone"
print(replace_method.replace('Everyone','All'))

# "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.

mnc = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"

print(mnc.split(','))

# What is the character at index 0 in the string Coding For All.
print(company[0])

# What is the last index of the string Coding For All.
print(company[-1])

# What character is at index 10 in "Coding For All" string.

print(company[10])

radius = 10
area = 3.14 * radius ** 2
radius = 10
area = 3.14 * radius ** 2
print('The area of a circle with radius {} is {} meters square'.format(radius,area))