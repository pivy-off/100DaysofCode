import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''


choice = int(input("What do you choose? Type 0 for rock, 1 for paper or 2 for scissors: "))

if choice == 0:
    print(rock)
elif choice == 1:
    print(paper)
elif choice == 2:
    print(scissors)
else:
    print("Invalid Choice")
rock_paper_or_scissors = [rock, paper, scissors]
random.shuffle = random.randint(0, len(rock_paper_or_scissors)-1)
print("The computer chose")
print(rock_paper_or_scissors[random.shuffle])

#RULES
if choice == random.shuffle:
    print("It's a tie")
if choice == 0 and random.shuffle == 1:
    print("You lost")
if choice == 0 and random.shuffle == 2:
    print("You won")
if choice == 1 and random.shuffle == 0:
    print("You won")
if choice == 1 and random.shuffle == 2:
    print("You lost")
if choice == 2 and random.shuffle == 0:
    print("You lost")
if choice == 2 and random.shuffle == 1:
    print("You won")

