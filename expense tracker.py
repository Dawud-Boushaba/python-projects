def validinput(prompt):
    while True:
        value = input(prompt)
        if value.strip() == "":
            print ("please enter a valid field ")
            continue
        try:
            num = float(value)
        except ValueError:
            print ("Thats not a valid answer ")
            continue
        if num <= 0:
            print ("Invalid answer try agian ")
            continue
        return num
    
budget = validinput("Enter your monthly budget: ")
expenses = validinput("Enter your monthly expenses: ")


while expenses > budget:
        print ("Your expenses cant be greater than your budget")
        expenses = validinput("Enter your monthly expenses again: ")

        
goal = validinput("Enter your savings goal: ")
monthlysaving = budget - expenses
goalmonths = goal/monthlysaving
goalmonths = round(goalmonths, 2)



if (expenses/budget) > .5:
    print ("you need to cut back on your spending")
elif (expenses/budget) < .5:
    print ("your managing your budget well")


print (f"it will take you {goalmonths} months to reach your saving goal assuming your saving what you dont spend")
