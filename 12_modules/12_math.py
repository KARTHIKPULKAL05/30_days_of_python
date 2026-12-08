# Math Module

# Module containing many mathematical operations and constants.

import math

print(math.sqrt(2))
print(math.ceil(9.81)) # rounding to the highest
print(math.pow(2,3)) # Expontential function 
print(math.pi)
print(math.floor(9.81)) # rounding to the lowest

# Now, we have imported the math module which contains lots of function which can help us to perform mathematical calculations. To check what functions the module has got, we can use help(math), or dir(math). This will display the available functions in the module. If we want to import only a specific function from the module we import it as follows:

from math import pi
print(pi)

# It is also possible to import multiple functions at once

from math import sqrt,sin,cos,pow,floor,pi,radians

print(sqrt(4))
print(sin(3.14)) #  Python's math.sin() accepts radians, not degrees.
# To give angle we must use : 
print(sin(radians(30)))

# But if we want to import all the function in math module we can use * .

from math import*
print(pi)
print(pow(3,2))
print(sqrt(9))

# When we import we can also rename the name of the function.

from math import tan as TAN

print(TAN(30))


