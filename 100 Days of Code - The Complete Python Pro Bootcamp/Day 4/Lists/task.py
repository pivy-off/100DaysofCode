#states_of_america = ["Delaware", "Penn", "New Jersey", "Washington"]
#print(states_of_america[2])
#states_of_america.append("New York")
#print(states_of_america)
import random

my_list = [1, 4, 5, 2, 7]
random_index = random.randint(0, len(my_list) - 1)
random_element = my_list[random_index]
print(random_element)