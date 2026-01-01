from random import randint
print("roll the dice? (Y/N): ")
y=input().lower()

a=randint(1,10)
b=randint(1,10)


if y=="y":
    print(f'({a},{b})')
elif y=="n":
    print("Thanks for playing!")
else:
    print("noki adik mone..")





















# import random 
# choice = input("Roll the dice (Y/N)?: ").lower()
# # print(repr(choice))  => pints what user gives as input.
# die1 = random.randint(1,8)
# die2 = random.randint(1,8)

# while True:
# # if choice in ['yes','y']:  => this is an alternative way of giving the condition
#     if choice == 'yes' or choice == 'y':
#         print((die1, die2))
#         break
#     elif choice in ['no', 'n']:
#         print("Ok bye...")
        
#     else:
#         print("invalid")
#         break