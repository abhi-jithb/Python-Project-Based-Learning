#Refactoring: Applying the DRY Principle

#Refactoring: Chaning the structure of the code without chaning its functionality. (for making the code efficient)
#Modularization: A common Refactoring technique. Breaking down a large program into smaller reusable parts called modules or functions.


#Using the rock, paper, scissors Program to show what is refactoring.


import random
emojis = {'r': 'rock', 'p': 'paper', 's':'scissors'}    
choices = ('r', 'p', 's')

def get_user_choice():
    while True:
        user_choice = input('rock, Paper, Scissors? (r/p/s): ').lower()
        if user_choice in choices:
            return user_choice
        else:
            print('Invalid choice!!!')

def display_choice(user_choice, computer_choice):
    print(f'You chose {emojis[user_choice]}')
    print(f'Computer chose {emojis[computer_choice]}')

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        print('Tie')
    elif((user_choice == 'r' and computer_choice == 's') or (user_choice == 'p' and computer_choice == 'r') or (user_choice == 's' and computer_choice == 'p')):
        print('You Won!!!')
    else:
        print('you Lose!!')

def play_game():
    while True:
        user_choice = get_user_choice()
        computer_choice = random.choice(choices)

        display_choice(user_choice, computer_choice)

        determine_winner(user_choice, computer_choice)

        should_continue = input('Continue? (y/n): ').lower()
        if should_continue == 'n':
            break


play_game()