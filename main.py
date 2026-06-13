#project name -> Expense tracker
expenseslist = [] #list of all expenses in form of dictionary
print("welcome to expense tracker")

while True:
    print("====Menu===")
    print("1. Add Expense")
    print("2. view all expenses")
    print("3. view total cost")
    print("4. Exit")

    choice = int(input("please enter your choice"))

    if(choice==1):
        date = input("enter your date")
        category = input("enter your category(fodd, travel, books etc)")
        description = input("add details")
        amount = float(input("Enter the amount"))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount,
        }

        expenseslist.append(expense)
        print(" \n Expense is added successfully")

#2. VIEW ALL EXPENSES

    elif(choice==2):
        if(len(expenseslist) == 0):
            print("No expenses added")
        else:
            print("Here are all your expenses")
            count = 1
            for eachcost in expenseslist:
                print(f"cost number {count} -> {eachcost["date"]}, {eachcost["category"]}, {eachcost["description"]}, {eachcost["amount"]} ")
                count = count+1

#3. VIEW TOTAL SPENDING
    elif(choice == 3):
        total = 0
        for eachcost in expenseslist:
            total = total + eachcost["amount"]
        print("\n total cost = ", total)

#4. Exit
    elif(choice == 4):
        print("thanks for using our system")
        break
    else:
        print("INVALID CHOICE. TRY AGAIN")


