"""
THE APP (Day 1 MVP):
Personal finance tracker that logs expenses with amount, category, and description.
Uses functions to add, view, and analyze spending data.

Key idea:
- Each expense is a dictionary: {'amount': 45.50, 'category': 'Groceries', 'description': '...'}
- All expenses are stored in a list: [expense1, expense2, expense3]
"""

# ---------------------------------------------
# Day 1: Core data structure
# A list that will hold multiple expense dictionaries
expenses = []


# ---------------------------------------------
# Function 1: Add an expense (collect user input + store as dict)
def add_expense():
    # Get user input (amount is converted to float so we can do math later)
    amount = float(input("amount:\n"))
    category = input("category:\n")
    description = input("description:\n")

    # Create one expense record as a dictionary
    # Using consistent keys: 'amount', 'category', 'description'
    expense = {
        'amount': amount,
        'category': category,
        'description': description
    }

    # Store the expense dictionary inside the main expenses list
    expenses.append(expense)

    # Quick confirmation: print the fields of the expense just added
    for key, value in expense.items():
        print(f"{key} : {value}")


# ---------------------------------------------
# Temporary input loop (Day 1 testing)
# Adds 4 expenses total (0,1,2,3). Later this will become a menu loop.
i = 0
while i <= 3:
    add_expense()
    i = i + 1


# ---------------------------------------------
# Function 2: View expenses (Day 1 MVP: print amounts + return list of amounts)
def view_expenses():
    # Collect amounts into a separate list (useful for testing sums later)
    expense_amount_only = []

    # enumerate gives (index, expense_dict) so we can label outputs
    for j, each_expense in enumerate(expenses):
        # Print index and the amount for each expense
        print(f"{j} : {each_expense['amount']}")

        # Store the amount in a list so we can use it for calculations if needed
        expense_amount_only.append(each_expense['amount'])

    # Return the list of amounts (MVP step for Day 1)
    return expense_amount_only


# Call view_expenses() and print the returned list of amounts
expense_final_list = view_expenses()
print(expense_final_list)


# ---------------------------------------------
# Function 3: View summary (Day 1 MVP: group spending by category)
def view_summary():
    # Dictionary to accumulate totals per category
    # Example output shape: {'Groceries': 120.50, 'Education': 30.00}
    category_dict = {}

    # Loop through all stored expenses
    for each_expense in expenses:
        amount = each_expense['amount']
        category = each_expense['category']

        # Accumulate totals per category
        # If category not present, start from 0, then add amount
        category_dict[category] = category_dict.get(category, 0) + amount

    # Print category totals with 2 decimal places
    for category, value in category_dict.items():
        print(f"{category}:{value:.2f}")
#load

# Call summary function (Day 1 test)
view_summary()


# ---------------------------------------------
# Next steps (later days / TODO):
# - Add total spending (sum of all amounts)
# - Add currency formatting with $ symbol
# - Replace the temporary while loop with a menu-driven while True loop:
#   1) Add expense
#   2) View expenses
#   3) View summary
#   4) Exit
