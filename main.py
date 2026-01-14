"""
Personal Finance Tracker - Main CLI Interface
A command-line application to track income, expenses, budgets, and financial trends
"""

import sys
from datetime import datetime
from database import (
    initialize_database, 
    get_all_categories, 
    add_category,
    update_budget_limit
)
from transactions import (
    add_transaction,
    get_all_transactions,
    get_recent_transactions,
    delete_transaction,
    display_transactions
)
from reports import (
    get_monthly_summary,
    get_spending_by_category,
    get_top_expenses,
    get_budget_alerts,
    display_monthly_summary,
    display_category_breakdown,
    display_budget_alerts
)
from visualizations import (
    plot_spending_by_category,
    plot_expense_distribution,
    plot_income_vs_expenses,
    plot_budget_comparison,
    plot_savings_rate_trend,
    create_all_visualizations
)


def clear_screen():
    """Clear the terminal screen"""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """Print application header"""
    print("\n" + "="*70)
    print("PERSONAL FINANCE TRACKER".center(70))
    print("="*70)


def print_menu():
    """Display main menu"""
    print("\nMAIN MENU")
    print("-" * 70)
    print("  [1] Add Transaction")
    print("  [2] View Transactions")
    print("  [3] Delete Transaction")
    print("  [4] View Monthly Summary")
    print("  [5] View Category Breakdown")
    print("  [6] Check Budget Alerts")
    print("  [7] Manage Categories")
    print("  [8] Set/Update Budget Limits")
    print("  [9] Generate Visualizations")
    print("  [0] Exit")
    print("-" * 70)


def get_user_input(prompt, input_type=str, required=True, default=None):
    """
    Get validated user input
    
    Args:
        prompt: Input prompt to display
        input_type: Expected type (str, int, float)
        required: Whether input is required
        default: Default value if not required
    
    Returns:
        Validated input value
    """
    while True:
        try:
            user_input = input(prompt).strip()
            
            if not user_input:
                if not required:
                    return default
                else:
                    print("Error: This field is required. Please try again.")
                    continue
            
            if input_type == int:
                return int(user_input)
            elif input_type == float:
                value = float(user_input)
                if value < 0:
                    print("Error: Value must be positive. Please try again.")
                    continue
                return value
            else:
                return user_input
        
        except ValueError:
            print(f"Error: Invalid input. Please enter a valid {input_type.__name__}.")


def add_transaction_menu():
    """Menu for adding a new transaction"""
    clear_screen()
    print_header()
    print("\nADD NEW TRANSACTION\n")
    
    # Choose transaction type
    print("Select transaction type:")
    print("  [1] Income")
    print("  [2] Expense")
    
    trans_type = get_user_input("\nEnter choice (1-2): ", int)
    
    if trans_type == 1:
        category_type = 'income'
    elif trans_type == 2:
        category_type = 'expense'
    else:
        print("Error: Invalid choice.")
        input("\nPress Enter to continue...")
        return
    
    # Display categories
    categories = get_all_categories(category_type)
    
    print(f"\n{category_type.upper()} CATEGORIES:")
    print("-" * 50)
    for cat in categories:
        if category_type == 'expense' and cat['budget_limit'] > 0:
            print(f"  [{cat['category_id']}] {cat['category_name']} (Budget: ${cat['budget_limit']:.2f})")
        else:
            print(f"  [{cat['category_id']}] {cat['category_name']}")
    
    # Get transaction details
    print()
    category_id = get_user_input("Enter category ID: ", int)
    
    # Verify category exists and is correct type
    category = next((cat for cat in categories if cat['category_id'] == category_id), None)
    if not category:
        print("Error: Invalid category ID.")
        input("\nPress Enter to continue...")
        return
    
    amount = get_user_input("Enter amount: $", float)
    description = get_user_input("Enter description (optional): ", str, required=False, default="")
    
    # Date input
    print("\nEnter date (YYYY-MM-DD) or press Enter for today:")
    date_input = input("Date: ").strip()
    date = date_input if date_input else None
    
    # Add transaction
    print("\n" + "-"*50)
    result = add_transaction(category_id, amount, description, date)
    
    if result:
        print("\nTransaction added successfully!")
        
        # Check budget if expense
        if category_type == 'expense':
            alerts = get_budget_alerts()
            if alerts['critical'] or alerts['warnings']:
                print("\nBudget Alert:")
                display_budget_alerts(alerts)
    
    input("\nPress Enter to continue...")


