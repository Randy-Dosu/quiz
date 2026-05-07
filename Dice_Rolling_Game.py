import random

def code():
        Result1 = random.randint(1,6)
        Result2 = random.randint(1,6)
        print('(' ,Result1 , ',' , Result2 , ')')
count = 0
while True:
    userInput = input('Roll the dice (y/n): ')
    if userInput == 'y':
        code()
        count += 1
    elif userInput == 'n':
        print('Rolls made: ', count)
        break
    else:
        print('Invalid input!')
        break