PLACEHOLDER = "[name]"
with open("./Input/Names/invited_names.txt") as names_file:
    names = names_file.readlines()
    
with open("./Input/Letters/starting_letter.txt") as letter_file:
    letter = letter_file.read()
    for name in names:
        new_letter = letter.replace(PLACEHOLDER,name.strip())
        print(new_letter) 
        with open(f"./Output/ReadyToSend/Letter_for_{name}.docx",mode = "w") as completed_letter:
            completed_letter.write(new_letter)