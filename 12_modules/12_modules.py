# Modules

# What is a Module

# A module is a file containing a set of codes or a set of functions which can be included to an application. A module could be a file containing a single variable, a function or a big code base.

# Modules are like ready made clothes that are bought in the malls . We don't have to wait for them to get weavied and then we buy them . They are already made and then kept for using. Or say a frozen pizza where we just have to oven it . We don't have to start by making dough , sauce and cheese them and then oven it. We just have to oven it and eat. Modules are like that, we just have to use them like functions which are already made or functions with big code base. 


# Creating a Module

# To create a module we write our codes in a python script and we save it as a .py file. Create a file named mymodule.py inside your project folder. Let us write some code in this file.

def generate_full_name(first_name,last_name):  # See this code in mymodule.py file and execution in the main.py file
  return first_name + ' ' + last_name


# Create main.py file in your project directory and import the mymodule.py file.


# Importing a Module

# To import the file we use the import keyword and the name of the file only.

import mymodule

print(mymodule.generate_full_name("karthik","pulkal")) #module_name.module_function(arguments)


# Import Functions from a Module
# We can have many functions in a file and we can import all the functions differently.

# main.py file
from mymodule import generate_full_name, sum_two_nums, person, gravity
print(generate_full_name('Asabneh','Yetayeh'))
print(sum_two_nums(1,9))
mass = 100
weight = mass * gravity()
print(weight)
print(person()['firstname'])

# Syntax	                 Meaning
# person	                 Function reference
# person()	               Calls the function
# person()['first_name']	 Calls function and accesses dictionary value
# persons['first_name']	   Accesses a key from a dictionary variable

# 1. import mymodule imports the entire module,
# whereas from mymodule import function imports specific objects.

# 2. import mymodule requires the module name to access functions,
# whereas from mymodule import function allows direct access.

# 3. import mymodule uses mymodule.function(),
# whereas from mymodule import function uses function().

# 4. import mymodule maintains the module namespace,
# whereas from mymodule import function brings imported names into the current namespace.

# 5. import mymodule allows access to all public module attributes,
# whereas from mymodule import function allows access to imported objects.

# 6. import mymodule is useful when using multiple functions,
# whereas from mymodule import function is useful when using specific functions.

# 7. import mymodule reduces naming conflicts,
# whereas from mymodule import function may cause naming conflicts.

# 8. import mymodule uses the syntax: import math,
# whereas from mymodule import function uses: from math import sqrt.


# Import Functions from a Module and Renaming

# During importing we can rename the name of the module.

from mymodule import generate_full_name as fullname, sum_two_nums as total, person as p, gravity as g
print(fullname('Asabneh','Yetayeh'))
print(total(1,9))
mass = 100
weight = mass * g()
print(weight)
print(p()['first_name'])


# Import Built-in Modules

# Using python os module it is possible to automatically perform many operating system tasks. The OS module in Python provides functions for creating, changing current working directory, and removing a directory (folder), fetching its contents, changing and identifying the current directory.

from os import mkdir,chdir,rmdir,getcwd
mkdir('directory_name') # Creates a directory
chdir('path') # Changes your current working directory.
print(getcwd()) # Returns the path of your current working directory.
rmdir('path') # Removes an empty directory.
rmdir('diretory_name')
