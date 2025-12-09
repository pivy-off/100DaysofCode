print("Welcome to the Tip Calculator")
Bill = int(input("What is your bill?"))
tip = int(input("How much tip would you like to give? 10, 12, 15?"))
Split = int(input("How many people to split the bill?"))

total_with_tip = (Bill * (int(1)+tip/int(100)))
Total_cost_per_person = round((total_with_tip / Split), 2)

print("each person should pay $" + str(Total_cost_per_person))