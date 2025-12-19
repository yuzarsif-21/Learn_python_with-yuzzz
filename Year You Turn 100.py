name = input("What is your name?")
# this asks the user for his name then registers it as the variant called "name"
# so if when the user inputs a name the system regiters it as "name"
Age = int(input("What is your age?"))
# this does the same to the age
Age_100 = 100 - Age
# this calculates the user left years to turn a 100 years old
Message = f"Hello Dear {name} , unfortunately you still need {Age_100} to be 100 years old"
# this is a pre edited message to just fill in the years the user still needs to turn a hundred years old#
print(Message)
