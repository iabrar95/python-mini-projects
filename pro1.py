budget = float(input("Enter your daily budget:"))

expenses = []
user_expense = input("Enter your expense:")
total = 0
if(user_expense != "done"):
    while(user_expense != "done"):
        expenses.append(float(user_expense))
        user_expense = input("Enter your expense:")
    total = sum(expenses)    

print("Summary")
if(len(expenses) > 0):
    print("total amount spent:", total)
    print("number of expense entered:", len(expenses) )
    print("Avg:", total/len(expenses) )
    print("Max:", max(expenses))
    if(budget >= total):
        print("money left", budget - total)
    else:
        print("you are in debt", budget - total)
else:
    print("there is nothing to show")
    

      

