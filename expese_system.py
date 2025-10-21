import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt
import pandas as pd

FILENAME = "expenses.csv"

# 1. Create CSV file 
def create_csv():
    if not os.path.exists(FILENAME):
        with open(FILENAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Amount", "Category", "Description"])  # header
        print("✅ CSV file created.")

# 2. Add an expense
def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food, Travel, etc.): ")
    description = input("Enter description: ")

    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, amount, category, description])
    print("✅ Expense added successfully!")

# 3. View expenses in clean table format
def view_expenses():
    if os.path.exists(FILENAME):
        df = pd.read_csv(FILENAME)
        if df.empty:
            print("No expenses recorded yet.")
        else:
            print("\n📊 Your Expenses:")
            print(df.to_string(index=False))
    else:
        print("CSV file not found!")

# 4. Display matplotlib bar chart of spending by category
def bar_chart():
    df = pd.read_csv(FILENAME)
    if df.empty:
        print("No expenses to display.")
        return
    category_sum = df.groupby("Category")["Amount"].sum()
    category_sum.plot(kind="bar", title="Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Spending")
    plt.show()

# 5. Display matplotlib pie chart of spending distribution
def pie_chart():
    df = pd.read_csv(FILENAME)
    if df.empty:
        print("No expenses to display.")
        return
    category_sum = df.groupby("Category")["Amount"].sum()
    category_sum.plot(kind="pie", autopct="%1.1f%%", title="Spending Distribution")
    plt.ylabel("")  # remove y-label
    plt.show()

# 6. Menu System
def menu():
    create_csv()
    while True:
        print("\n===== Expense Tracker Menu =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Bar Chart")
        print("4. Show Pie Chart")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            bar_chart()
        elif choice == "4":
            pie_chart()
        elif choice == "5":
            print("Goodbye 👋")
            break
        else:
            print("❌ Invalid choice. Try again.")

# Run Program
if __name__ == "__main__":
    menu()
