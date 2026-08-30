
expenses=[]
print("="*45)
print("          STUDENT EXPENSE TRACKER   ")
print("="*45)

while True:
    name = str(input("enter your name :"))
    
    print("""
          1. add your expense
          2. view all expenses
          3. search an expense by category
          4. category wise spending
          5. highest expense
          6. lowest expense
          7. delete expense
          8. view budget summary
          9. exit   """)
    choice = input("enter your choice here:")
    
    if choice == "1":
        # daily expenses
        print(" Add your expenses ")
        expense_title = input("Expense title: ")
        amount = float(input("Amount:"))
        category = input("category: eg:(food,travel,education,shopping,health,other)")
        description = input("description:")
        expense_dict = {"id": len(expenses)+1, "expense_title": expense_title, "category": category, "amount": amount, "description": description}
        expenses.append(expense_dict)
        print(" expense added successfully ")
        
    elif choice == "2":
        # view all expense
        print("view all expenses")
        for exp in expenses:
            print(exp)
        
    elif choice == "3":
        # search an expense by category
        print("  search an expense by category  ")
        search_category = input("enter your category to search:")
        found = False
        for expense in expenses:
            if expense["category"].lower() == search_category.lower():
                print("\nexpense found ")
                print("id:", expense["id"])
                print("expense_title:", expense["expense_title"])
                print("amount:", expense["amount"])
                print("category:", expense["category"])
                print("description:", expense["description"])
                found = True
        if not found: 
            print("NO expenses found in this category")
    
    elif choice == "4":
        # view expense only for the selected category
        print("view expense for selected category")
        selected_category = input("select your category :")
        category_amount = 0
        for abc in expenses:
            if abc["category"].lower() == selected_category.lower():
                category_amount = category_amount + abc["amount"]
        print("category amount is :", category_amount)
    elif choice=="5":
        # view highest expense
        print("view highest expense")
        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            highest_expense = max(expenses, key=lambda x: x["amount"])
            print("Highest expense:")
            print("id:", highest_expense["id"])
            print("expense_title:", highest_expense["expense_title"])
            print("amount:", highest_expense["amount"])
            print("category:", highest_expense["category"])
            print("description:", highest_expense["description"])
    elif choice =="6":
        # view lowest expense
        print("view lowest expense")
        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            lowest_expense = min(expenses, key=lambda x: x["amount"])
            print("Lowest expense:",lowest_expense)
            
    elif choice == "7":
        # delete an expense 
        delete_id = int(input("enter your expense id to delete:"))
        found = False
        for cde in expenses:
            if cde["id"] == delete_id:
                expenses.remove(cde)
                found = True
                print("expense deleted successfully")
        if not found:
            print("expense id not found")
    
    elif choice == "8":
        # view budget summary
        total_expenses = 0
        for i in range(len(expenses)):
            total_expenses += expenses[i]["amount"]
        
        print("Total expenses:", total_expenses)
        monthly_budget = float(input("enter your monthly budget here :"))
        remaining_budget = monthly_budget - total_expenses
        print("remaining budget:", remaining_budget)
    elif choice == "9":
        print("Thank you for using the Student Expense Tracker.")
        break
    else:
        print("invalid choice ,please select from 1 to 9")