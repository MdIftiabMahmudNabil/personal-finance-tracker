# Personal Finance Tracker

A simple command-line application to help you track your income, expenses, and understand your spending habits. Perfect for students, young professionals, and anyone who wants to take control of their finances.

## What Does This Application Do?

This application helps you:
- **Track Money In**: Record your salary, freelance income, and other earnings
- **Track Money Out**: Log your daily expenses across different categories
- **Set Budgets**: Define spending limits for each category
- **View Reports**: See monthly summaries and spending breakdowns
- **Visualize Data**: Generate charts to understand your financial patterns
- **Make Better Decisions**: Get alerts when you're approaching budget limits

## Who Is This For?

- Students managing monthly allowances
- Young professionals tracking salary spending  
- Freelancers monitoring income and expenses
- Anyone wanting to build better money habits
- People learning Python and database programming

---

## Quick Start Guide

### Step 1: Install Python
Download and install Python 3.7 or higher from [python.org](https://www.python.org/downloads/)

### Step 2: Download This Project
Clone or download this repository to your computer.

### Step 3: Install Requirements
Open a terminal/command prompt in the project folder and run:
```bash
pip install matplotlib
```

### Step 4: Run the Application
```bash
python main.py
```

That's it! The application will automatically create the database and set up everything you need.

### Step 5: Try It With Sample Data (Optional)
To see the application with example transactions:
```bash
python add_sample_data.py
```

---

## Application Features

### 1. Transaction Management
- Add income from various sources (salary, freelance, investments)
- Record expenses with descriptions and dates
- View transaction history with multiple filter options
- Delete transactions if entered incorrectly
- All transactions automatically categorized

### 2. Budget Management
- Set monthly spending limits for each expense category
- Track how much you've spent vs. your budget
- Get warnings at 80% of budget
- Get alerts when budget is exceeded
- Adjust budgets anytime based on your needs

### 3. Financial Reports
- Monthly income, expenses, and savings summary
- Spending breakdown by category with percentages
- List of your top expenses
- Track spending trends over multiple months
- Calculate your savings rate automatically

### 4. Data Visualization
Generate professional charts to visualize your finances:
- Bar charts showing spending by category
- Pie charts for expense distribution
- Line graphs comparing income vs expenses over time
- Budget comparison charts
- Savings rate trends

---

## Sample Visualizations

### Monthly Spending by Category
![Spending by Category](screenshots/spending_by_category.png)

### Expense Distribution
![Expense Distribution](screenshots/expense_distribution.png)

### Income vs Expenses Over Time
![Income vs Expenses](screenshots/income_vs_expenses.png)

### Savings Rate Trend
![Savings Rate](screenshots/savings_rate_trend.png)

---

## Project Structure

```
Personal Finance Tracker/
├── database.py           # Database setup and category management
├── transactions.py       # Add, view, and delete transactions
├── reports.py           # Generate financial reports and summaries
├── visualizations.py    # Create charts and graphs
├── main.py              # Main application with menu interface
├── add_sample_data.py   # Generate sample data for testing
├── README.md            # This file
└── .gitignore          # Files to ignore in git
```

---

## How to Use

### Main Menu Options

When you run `python main.py`, you'll see this menu:

```
PERSONAL FINANCE TRACKER
======================================================================

MAIN MENU
----------------------------------------------------------------------
  [1] Add Transaction
  [2] View Transactions
  [3] Delete Transaction
  [4] View Monthly Summary
  [5] View Category Breakdown
  [6] Check Budget Alerts
  [7] Manage Categories
  [8] Set/Update Budget Limits
  [9] Generate Visualizations
  [0] Exit
```

### Adding Your First Transaction

1. Select option `[1] Add Transaction`
2. Choose transaction type:
   - `[1]` for Income
   - `[2]` for Expense
3. Select a category from the list
4. Enter the amount (just the number, e.g., 50.00)
5. Add a description (e.g., "Lunch at restaurant")
6. Enter the date or press Enter for today

Example:
```
Select transaction type:
  [1] Income
  [2] Expense

Enter choice: 2

EXPENSE CATEGORIES:
  [5] Food
  [6] Transportation
  [7] Entertainment
  [8] Shopping
  [9] Bills
  [10] Healthcare
  [11] Education
  [12] Other Expenses

Enter category ID: 5
Enter amount: $45.50
Enter description (optional): Grocery shopping
Date (YYYY-MM-DD) or press Enter for today: 

Transaction added successfully!
```

### Setting Budget Limits

1. Select option `[8] Set/Update Budget Limits`
2. Choose a category ID from the list
3. Enter your monthly budget limit for that category

Example: Set $500/month for Food category

### Viewing Reports

**Monthly Summary** (Option 4): Shows total income, total expenses, net savings, and savings rate

**Category Breakdown** (Option 5): Shows how much you spent in each category with percentages

**Budget Alerts** (Option 6): Warns you if you're approaching or exceeding your budgets

### Generating Charts

Select option `[9] Generate Visualizations` and choose:
- Individual charts to view on screen
- Option `[6]` to save all charts to a folder

---

## Database Structure

The application uses SQLite (included with Python) to store your data.

### Categories Table
Stores all income and expense categories with optional budget limits.

| Column | Type | Description |
|--------|------|-------------|
| category_id | Integer | Unique identifier |
| category_name | Text | Name (e.g., "Food", "Salary") |
| type | Text | Either "income" or "expense" |
| budget_limit | Number | Monthly budget (0 = no limit) |

### Transactions Table
Records every financial transaction you enter.

| Column | Type | Description |
|--------|------|-------------|
| transaction_id | Integer | Unique identifier |
| category_id | Integer | Links to category |
| amount | Number | Transaction amount (always positive) |
| description | Text | What the transaction was for |
| date | Date | When it occurred |

---

## Technology Used

## Technology Used

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Programming Language** | Python 3.x | Easy to learn and powerful |
| **Database** | SQLite | Lightweight, no server required |
| **Visualization** | Matplotlib | Create professional charts |
| **Interface** | Command Line | Simple and focused on functionality |

---

## Learning Opportunities

This project is excellent for learning:

### Python Programming
- Working with SQLite databases
- Creating modular, reusable functions
- Error handling and input validation
- Date and time operations
- File operations and data export
- Creating visualizations with matplotlib

### SQL Database Skills
- Creating tables with constraints
- INSERT, SELECT, UPDATE, DELETE operations
- JOIN operations between tables
- GROUP BY and aggregate functions (SUM, COUNT, AVG)
- Filtering data by date ranges
- Managing foreign key relationships

### Software Design
- Database normalization
- Separating concerns (database, business logic, visualization)
- Data integrity through constraints
- Modular application architecture
- Command-line interface design

---

## Default Categories

The application comes with these pre-configured categories:

**Income Categories:**
- Salary
- Freelance
- Investment
- Other Income

**Expense Categories:**
- Food
- Transportation
- Entertainment
- Shopping
- Bills
- Healthcare
- Education
- Other Expenses

You can add your own custom categories through the application menu.

---

## Tips for Best Results

1. **Be Consistent**: Try to record transactions daily or weekly
2. **Use Descriptions**: Add details to help remember what each transaction was for
3. **Set Realistic Budgets**: Base your budgets on actual spending patterns
4. **Review Monthly**: Check reports at the end of each month
5. **Adjust as Needed**: Update budgets based on changing circumstances
6. **Track Everything**: Even small expenses add up over time

---

## Troubleshooting

### "No module named 'matplotlib'"
**Solution**: Install matplotlib using:
```bash
pip install matplotlib
```

### Database is locked
**Solution**: Close any other instances of the application and try again

### Charts not displaying
**Solution**: 
- Ensure matplotlib is installed
- Check that you have transaction data entered
- Try generating and saving charts to a folder instead

### Wrong Python version
**Solution**: Check your Python version:
```bash
python --version
```
Must be Python 3.7 or higher. If not, download from [python.org](https://www.python.org)

---

## Example Monthly Workflow

### Week 1: Setup
1. Run the application for the first time
2. Review the default categories
3. Set realistic budget limits for your expense categories
4. Add any custom categories you need

### Daily: Record Transactions
1. Open the application
2. Add income when you receive it
3. Record expenses as they happen (or at end of day)
4. Review budget alerts

### End of Month: Review and Plan
1. View monthly summary report
2. Check category breakdown
3. Generate visualization charts
4. Identify areas to improve
5. Adjust next month's budgets if needed

---

## Sample Data

The project includes a sample data generator (`add_sample_data.py`) that creates realistic example transactions. This is useful for:
- Testing the application
- Learning how to use features
- Seeing what reports and charts look like with data

Run it with:
```bash
python add_sample_data.py
```

This creates:
- 4 income transactions ($7,150 total)
- 29 expense transactions ($2,940.75 total)
- Transactions across all categories
- Realistic descriptions and amounts

---

## Future Enhancements

Ideas for extending this project:
- Export data to CSV or Excel
- Import transactions from bank statements
- Multiple user accounts with password protection
- Web interface using Flask or Django
- Mobile app version
- Recurring transaction support
- Financial goal tracking
- Bill payment reminders
- Annual tax reporting
- Multi-currency support

---

## Contributing

This is an open learning project. Feel free to:
- Fork the repository
- Add new features
- Improve existing code
- Fix bugs
- Enhance documentation
- Share your improvements

---

## License

This project is created for educational purposes. Free to use, modify, and distribute.

---

## Support

If you encounter issues:
1. Check this README for troubleshooting tips
2. Review the code comments in each Python file
3. Test individual modules (e.g., `python database.py`)
4. Ensure all requirements are installed
5. Verify Python version is 3.7+

---

## Project Author

Created as a comprehensive learning project for:
- Understanding database design
- Practicing Python programming
- Learning data visualization
- Building practical applications

---

**Start tracking your finances today and take control of your money!**
#   p e r s o n a l - f i n a n c e - t r a c k e r  
 