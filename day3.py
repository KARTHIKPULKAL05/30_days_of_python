#A boolean data type represents one of the two values: True or False. The use of these data types will be clear once we start using the comparison operator. The first letter T for True and F for False should be capital unlike JavaScript. Example: Boolean Values

# Python language supports several types of operators. 

#Assignment Operators : 

x = 5 
print(x)

x+=5 # x = x +5
x-=5 # x = x-5
x*=5 # x x * 5
x/=5 # x =  x/5
x**=5 # x = x**5
x%=5 # x x % 5
x = x % 5

x//=5 # x = x // 5
X = 4
X |= 5 # x = x|5
X^=5 # x = x^5


# Arithimetic Operators : 

a = 1 
b = 2
addition = a + b # 1 + 2 = 3
subtraction = a - b # 1 - 2 = -1
multiplication = a * b # 1 * 2 = 2
division = a / b # 1 / 2 = 0.5
modulus = a % b # 1 % 2 = 1
floor_division = a // b # 1 // 2 = 0
exponentiation = a ** b # 1 ** 2 = 1

# Comparison Operators :
 
y = 2
x == y # x is equal to y
x != y # x is not equal to y 
x>y # x is greater than y 
x < y # x is less than y
x >= y # x is greater than or equals to y
x <= y # x is less than or equals to y

print(3 > 2) 
print(3 >= 2)
print(3 <= 2)
print(3 < 2)
print(3 == 2)
print(3 != 2)
print(len('mango') == len('orange')) # False
print(len('mango') != len('orange')) # True
print(len('mango') < len('orange')) # True
print(len('mango') > len('orange')) # False


# In addition to the above comparison operator Python uses:

# is: Returns true if both variables are the same object(x is y)
# is not: Returns true if both variables are not the same object(x is not y)
# in: Returns True if the queried list contains a certain item(x in y)
# not in: Returns True if the queried list doesn't have a certain item(x not in y)

print('3 is 3', 3 == 3) # True because the values are same
print('3 is not 2', 3 != 3) # True because the values are not same
print('ka' in 'karthik') # True because the letters 'ka' is present in word 'karthik'
print('y' not in 'karthik') # True because 'y' is not in the word 'karthik'
print('4 is 2**2: ', 4 == 2**2)


# Logical Operators

# Unlike other programming languages python uses keywords and, or and not for logical operators. Logical operators are used to combine conditional statements:

# and operator = Give True if both the values are true. 
# or operator = Gives True if any one of them is true.
# not operator = Make True , False and False , True.

print(3 > 2 and 4 > 3) # True - because both statements are true
print(3 > 2 and 4 < 3) # False - because the second statement is false
print(3 < 2 and 4 < 3) # False - because both statements are false
print('True and True: ', True and True)
print(3 > 2 or 4 > 3)  # True - because both statements are true
print(3 > 2 or 4 < 3)  # True - because one of the statements is true
print(3 < 2 or 4 < 3)  # False - because both statements are false
print('True or False:', True or False)
print(not 3 > 2)     # False - because 3 > 2 is true, then not True gives False
print(not True)      # False - Negation, the not operator turns true to false
print(not False)     # True
print(not not True)  # True
print(not not False) # False



