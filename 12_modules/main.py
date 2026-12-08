# Importing a Module
# To import the file we use the import keyword and the name of the file only.

import mymodule

print(mymodule.generate_full_name("karthik","pulkal")) #module_name.module_function(arguments)


from mymodule import generate_full_name, sum_two_nums, person, gravity
print(generate_full_name('Asabneh','Yetayeh'))
print(sum_two_nums(1,9))
mass = 100
weight = mass * gravity()
print(weight)
print(person()['first_name'])


from mymodule import generate_full_name as fullname, sum_two_nums as total , person as p , gravity as g
print(fullname('k','p'))
print(total(2,3))
mass = 8
weights = mass * g()
print(weights)
print(p()['first_name'])