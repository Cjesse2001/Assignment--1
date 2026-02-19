# write a program asking user for five lines of text and saves them in a file named notes.txt

with open("note.txt", mode="w") as file:
    for i in range(1, 6):
        line = input(f"Enter each {i}: ")
        file.write(line + "\n")
    print("All lines have been saved to note.txt successfully")
          


import calculator
from calculator import add_nums, substract_nums, multiply_nums, divide_nums

functions = [add_nums, substract_nums, multiply_nums, divide_nums]

try:
    for func in functions:
        print(func())
    
except ZeroDivisionError as error:
    print("Number is not divisible")
except TypeError as error:
    print("This is an error")
except ValueError as error:
    print("This is a big error")
else:
    print("All was okay")




f_name = r"C:\Users\User\Desktop\Assignment -1\folder two\story.txt"
with open(f_name, mode="r") as file:
    content = file.read()
    words = content.split()
    word_count = len(content)

    

try:
    
    print(f"The total number is {word_count}")
except FileNotFoundError as error:
    print(error, "Sorry file not found")
else:
    print("You have successfully opened the file 'story.txt'")