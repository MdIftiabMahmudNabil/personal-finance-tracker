"""
Sample data generator for Personal Finance Tracker
Run this script to populate the database with realistic sample transactions
"""

from datetime import datetime, timedelta
from transactions import add_transaction
from database import initialize_database

# Initialize database first
initialize_database()

print("\n" + "="*70)
print("Adding sample transactions to demonstrate the application...")
print("="*70 + "\n")

# Sample income transactions for January 2026
incomes = [
    (1, 5000.00, "Monthly Salary - January", "2026-01-01"),
    (2, 1200.00, "Freelance Web Design Project", "2026-01-05"),
    (2, 800.00, "Freelance Logo Design", "2026-01-10"),
    (3, 150.00, "Stock Dividends", "2026-01-08"),
]

# Sample expense transactions for January 2026
expenses = [
    # Food
    (5, 67.50, "Grocery shopping - Weekly", "2026-01-02"),
    (5, 45.80, "Restaurant dinner with friends", "2026-01-03"),
    (5, 12.50, "Coffee and breakfast", "2026-01-04"),
    (5, 72.30, "Grocery shopping - Weekly", "2026-01-06"),
    (5, 38.90, "Pizza delivery", "2026-01-07"),
    (5, 15.75, "Lunch at work", "2026-01-09"),
    (5, 68.20, "Grocery shopping - Weekly", "2026-01-11"),
    (5, 52.40, "Restaurant brunch", "2026-01-12"),
    
    # Transportation
    (6, 55.00, "Gas station - Full tank", "2026-01-02"),
    (6, 18.00, "Parking downtown", "2026-01-05"),
    (6, 52.00, "Gas station - Full tank", "2026-01-09"),
    (6, 25.00, "Car wash", "2026-01-11"),
    (6, 8.50, "Bus tickets", "2026-01-13"),
    
    # Entertainment
    (7, 32.00, "Movie tickets - 2 persons", "2026-01-04"),
    (7, 65.00, "Concert tickets", "2026-01-08"),
    (7, 24.50, "Streaming service subscription", "2026-01-01"),
    (7, 45.00, "Video game purchase", "2026-01-12"),
    
    # Shopping
    (8, 125.00, "New running shoes", "2026-01-03"),
    (8, 89.90, "Winter jacket", "2026-01-06"),
    (8, 45.50, "Books from bookstore", "2026-01-10"),
    (8, 38.00, "Phone accessories", "2026-01-13"),
    
    # Bills
    (9, 185.00, "Electricity bill - December", "2026-01-01"),
    (9, 65.00, "Internet service - Monthly", "2026-01-01"),
    (9, 45.00, "Mobile phone plan", "2026-01-01"),
    (9, 1200.00, "Rent - January", "2026-01-01"),
    
    # Healthcare
    (10, 85.00, "Pharmacy - Prescription medicines", "2026-01-05"),
    (10, 120.00, "Dentist checkup", "2026-01-09"),
    
    # Education
    (11, 199.00, "Online programming course", "2026-01-07"),
    (11, 45.00, "Technical books", "2026-01-11"),
]

# Add income transactions
print("Adding INCOME transactions...")
print("-" * 70)
income_count = 0
for category_id, amount, description, date in incomes:
    result = add_transaction(category_id, amount, description, date)
    if result:
        income_count += 1
        print(f"  [{income_count}] ${amount:,.2f} - {description}")

# Add expense transactions
print("\n" + "="*70)
print("Adding EXPENSE transactions...")
print("-" * 70)
expense_count = 0
for category_id, amount, description, date in expenses:
    result = add_transaction(category_id, amount, description, date)
    if result:
        expense_count += 1

print("\n" + "="*70)
print("SAMPLE DATA GENERATION COMPLETE!")
print("="*70)
print(f"Income transactions added:  {income_count}")
print(f"Expense transactions added: {expense_count}")
print(f"Total transactions:         {income_count + expense_count}")
print("="*70)

# Calculate totals
total_income = sum(amount for _, amount, _, _ in incomes)
total_expenses = sum(amount for _, amount, _, _ in expenses)
net_savings = total_income - total_expenses
savings_rate = (net_savings / total_income * 100) if total_income > 0 else 0

print(f"\nFinancial Summary:")
print(f"  Total Income:    ${total_income:,.2f}")
print(f"  Total Expenses:  ${total_expenses:,.2f}")
print(f"  Net Savings:     ${net_savings:,.2f}")
print(f"  Savings Rate:    {savings_rate:.1f}%")
print("\nYou can now run 'python main.py' to explore the application!")
print("="*70 + "\n")
