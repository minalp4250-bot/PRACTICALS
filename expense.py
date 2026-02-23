income=float(input("Enter income amount: "))
expense=float(input("Enter expence amount: "))
file=open("finance.txt" , "a")
file.write(str(income) + ","+ str(expense) + "\n")
file.close()
total_income=0
total_expense=0
file=open("finance.txt" , "r")
for line in file:
    data=line.strip(",").split(",")
    total_income +=float(data[0])
    total_expense +=float(data[1])
file.close()
balance=total_income - total_expense
print("\nFinancial Summary")
print("Total Income  :", total_income)
print("Total Expense :", total_expense)
print("Balance       :", balance)