# Write a function which generates a six digit/character random_user_id. 

import random
import string

def random_user_id():
    characters = string.ascii_letters + string.digits
    user_id = ''.join(random.choices(characters, k=6))
    return user_id

print(random_user_id())

# Modify the previous task. Declare a function named user_id_gen_by_user. It doesn’t take any parameters but it takes two inputs using input(). One of the inputs is the number of characters and the second input is the number of IDs which are supposed to be generated.

def user_id_gen_by_user():

    characters_set = string.ascii_letters + string.digits
    num_of_char = int(input('Enter number of characters: '))
    num_of_IDs = int(input('Enter number of IDs: '))

    for i in range(num_of_IDs):
        user_ids = ''.join(random.choices(characters_set, k = num_of_char))
        print(user_ids)

user_id_gen_by_user()

# random.choices(sequence_of_elements(might be string or list), k = (number of characters to be chosen))

import random

fruits = ['apple', 'banana', 'orange', 'mango']

result = random.choices(fruits, k=2)  # fruits = sequence_of_elements and k is number of char to be chosen

print(result)

# Write a function named rgb_color_gen. It will generate rgb colors (3 values ranging from 0 to 255 each).

print(string.digits)

def rgb_color_gen():
    # number_set = string.digits

    rgb = list()

    for i in range(4):
        total = ''.join(random.choices(string.digits, k = 3))
        rgb.append(total)
    print(rgb)

rgb_color_gen()

print(random.randint(0,255))


def random_rgb():
    number_of_rgb = int(input('Enter number of rgb colors you want: '))
    rgb = []

    for i in range(number_of_rgb):
        r = random.randint(0,255)
        g = random.randint(0,255)
        b = random.randint(0,255)
        total = r,g,b
        print('the rgb is {},{},{}'.format(r,g,b)) 
        rgb.append(total)
        print(rgb)
        

random_rgb()

# Write a function list_of_hexa_colors which returns any number of hexadecimal colors in an array (six hexadecimal numbers written after #. Hexadecimal numeral system is made out of 16 symbols, 0-9 and first 6 letters of the alphabet, a-f. Check the task 6 for output examples).

def list_of_hexa_colors():
    hexa_char = '#' + string.digits + 'abcdef'
    num_of_hex_color = int(input("Enter number of hexdecimal color you want: "))
    hexa_list = []
    for i in range(num_of_hex_color):
        hexa_decimal = ''.join(random.choices(hexa_char, k = 6))
        hexa_list.append(hexa_decimal)
    print(hexa_list)

list_of_hexa_colors()


# Write a function list_of_rgb_colors which returns any number of RGB colors in an array.

def list_of_rgb_colors():
    rgb_list = []
    rgb_input = int(input("Enter the number of rgb numbers you need: "))

    for i in range(rgb_input):
        rgb_made = ''.join(random.choices(string.digits, k = 3))
        rgb_list.append(rgb_made)

    print(rgb_list)

list_of_rgb_colors()


# Write a function generate_colors which can generate any number of hexa or rgb colors.

def generate_colors(color_type):
    color_list = []
    color_num = int(input('Enter number of colors you: '))
    if color_type == 'hexa':
        char_hexa = string.digits + 'abcdef'
        for i in range(color_num):
            hexa_total = '#' + ''.join(random.choices(char_hexa, k = 6))
            color_list.append(hexa_total)
        return color_list
    elif color_type == 'rgb':
        for i in range(color_num):
            r = random.randint(0,255)
            g = random.randint(0,255)
            b = random.randint(0,255)
            rgb_total = r,g,b
            color_list.append(rgb_total)
        return color_list
    else:
        print('Give real color type hexa or rgb')

print(generate_colors('hexa'))


# Call your function shuffle_list, it takes a list as a parameter and it returns a shuffled list

def shuffle_list(shuffle_input):
        
     random.shuffle(shuffle_input)
     return shuffle_input

print(shuffle_list([1,2,3,4,5]))

import random

def shuffle_list(shuffle_input):
    random.shuffle(shuffle_input)
    return shuffle_input

print(shuffle_list([1, 2, 3, 4, 5]))


# Write a function which returns an array of seven random numbers in a range of 0-9. All the numbers must be unique.

def seven_random():
    seven_num_list =[]
    for i in range(0,10):
      seven_numbers = random.randint(0,9)
      seven_num_list.append(seven_numbers)
    print(seven_num_list)

seven_random()