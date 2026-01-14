"""
Financial reports module for Personal Finance Tracker
Generates various financial reports and analyses
"""

from datetime import datetime, timedelta
from database import get_connection, get_all_categories
from transactions import get_all_transactions


def get_monthly_summary(year=None, month=None):
    """
    Generate a monthly financial summary
    
    Args:
        year: Year (defaults to current year)
        month: Month (1-12, defaults to current month)
    
    Returns:
        Dictionary with summary statistics
    """
    if year is None:
        year = datetime.now().year
    if month is None:
        month = datetime.now().month
    
    # Calculate date range for the month
    start_date = f"{year}-{month:02d}-01"
    
    # Get last day of month
    if month == 12:
        next_month = f"{year+1}-01-01"
    else:
        next_month = f"{year}-{month+1:02d}-01"
    
    conn = get_connection()
    cursor = conn.cursor()
    
    # Get total income
    cursor.execute('''
        SELECT COALESCE(SUM(t.amount), 0) as total_income
        FROM transactions t
        JOIN categories c ON t.category_id = c.category_id
        WHERE c.type = 'income'
        AND t.date >= ? AND t.date < ?
    ''', (start_date, next_month))
    
    total_income = cursor.fetchone()[0]
    
    # Get total expenses
    cursor.execute('''
        SELECT COALESCE(SUM(t.amount), 0) as total_expenses
        FROM transactions t
        JOIN categories c ON t.category_id = c.category_id
        WHERE c.type = 'expense'
        AND t.date >= ? AND t.date < ?
    ''', (start_date, next_month))
    
    total_expenses = cursor.fetchone()[0]
    
    # Get transaction count
    cursor.execute('''
        SELECT COUNT(*) as transaction_count
        FROM transactions t
        WHERE t.date >= ? AND t.date < ?
    ''', (start_date, next_month))
    
    transaction_count = cursor.fetchone()[0]
    
    conn.close()
    
    savings = total_income - total_expenses
    savings_rate = (savings / total_income * 100) if total_income > 0 else 0
    
    return {
        'year': year,
        'month': month,
        'month_name': datetime(year, month, 1).strftime('%B'),
        'total_income': total_income,
        'total_expenses': total_expenses,
        'net_savings': savings,
        'savings_rate': savings_rate,
        'transaction_count': transaction_count
    }


