# its an expense tracker app that allows users to track their expenses and manage their budget. The app provides features such as adding expenses, viewing expense history, setting budget limits, and generating reports. Users can categorize their expenses, set reminders for bill payments, and analyze their spending patterns over time. The app aims to help users make informed financial decisions and achieve their financial goals.
expenseList  = []
print(" Welcome to the Expense Tracker App!")

while True:
    print("menu options:")
    print("1. Add Expense")
    print("2. View Expense History")
    print("3. View Total Spent")
    print("4. Exit app ")
    choice = int(input("Enter your choice (1-4): "))
    if (choice == 1):
        date = input("enter the date ")
        category = input("enter the category ")
        description = input("enter the description ")
        amount = float(input("enter the amount "))
        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }
        expenseList.append(expense)
        print("\n Expense added successfully!")
    elif (choice == 2):
        if (len(expenseList) == 0):
            print("\n No expenses recorded yet.")
        else:
            print("=====this is your whole expense====")
            count = 1
            for eachexpenses in expenseList:
                print(f"{count}. Date: {eachexpenses['date']}, Category: {eachexpenses['category']}, Description: {eachexpenses['description']}, Amount: ${eachexpenses['amount']:.2f}")
                count += 1
    elif (choice == 3):
        totalspent = 0
        for eachexpenses in expenseList:
            totalspent += eachexpenses['amount']
        print(f"Total Spent: ${totalspent:.2f}")
    elif (choice == 4):
        print("Thank you for using Expense Tracker App!")
        break
    else:
        print("Invalid choice. Please try again.")

