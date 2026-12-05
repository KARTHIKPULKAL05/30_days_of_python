# Loops

# Life is full of routines. In programming we also do lots of repetitive tasks. In order to handle repetitive task programming languages use loops. Python programming language also provides the following types of two loops:
# 1.  while loop
# 2.  for loop

# While Loop

# We use the reserved word while to make a while loop. It is used to execute a block of statements repeatedly until a given condition is satisfied. When the condition becomes false, the lines of code after the loop will be continued to be executed.

# count = 0
# while count < 5:
#   count += 1
#   print(count)

# In the above while loop, the condition becomes false when count is 5. That is when the loop stops. If we are interested to run block of code once the condition is no longer true, we can use else.

count_1 = 0
# while count_1 < 5:
#   count_1 += 1
#   print(count_1)
# else:
#   print(count_1)

# The above loop condition will be false when count is 5 and the loop stops, and execution starts the else statement. As a result 5 will be printed.

# Break and continue

# Break is used to when we want to get out of the loop or stop the loop iteration

while count_1 < 5:
  print(count_1)
  count_1 += 1
  if count_1 == 3:
    break

cont = 0

while cont < 5:
  if cont == 3:
    cont += 1
    continue
  print(cont)
  cont += 1

# For Loop