def get_spending_by_category(start_date=None, end_date=None, category_type='expense'):
    """
    Get spending/income breakdown by category
    
    Args:
        start_date: Start date (YYYY-MM-DD)
        end_date: End date (YYYY-MM-DD)
        category_type: 'expense' or 'income'
    
    Returns:
        List of dictionaries with category spending/income
    """
    if end_date is None:
        end_date = datetime.now().strftime('%Y-%m-%d')
    
    if start_date is None:
        # Default to current month
        start_date = datetime.now().replace(day=1).strftime('%Y-%m-%d')
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT 
            c.category_id,
            c.category_name,
            c.budget_limit,
            COALESCE(SUM(t.amount), 0) as total_amount,
            COUNT(t.transaction_id) as transaction_count
        FROM categories c
        LEFT JOIN transactions t ON c.category_id = t.category_id 
            AND t.date >= ? AND t.date <= ?
        WHERE c.type = ?
        GROUP BY c.category_id, c.category_name, c.budget_limit
        ORDER BY total_amount DESC
    ''', (start_date, end_date, category_type))
    
    results = []
    for row in cursor.fetchall():
        data = dict(row)
        if category_type == 'expense' and data['budget_limit'] > 0:
            data['budget_used_percent'] = (data['total_amount'] / data['budget_limit']) * 100
            data['remaining_budget'] = data['budget_limit'] - data['total_amount']
        results.append(data)
    
    conn.close()
    return results


def get_top_expenses(limit=10, start_date=None, end_date=None):
    """
    Get the top N expenses by amount
    
    Args:
        limit: Number of top expenses to return
        start_date: Start date filter
        end_date: End date filter
    
    Returns:
        List of transaction dictionaries
    """
    if end_date is None:
        end_date = datetime.now().strftime('%Y-%m-%d')
    
    if start_date is None:
        # Default to current month
        start_date = datetime.now().replace(day=1).strftime('%Y-%m-%d')
    
    transactions = get_all_transactions(
        category_type='expense',
        start_date=start_date,
        end_date=end_date
    )
    
    # Sort by amount and return top N
    transactions.sort(key=lambda x: x['amount'], reverse=True)
    return transactions[:limit]


def get_budget_alerts():
    """
    Check for budget overages and warnings
    
    Returns:
        Dictionary with warning and critical alerts
    """
    # Get current month spending by category
    spending = get_spending_by_category(category_type='expense')
    
    warnings = []  # 80-100% of budget
    critical = []  # Over 100% of budget
    
    for cat in spending:
        if cat['budget_limit'] > 0:
            percent = cat['budget_used_percent']
            
            if percent >= 100:
                critical.append({
                    'category': cat['category_name'],
                    'spent': cat['total_amount'],
                    'budget': cat['budget_limit'],
                    'percent': percent,
                    'overage': cat['total_amount'] - cat['budget_limit']
                })
            elif percent >= 80:
                warnings.append({
                    'category': cat['category_name'],
                    'spent': cat['total_amount'],
                    'budget': cat['budget_limit'],
                    'percent': percent,
                    'remaining': cat['remaining_budget']
                })
    
    return {
        'warnings': warnings,
        'critical': critical
    }


def get_multi_month_trends(months=6):
    """
    Get income and expense trends over multiple months
    
    Args:
        months: Number of months to analyze
    
    Returns:
        List of monthly summaries
    """
    trends = []
    current_date = datetime.now()
    
    for i in range(months - 1, -1, -1):
        # Calculate the target month
        target_date = current_date - timedelta(days=30 * i)
        year = target_date.year
        month = target_date.month
        
        summary = get_monthly_summary(year, month)
        trends.append(summary)
    
    return trends


def display_monthly_summary(summary):
    """
    Display a formatted monthly summary
    
    Args:
        summary: Dictionary from get_monthly_summary()
    """
    print("\n" + "="*60)
    print(f"MONTHLY SUMMARY - {summary['month_name']} {summary['year']}")
    print("="*60)
    print(f"Total Income:        ${summary['total_income']:>12,.2f}")
    print(f"Total Expenses:      ${summary['total_expenses']:>12,.2f}")
    print("-" * 60)
    print(f"Net Savings:         ${summary['net_savings']:>12,.2f}")
    print(f"Savings Rate:        {summary['savings_rate']:>12.1f}%")
    print(f"Transactions:        {summary['transaction_count']:>12}")
    print("="*60 + "\n")


def display_category_breakdown(category_data, category_type='expense'):
    """
    Display spending/income by category
    
    Args:
        category_data: List from get_spending_by_category()
        category_type: 'expense' or 'income'
    """
    if not category_data:
        print(f"\nNo {category_type} data available.\n")
        return
    
    # Calculate total
    total = sum(cat['total_amount'] for cat in category_data)
    
    print("\n" + "="*90)
    print(f"{category_type.upper()} BREAKDOWN BY CATEGORY")
    print("="*90)
    
    if category_type == 'expense':
        print(f"{'Category':<20} {'Spent':<15} {'Budget':<15} {'% of Budget':<15} {'% of Total':<15}")
        print("-"*90)
        
        for cat in category_data:
            if cat['total_amount'] > 0:  # Only show categories with transactions
                percent_of_total = (cat['total_amount'] / total * 100) if total > 0 else 0
                
                if cat['budget_limit'] > 0:
                    budget_str = f"${cat['budget_limit']:,.2f}"
                    budget_pct = f"{cat['budget_used_percent']:.1f}%"
                else:
                    budget_str = "No limit"
                    budget_pct = "-"
                
                print(f"{cat['category_name']:<20} ${cat['total_amount']:<14,.2f} "
                      f"{budget_str:<15} {budget_pct:<15} {percent_of_total:<14.1f}%")
    else:
        print(f"{'Category':<20} {'Amount':<15} {'Transactions':<15} {'% of Total':<15}")
        print("-"*90)
        
        for cat in category_data:
            if cat['total_amount'] > 0:
                percent_of_total = (cat['total_amount'] / total * 100) if total > 0 else 0
                print(f"{cat['category_name']:<20} ${cat['total_amount']:<14,.2f} "
                      f"{cat['transaction_count']:<15} {percent_of_total:<14.1f}%")
    
    print("-"*90)
    print(f"{'TOTAL':<20} ${total:<14,.2f}")
    print("="*90 + "\n")


def display_budget_alerts(alerts):
    """
    Display budget warnings and alerts
    
    Args:
        alerts: Dictionary from get_budget_alerts()
    """
    if not alerts['warnings'] and not alerts['critical']:
        print("\nAll budgets are on track!\n")
        return
    
    if alerts['critical']:
        print("\n" + "!"*60)
        print("BUDGET EXCEEDED - CRITICAL ALERTS")
        print("!"*60)
        for alert in alerts['critical']:
            print(f"\n{alert['category']}:")
            print(f"  Spent:    ${alert['spent']:,.2f}")
            print(f"  Budget:   ${alert['budget']:,.2f}")
            print(f"  Over by:  ${alert['overage']:,.2f} ({alert['percent']:.1f}% of budget)")
    
    if alerts['warnings']:
        print("\n" + "="*60)
        print("BUDGET WARNINGS - Approaching Limit")
        print("="*60)
        for warning in alerts['warnings']:
            print(f"\n{warning['category']}:")
            print(f"  Spent:      ${warning['spent']:,.2f}")
            print(f"  Budget:     ${warning['budget']:,.2f}")
            print(f"  Remaining:  ${warning['remaining']:,.2f} ({100 - warning['percent']:.1f}% left)")
    
    print("\n")


if __name__ == '__main__':
    # Example usage
    print("Financial Reports Module")
    print("Generating sample reports...\n")
    
    # Monthly summary
    summary = get_monthly_summary()
    display_monthly_summary(summary)
    
    # Category breakdown
    expenses = get_spending_by_category(category_type='expense')
    display_category_breakdown(expenses, 'expense')
    
    # Budget alerts
    alerts = get_budget_alerts()
    display_budget_alerts(alerts)
