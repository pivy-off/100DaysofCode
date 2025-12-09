import random
print("Welcome to 'who pays the bill'")
friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
index = random.randint(0, len(friends))
#you can print an element from a list by adding its index to the print
 #function. E.g: print(list[index])
#print(friends[index])
print(random.choice(friends))
#if index == 0:
#    print("Alice")
#elif index == 1:
#    print("Bob")
#elif index == 2:
#   print("Charlie")
#elif index == 3:
#    print("David")
#elif index == 4:
#    print("Emanuel")
