expenses = []

def add_expense(description, amount):
    expenses.append({"description": description, "amount":amount})
    print(f"Added: {description} -${amount:.2f}")

def show_total():
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total spent: ${total:.2f}")

def show_all():
        print("\nAll expenses:")
        for expense in expenses:
            print(f" {expense['description']}: ${expense['amount']:.2f}")

add_expense("Coffee", 3.50)
add_expense("Lunch", 12.00)
add_expense("Transport", 5.00)

show_all()
show_total()