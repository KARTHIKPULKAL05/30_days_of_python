# # String: 
# #Text is a string data type. Any data type written as text is a string. Any data under single, double or triple quote are strings. There are different string methods and built-in functions to deal with string data types. To check the length of a string use the len() method.

# # letter = 'P' 
# # print(letter) # P
# # print(len(letter)) # 1

# # MultiLine string is created by using triple single (''') or triple double quotes("""). See the example below: 

# # multiline_string = '''I am a teacher and enjoy teaching.
# # I didn't find anything as rewarding as empowering people. 
# # That is why I created 30 days of python
# # '''

# # print(multiline_string)

# # double_quotes_string = """I am karthik pulkal and also I'm greatful to learn from the 30 days of python and also it makes me feel that python is very easy to learn and make any script in future after I learn basics.
# # """

# #concatenation : 
# #We can connect strings together. Merging or connecting strings is called concatenation.

# # first_name = 'Karthik'
# # last_name = 'pulkal'
# # space = ' '
# # full_name = first_name + space + last_name
# # print(full_name) # karthik pulkal
# # print(len(first_name)) # 7
# # print(len(last_name)) # 6

# """ In Python and other programming languages \ followed by a character is an escape sequence. Let us see the most common escape characters:

#     \n : new line
#     \t : Tab means(8 spaces)
#     \\ : Back slash
#     \' : Single quote (')
#     \" : Double quote (")

# """

# print("This is karthik. \nHow are you?")
# print("Hello! \thow you doing?")
# print("Hello \\Bitch")
# print('Karthik said : \"Hello man\"')


# """
# String formatting
# Old Style String Formatting (% Operator)

# In Python there are many ways of formatting strings. In this section, we will cover some of them. The "%" operator is used to format a set of variables enclosed in a "tuple" (a fixed size list), together with a format string, which contains normal text together with "argument specifiers", special symbols like "%s", "%d", "%f", "%.number of digitsf".

#     %s - String (or any object with a string representation, like numbers)
#     %d - Integers
#     %f - Floating point numbers
#     "%.number of digitsf" - Floating point numbers with fixed precision



# """

# # cars = 'BMW'
# # bike = 'Honda'
# # phone = 'samsung'
# # my_bag = 'I have car of brand %s and bike of %s and phone of %s' %(cars,bike,phone)

# # print(my_bag)

# # String , Numbers and Float: 

# # naam = 'Karthik'
# # umar = 20
# # height = 1.625

# # my_body = 'My name is %s and my age is %d and my height is %.2f' %(naam,umar,height)
# # print(my_body)


# """
# New Style String Formatting (str.format)

# This format was introduced in Python version 3.
# """

# # college = 'JBIET'
# # rollno = 3792
# # section = 'A'

# # engineering = 'my college name is {} , roll no is {} and my section is {}'.format(college,rollno,section)

# # print(engineering)


# """
# String Interpolation / f-Strings (Python 3.6+)

# Another new string formatting is string interpolation, f-strings. Strings start with f and we can inject the data in their corresponding positions.
# """

# # a = 4
# # b = 3
# # print(f'{a} + {b} = {a +b}')
# # print(f'{a} - {b} = {a - b}')
# # print(f'{a} * {b} = {a * b}')
# # print(f'{a} / {b} = {a / b:.2f}')
# # print(f'{a} % {b} = {a % b}')
# # print(f'{a} // {b} = {a // b}')
# # print(f'{a} ** {b} = {a ** b}')

# # Python Strings as Sequences of Characters

# # Python strings are sequences of characters, and share their basic methods of access with other Python ordered sequences of objects – lists and tuples. The simplest way of extracting single characters from strings (and individual members from any sequence) is to unpack them into corresponding variables.

# langauge = 'python'
# # a,b,c,d,e,f = langauge
# # print(a)
# # print(b)
# # print(c)
# # print(d)
# # print(e)
# # print(f)


# # Accessing Characters in Strings by Index

# # In programming counting starts from zero. Therefore the first letter of a string is at zero index and the last letter of a string is the length of a string minus one.

# # print(langauge[0]) # p
# # print(langauge[-1]) # n

# # Slicing Python Strings

# # In python we can slice strings into substrings.

# # f3 = langauge[0:3] #pyt
# # l3 = langauge[3:6] #hon
# # print(f3)
# # print(l3)

# # another way

# # first3 = langauge[:3]
# # last3 = langauge[3:]
# # print(first3) #pyt
# # print(last3) #hon

# # l_3 = langauge[-3:] #hon
# # last_3 = langauge[3:] #hon
# # print(l_3)
# # print(last_3)

# # Reversing a String

# # We can easily reverse strings in python.

# grettings = 'Hello'
# reversed_greet = grettings[::-1]
# print(reversed_greet) #olleH

# # Skipping Characters While Slicing

# # It is possible to skip characters while slicing by passing step argument to slice method.

# skip_str = grettings[0:6:2]
# print(skip_str) 

# """ 
# Here above the 'Hello' word letters where skipped by : 
# It counts not from zero but 1 for this method. First letter is 'H' then second one is 'e' so skip it and then 'l' is printed bcoz it is not skipped. Then from the letter 'l' we count again and then we skip the second 'l' and then we print 'o'.

# """


string_slicing = "Karthikpulkal"
sliced_one = string_slicing[0:3]
print(sliced_one)
sliced_two = string_slicing[3:7:5]
print(sliced_two)