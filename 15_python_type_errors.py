# Python Error Types

# When we write code it is common that we make a typo or some other common error. If our code fails to run, the Python interpreter will display a message, containing feedback with information on where the problem occurs and the type of an error. It will also sometimes gives us suggestions on a possible fix. Understanding different types of errors in programming languages will help us to debug our code quickly and also it makes us better at what we do.

# Let us see the most common error types one by one. First let us open our Python interactive shell. Go to your you computer terminal and write 'python'. The python interactive shell will be opened.

'''
Example 1: SyntaxError

>>> print 'Hello'
  File "<python-input-0>", line 1
    print 'Hello'
    ^^^^^^^^^^^^^
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?

As you can see we made a syntax error because we forgot to enclose the string with parenthesis and Python already suggests the solution. Let us fix it.

>>> print('Hello')
Hello

The error was a SyntaxError. After the fix our code was executed without a hitch. Let see more error types.

'''

# NameError

'''
Example 1: NameError

print(age)
Traceback (most recent call last):
  File "<python-input-2>", line 1, in <module>
    print(age)
          ^^^
NameError: name 'age' is not defined

As you can see from the message above, name age is not defined. Yes, it is true that we did not define an age variable but we were trying to print it out as if we had had declared it. Now, lets fix this by declaring it and assigning with a value.

>>> age = 20
>>> print(age)
20

The type of error was a NameError. We debugged the error by defining the variable name.
'''


#IndexError

'''
Example 1: IndexError

number = [1,2,3,4,5]
>>> number[5]
Traceback (most recent call last):
  File "<python-input-6>", line 1, in <module>
    number[5]
    ~~~~~~^^^
IndexError: list index out of range

In the example above, Python raised an IndexError, because the list start the indexing with zero so it has only indexes from 0 to 4 , so it was out of range.
'''

# ModuleNotFoundError

'''
Example 1: ModuleNotFoundError

import maths
Traceback (most recent call last):
  File "<python-input-7>", line 1, in <module>
    import statisticss
ModuleNotFoundError: No module named 'statisticss'

In the example above, I added an extra s to statistics deliberately and ModuleNotFoundError was raised. Lets fix it by removing the extra s from statisticss.

import statistics
>>> statistics.mean(number)
3

We fixed it, so let's use some of the functions from the math module.

'''

# AttributeError

'''
statistics.means(number)
Traceback (most recent call last):
  File "<python-input-13>", line 1, in <module>
    statistics.means(number)
    ^^^^^^^^^^^^^^^^
AttributeError: module 'statistics' has no attribute 'means'. Did you mean: 'mean'?


As you can see, I made a mistake again! Instead of mean, I tried to call a means from statistic module. It raised an attribute error, it means, that the attribute does not exist in the module. Lets fix it by changing from means to mean.

statistics.mean(number)
3

Now, when we call mean from the statistic module we got the result.
'''

# KeyError

'''
Example 1: KeyError

person = { 'name' : 'karthik', 'country' : 'india'}
>>> person['name']
'karthik'
>>> person['county']
Traceback (most recent call last):
  File "<python-input-16>", line 1, in <module>
    person['county']
    ~~~~~~^^^^^^^^^^
KeyError: 'county'

As you can see in the above example that I have typed county instead of country . So this is a key error and the fix is quite straight forward. Let's do this!

person = { 'name' : 'karthik', 'country' : 'india'}
>>> person['name']
'karthik'
>>> person['county']
Traceback (most recent call last):
  File "<python-input-16>", line 1, in <module>
    person['county']
    ~~~~~~^^^^^^^^^^
KeyError: 'county'
>>> person['country']
'india'

We debugged the error, our code ran and we got the value.
'''

# TypeError

'''
Example 1: TypeError

4 + '3'
Traceback (most recent call last):
  File "<python-input-18>", line 1, in <module>
    4 + '3'
    ~~^~~~~
TypeError: unsupported operand type(s) for +: 'int' and 'str'

n the example above, a TypeError is raised because we cannot add a number to a string. First solution would be to convert the string to int or float. Another solution would be converting the number to a string (the result then would be '43'). Let us follow the first fix.

4 + '3'
Traceback (most recent call last):
  File "<python-input-18>", line 1, in <module>
    4 + '3'
    ~~^~~~~
TypeError: unsupported operand type(s) for +: 'int' and 'str'
>>> 4 + int('3')
7
>>> str(4) + '3'
'43'
>>> 
Error removed and we got the result we expected.

The typerror caused when we do operations with unlike datatype as shown in the above example
'''

# ImportError

'''
Example 1: TypeError

from math import power
Traceback (most recent call last):
  File "<python-input-21>", line 1, in <module>
    from math import power
ImportError: cannot import name 'power' from 'math' (unknown location)

There is no function called power in the math module, it goes with a different name: pow. Let's correct it:

>>> from math import power
Traceback (most recent call last):
  File "<python-input-24>", line 1, in <module>
    from math import power
ImportError: cannot import name 'power' from 'math' (unknown location)
>>> from math import pow
>>> pow(3,2)
9.0
>>> 


'''

# ValueError

'''
int('12a')
Traceback (most recent call last):
  File "<python-input-27>", line 1, in <module>
    int('12a')
    ~~~^^^^^^^
ValueError: invalid literal for int() with base 10: '12a'

We cannot change the string into int because of the 'a' letter in it.
'''

# ZeroDivisionError

'''
Example : 
1/0
Traceback (most recent call last):
  File "<python-input-29>", line 1, in <module>
    1/0
    ~^~
ZeroDivisionError: division by zero

We cannot divide anything with zero . 
'''