def view_transactions_menu():
    """Menu for viewing transactions"""
    clear_screen()
    print_header()
    print("\nVIEW TRANSACTIONS\n")
    
    print("Select view option:")
    print("  [1] Recent transactions (last 30 days)")
    print("  [2] All transactions")
    print("  [3] Filter by type (income/expense)")
    print("  [4] Filter by date range")
    
    choice = get_user_input("\nEnter choice (1-4): ", int)
    
    transactions = []
    
    if choice == 1:
        transactions = get_recent_transactions(30)
    elif choice == 2:
        transactions = get_all_transactions()
    elif choice == 3:
        print("\nSelect type:")
        print("  [1] Income")
        print("  [2] Expense")
        type_choice = get_user_input("Enter choice (1-2): ", int)
        
        if type_choice == 1:
            transactions = get_all_transactions(category_type='income')
        elif type_choice == 2:
            transactions = get_all_transactions(category_type='expense')
        else:
            print("Error: Invalid choice.")
    elif choice == 4:
        start_date = get_user_input("Enter start date (YYYY-MM-DD): ", str)
        end_date = get_user_input("Enter end date (YYYY-MM-DD): ", str)
        transactions = get_all_transactions(start_date=start_date, end_date=end_date)
    else:
        print("Error: Invalid choice.")
    
    if transactions:
        display_transactions(transactions)
    
    input("\nPress Enter to continue...")


def delete_transaction_menu():
    """Menu for deleting a transaction"""
    clear_screen()
    print_header()
    print("\nDELETE TRANSACTION\n")
    
    # Show recent transactions
    print("Recent transactions:")
    transactions = get_recent_transactions(30)
    display_transactions(transactions[:10])  # Show only first 10
    
    transaction_id = get_user_input("\nEnter transaction ID to delete (0 to cancel): ", int)
    
    if transaction_id == 0:
        return
    
    # Confirm deletion
    confirm = get_user_input("\nAre you sure you want to delete this transaction? (yes/no): ", str)
    
    if confirm.lower() in ['yes', 'y']:
        if delete_transaction(transaction_id):
            print("\nTransaction deleted successfully!")
    else:
        print("\nDeletion cancelled.")
    
    input("\nPress Enter to continue...")


def monthly_summary_menu():
    """Menu for viewing monthly summary"""
    clear_screen()
    print_header()
    
    print("\nEnter month (press Enter for current month):")
    month_input = input("Month (1-12): ").strip()
    year_input = input("Year (YYYY): ").strip()
    
    if month_input and year_input:
        summary = get_monthly_summary(int(year_input), int(month_input))
    else:
        summary = get_monthly_summary()
    
    display_monthly_summary(summary)
    
    input("\nPress Enter to continue...")


def category_breakdown_menu():
    """Menu for viewing category breakdown"""
    clear_screen()
    print_header()
    print("\nCATEGORY BREAKDOWN\n")
    
    print("Select type:")
    print("  [1] Expenses")
    print("  [2] Income")
    
    choice = get_user_input("\nEnter choice (1-2): ", int)
    
    if choice == 1:
        category_type = 'expense'
    elif choice == 2:
        category_type = 'income'
    else:
        print("Error: Invalid choice.")
        input("\nPress Enter to continue...")
        return
    
    # Use current month by default
    start_date = datetime.now().replace(day=1).strftime('%Y-%m-%d')
    end_date = datetime.now().strftime('%Y-%m-%d')
    
    data = get_spending_by_category(start_date, end_date, category_type)
    display_category_breakdown(data, category_type)
    
    # Show top expenses if viewing expenses
    if category_type == 'expense':
        print("\nTOP 5 EXPENSES THIS MONTH:")
        print("-" * 90)
        top_expenses = get_top_expenses(5, start_date, end_date)
        for i, exp in enumerate(top_expenses, 1):
            print(f"  {i}. ${exp['amount']:,.2f} - {exp['category_name']} - {exp['description'] or 'No description'}")
        print()
    
    input("\nPress Enter to continue...")


def budget_alerts_menu():
    """Menu for checking budget alerts"""
    clear_screen()
    print_header()
    print("\nBUDGET ALERTS\n")
    
    alerts = get_budget_alerts()
    display_budget_alerts(alerts)
    
    input("\nPress Enter to continue...")


def manage_categories_menu():
    """Menu for managing categories"""
    clear_screen()
    print_header()
    print("\nMANAGE CATEGORIES\n")
    
    print("Select action:")
    print("  [1] View all categories")
    print("  [2] Add new category")
    
    choice = get_user_input("\nEnter choice (1-2): ", int)
    
    if choice == 1:
        print("\n--- INCOME CATEGORIES ---")
        for cat in get_all_categories('income'):
            print(f"  ID: {cat['category_id']} | {cat['category_name']}")
        
        print("\n--- EXPENSE CATEGORIES ---")
        for cat in get_all_categories('expense'):
            print(f"  ID: {cat['category_id']} | {cat['category_name']} | Budget: ${cat['budget_limit']:.2f}")
    
    elif choice == 2:
        print("\nSelect category type:")
        print("  [1] Income")
        print("  [2] Expense")
        
        type_choice = get_user_input("Enter choice (1-2): ", int)
        
        if type_choice == 1:
            cat_type = 'income'
        elif type_choice == 2:
            cat_type = 'expense'
        else:
            print("Error: Invalid choice.")
            input("\nPress Enter to continue...")
            return
        
        name = get_user_input("Enter category name: ", str)
        
        if cat_type == 'expense':
            budget = get_user_input("Enter monthly budget limit (0 for no limit): $", float)
        else:
            budget = 0.0
        
        result = add_category(name, cat_type, budget)
        
        if result:
            print(f"\nCategory '{name}' added successfully!")
    
    else:
        print("Error: Invalid choice.")
    
    input("\nPress Enter to continue...")


