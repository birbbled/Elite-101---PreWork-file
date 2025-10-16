print("Welcome to this chatbox!")

name = input("What is your name?")
age = int(input("How old are you?"))

print("Options: 1. Tell me happy birthday. 2. Play a game with me. 3. Tell me a joke")
menu = int(input("How can I help you today?"))

if menu == 1:
    print("Happy birthday")
elif menu == 2:
    print("Let's play tic tac toe")
else:
    print("Why did the chicken cross the road?")
    print("To get to the other side!")