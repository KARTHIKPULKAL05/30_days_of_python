# Using python os module it is possible to automatically perform many operating system tasks. The OS module in Python provides functions for creating, changing current working directory, and removing a directory (folder), fetching its contents, changing and identifying the current directory.

from os import mkdir,chdir,rmdir,getcwd,listdir
# mkdir('directory_name_1')
# chdir('python')
# print(getcwd())
# rmdir('directory_name_1')

print(listdir())
print(listdir('directory_name'))
rmdir('directory_name')


