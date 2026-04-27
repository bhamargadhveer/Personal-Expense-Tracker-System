# function for add expenses
def add_expense():
    try:
        date = input("Enter date: ")
        category = input("Enter Category (Food, Travel, Shopping, etc.): ")
        amount = input("Enter amount: ")
        with open("expenses.csv", "a") as file:
            expense = f"{date} | {category} | {amount}\n"
            file.write(expense)
    except Exception as e:
        print(e)

# function for view expenses
def view_expenses():
    try:
        with open("expenses.csv", "r") as file:
            return file.read()
    except FileNotFoundError as e:
        print("No Expense Found!")
        return []
    except Exception as e:
        print(e)
        return []

# function for total expenses 
def total_expenses():
    try:
       with open("expenses.csv", "r") as file:
            totalAmount = []
            for line in file.readlines():
                words = line.strip().split(" | ")
                totalAmount.append((float(words[2])))
            return round(sum(totalAmount), 2)
    except Exception as e:
        print(e)


# function for search by category
def search_by_category():
    uSearch = input("Search by Category: ")
    result = []
    with open("expenses.csv", "r") as file:
        for line in file.readlines():
            words = line.strip().split(" | ")
            if words[1].lower() == uSearch.lower():
               result.append(words)
    return result


menu = [
    "Add Expense",
    "View Expenses",
    "Total Expense",
    "Search by Category",
    "Exit"
    ]

while True:
    print("======= Menu =======")
    for i, m in enumerate(menu, start=1):
        print(f"{i}. {m}")

    uSelection = int(input("Enter your selection (1-5): ")) - 1

    if uSelection == 0:
        print("==== Add Expenses ====")
        add_expense()

    elif uSelection == 1:
        print("==== View Expenses ====")
        view = view_expenses()
        print(view)

    elif uSelection == 2:
        print("==== Total Expenses ====")
        total = total_expenses()
        print("Total Expenses: ",total)

    elif uSelection == 3:
        print("==== Search by Category ====")
        searched = search_by_category()
        print(searched)

    elif uSelection == 4:
        print("Exiting... 😑")
        break
    else: 
        print("Invalid Selection, Try Again!")