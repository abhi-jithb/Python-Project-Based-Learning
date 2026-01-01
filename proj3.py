#rock, paper, scissors
import random
emojis = {'r': 'rock', 'p': 'paper', 's':'scissors'}    #Dictionary: key:value pair  (mapping happens here). we can map anything not just string.
choices = ('r', 'p', 's')                               #instead of list we used tuple here ie. => ()

while True:
    user_choice = input('rock, Paper, Scissors? (r/p/s): ').lower()
    if user_choice not in choices:
        print('Invalid Input!!!')
        continue
    computer_choice = random.choice(choices)
    print(f'You chose {emojis[user_choice]}')
    print(f'Computer chose {emojis[computer_choice]}')

    if user_choice == computer_choice:
        print('Tie')
    elif((user_choice == 'r' and computer_choice == 's') or (user_choice == 'p' and computer_choice == 'r') or (user_choice == 's' and computer_choice == 'p')):
        print('You Won!!!')
    else:
        print('you Lose!!')

    should_continue = input('Continue? (y/n): ').lower()
    if should_continue == 'n':
        break
