# String: 
#Text is a string data type. Any data type written as text is a string. Any data under single, double or triple quote are strings. There are different string methods and built-in functions to deal with string data types. To check the length of a string use the len() method.

# letter = 'P' 
# print(letter) # P
# print(len(letter)) # 1

# MultiLine string is created by using triple single (''') or triple double quotes("""). See the example below: 

# multiline_string = '''I am a teacher and enjoy teaching.
# I didn't find anything as rewarding as empowering people. 
# That is why I created 30 days of python
# '''

# print(multiline_string)

# double_quotes_string = """I am karthik pulkal and also I'm greatful to learn from the 30 days of python and also it makes me feel that python is very easy to learn and make any script in future after I learn basics.
# """

#concatenation : 
#We can connect strings together. Merging or connecting strings is called concatenation.

# first_name = 'Karthik'
# last_name = 'pulkal'
# space = ' '
# full_name = first_name + space + last_name
# print(full_name) # karthik pulkal
# print(len(first_name)) # 7
# print(len(last_name)) # 6

""" In Python and other programming languages \ followed by a character is an escape sequence. Let us see the most common escape characters:

    \n : new line
    \t : Tab means(8 spaces)
    \\ : Back slash
    \' : Single quote (')
    \" : Double quote (")

"""

# print("This is karthik. \nHow are you?")
# print("Hello! \thow you doing?")
# print("Hello \\Bitch")
# print('Karthik said : \"Hello man\"')


"""
String formatting
Old Style String Formatting (% Operator)

In Python there are many ways of formatting strings. In this section, we will cover some of them. The "%" operator is used to format a set of variables enclosed in a "tuple" (a fixed size list), together with a format string, which contains normal text together with "argument specifiers", special symbols like "%s", "%d", "%f", "%.number of digitsf".

    %s - String (or any object with a string representation, like numbers)
    %d - Integers
    %f - Floating point numbers
    "%.number of digitsf" - Floating point numbers with fixed precision



"""

# cars = 'BMW'
# bike = 'Honda'
# phone = 'samsung'
# my_bag = 'I have car of brand %s and bike of %s and phone of %s' %(cars,bike,phone)

# print(my_bag)

# String , Numbers and Float: 

# naam = 'Karthik'
# umar = 20
# height = 1.625

# my_body = 'My name is %s and my age is %d and my height is %.2f' %(naam,umar,height)
# print(my_body)


"""
New Style String Formatting (str.format)

This format was introduced in Python version 3.
"""

# college = 'JBIET'
# rollno = 3792
# section = 'A'

# engineering = 'my college name is {} , roll no is {} and my section is {}'.format(college,rollno,section)

# print(engineering)


"""
String Interpolation / f-Strings (Python 3.6+)

Another new string formatting is string interpolation, f-strings. Strings start with f and we can inject the data in their corresponding positions.
"""

a = 4
b = 3
print(f'{a} + {b} = {a +b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')