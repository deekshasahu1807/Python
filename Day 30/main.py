#FileNotFound
with open("data.txt") as f:
    f.readline()

# Error: FileNotFoundError: [Errno 2] No such file or directory: 'data.txt'

try:
    file = open("data.txt")
    a_dictionary = {"key":"value"}
    print(a_dictionary['key'])
except FileNotFoundError:
    # If something found in try block then we must put the code here to fix it, so after try except block will run
    file = open("data.txt", "w")
    file.write("Something")
except KeyError as e_msg:
    print(f"The key {e_msg} does not exist")
else:
   # If everything goes well and no exception is found then this block of code will run
   content = file.read()
   print(content)
finally:
    # This block of code will always run, no matter what happens
    file.close()
    print("File closed")
    # Raise is a type that will raise an error and no matter if you have created it or not
    # raise TypeError("This is an error that I made up.")

height = float(input("Please enter your height in inches: "))
weight = int(input("Please enter your weight in kg: "))

if height > 118.11:
    raise ValueError("Human height should not be over 118.11 inches")

bmi = weight / (height ** 2)
print(bmi)


# Day 26: NATO alphabetic Program

import pandas

data = pandas.read_csv("nato_phonetic_alphabet.csv")
phonetic_dict = {row.letter:row.code for (index, row) in data.iterrows()}
# print(phonetic_dict)

def generate_phonetic():
    word = input("Enter your name: ").upper()
    try:
        phonetic_words = [phonetic_dict[letter] for letter in word]
    except KeyError:
        print(f"Sorry, only letters in the alphabet please.")
        generate_phonetic()
    else:
        print(phonetic_words)

generate_phonetic()