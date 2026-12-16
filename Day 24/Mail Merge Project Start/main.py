#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
#Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
#Hint3: This method will help you: https://www.w3schools.com/python/ref_string_strip.asp

with open("Input/Names/invited_names.txt", "r") as invited_names_file:
    invited_names = invited_names_file.readlines()

with open("Input/Letters/starting_letter.txt", "r") as starting_letter_file:
    starting_letter = starting_letter_file.read()
    for invited_name in invited_names:
        name_letter = starting_letter.replace("[name]", invited_name.strip("\n"))

        with open("Output/ReadyToSend/letter_for_"+ invited_name + ".txt", "w") as ready_to_send_file:
            ready_to_send_file.write(name_letter)