def budget_limits_menu():
    """Menu for setting/updating budget limits"""
    clear_screen()
    print_header()
    print("\nSET/UPDATE BUDGET LIMITS\n")
    
    # Show expense categories
    categories = get_all_categories('expense')
    print("EXPENSE CATEGORIES:")
    print("-" * 60)
    for cat in categories:
        print(f"  [{cat['category_id']}] {cat['category_name']:<20} Budget: ${cat['budget_limit']:,.2f}")
    
    print()
    category_id = get_user_input("Enter category ID to update (0 to cancel): ", int)
    
    if category_id == 0:
        return
    
    # Verify category exists
    category = next((cat for cat in categories if cat['category_id'] == category_id), None)
    if not category:
        print("Error: Invalid category ID.")
        input("\nPress Enter to continue...")
        return
    
    print(f"\nCurrent budget for '{category['category_name']}': ${category['budget_limit']:.2f}")
    new_limit = get_user_input("Enter new budget limit: $", float)
    
    if update_budget_limit(category_id, new_limit):
        print(f"\nBudget updated successfully!")
        print(f"   Category: {category['category_name']}")
        print(f"   New Budget: ${new_limit:.2f}")
    
    input("\nPress Enter to continue...")


def visualizations_menu():
    """Menu for generating visualizations"""
    clear_screen()
    print_header()
    print("\nGENERATE VISUALIZATIONS\n")
    
    print("Select visualization:")
    print("  [1] Spending by Category (Bar Chart)")
    print("  [2] Expense Distribution (Pie Chart)")
    print("  [3] Income vs Expenses Trend (Line Chart)")
    print("  [4] Budget Comparison (Bar Chart)")
    print("  [5] Savings Rate Trend (Line Chart)")
    print("  [6] Generate All Charts")
    
    choice = get_user_input("\nEnter choice (1-6): ", int)
    
    # Get current month dates
    start_date = datetime.now().replace(day=1).strftime('%Y-%m-%d')
    end_date = datetime.now().strftime('%Y-%m-%d')
    
    try:
        if choice == 1:
            print("\nGenerating chart...")
            plot_spending_by_category(start_date, end_date)
        elif choice == 2:
            print("\nGenerating chart...")
            plot_expense_distribution(start_date, end_date)
        elif choice == 3:
            months = get_user_input("\nEnter number of months to display (default 6): ", int, required=False, default=6)
            print("\nGenerating chart...")
            plot_income_vs_expenses(months)
        elif choice == 4:
            print("\nGenerating chart...")
            plot_budget_comparison(start_date, end_date)
        elif choice == 5:
            months = get_user_input("\nEnter number of months to display (default 6): ", int, required=False, default=6)
            print("\nGenerating chart...")
            plot_savings_rate_trend(months)
        elif choice == 6:
            months = get_user_input("\nEnter number of months for trends (default 6): ", int, required=False, default=6)
            create_all_visualizations('charts', months)
        else:
            print("Error: Invalid choice.")
    
    except Exception as e:
        print(f"\nError generating visualization: {e}")
        print("   Make sure matplotlib is installed: pip install matplotlib")
    
    input("\nPress Enter to continue...")


def main():
    """Main application loop"""
    # Initialize database on first run
    try:
        initialize_database()
    except Exception as e:
        print(f"Error initializing database: {e}")
        sys.exit(1)
    
    # Main loop
    while True:
        clear_screen()
        print_header()
        print_menu()
        
        try:
            choice = get_user_input("\nEnter your choice (0-9): ", int)
            
            if choice == 0:
                print("\nThank you for using Personal Finance Tracker!")
                print("Stay on top of your finances!\n")
                sys.exit(0)
            elif choice == 1:
                add_transaction_menu()
            elif choice == 2:
                view_transactions_menu()
            elif choice == 3:
                delete_transaction_menu()
            elif choice == 4:
                monthly_summary_menu()
            elif choice == 5:
                category_breakdown_menu()
            elif choice == 6:
                budget_alerts_menu()
            elif choice == 7:
                manage_categories_menu()
            elif choice == 8:
                budget_limits_menu()
            elif choice == 9:
                visualizations_menu()
            else:
                print("\nError: Invalid choice. Please select 0-9.")
                input("\nPress Enter to continue...")
        
        except KeyboardInterrupt:
            print("\n\nExiting... Stay on top of your finances!\n")
            sys.exit(0)
        except Exception as e:
            print(f"\nError: An error occurred: {e}")
            input("\nPress Enter to continue...")


if __name__ == '__main__':
    main()
