print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
print("You're at a cross road. Where do you want to go?")

Direction = input("Type 'left' or 'right'")
if Direction == "left":
    print("You've come at a lake. There's an island in the middle of the lake.")
    wait_or_swim = input("Type 'wait' to wait for a boat; Type swim to swim accross\n").lower()
    if wait_or_swim== "wait":
        print("You arrived at a house and there are three doors; one red, one yellow and one blue.")
        Color = input("Which color do you choose?")
        if Color == "red":
            print("You're dead")
        elif Color == "yellow":
            print("Congrats you win!")
        elif Color == "blue":
            print("You're dead")
        else:
            print("Sorry, you didn't choose one of these colors.")
    elif wait_or_swim == "swim":
        print("Game over, you got eaten by a crocodile")
    else:
        print("I don't get it")
elif Direction == "right":
    print("Game over, you lost")
else:
    print("Don't get it, try again.")
