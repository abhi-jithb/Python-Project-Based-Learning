import random
number_to_guess = random.randint(1,100)
while True:
    try:
        guess = int(input('Guesss the number between 1 and 100: '))
        if guess == number_to_guess:
            print('congratulations!! It corrrect')
            break
        elif guess > number_to_guess:
            print('Too high!!')
        else:
            print('Too Low!!')
    except ValueError:
        print('Invalid Input!!!')