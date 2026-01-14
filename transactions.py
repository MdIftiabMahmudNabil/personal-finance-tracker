"""
Transaction management module for Personal Finance Tracker
Handles adding, viewing, and deleting transactions
"""

import sqlite3
from datetime import datetime
from database import get_connection, get_category_by_id


def add_transaction(category_id, amount, description="", date=None):
    """
    Add a new transaction (income or expense)
    
    Args:
        category_id: ID of the category
        amount: Transaction amount (must be positive)
        description: Optional description of the transaction
        date: Transaction date (defaults to today if not provided)
    
    Returns:
        transaction_id if successful, None if error
    """
    # Validate amount
    if amount <= 0:
        print("Error: Amount must be positive")
        return None
    
    # Use today's date if not provided
    if date is None:
        date = datetime.now().strftime('%Y-%m-%d')
    else:
        # Validate date format
        try:
            datetime.strptime(date, '%Y-%m-%d')
        except ValueError:
            print("Error: Date must be in YYYY-MM-DD format")
            return None
    
    # Verify category exists
    category = get_category_by_id(category_id)
    if not category:
        print("Error: Invalid category ID")
        return None
    
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            '''INSERT INTO transactions (category_id, amount, description, date) 
               VALUES (?, ?, ?, ?)''',
            (category_id, amount, description, date)
        )
        
        transaction_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        trans_type = "income" if category['type'] == 'income' else "expense"
        print(f"{trans_type.capitalize()} transaction added successfully (ID: {transaction_id})")
        print(f"  Category: {category['category_name']}")
        print(f"  Amount: ${amount:.2f}")
        print(f"  Date: {date}")
        
        return transaction_id
    
    except Exception as e:
        print(f"Error adding transaction: {e}")
        return None


def get_all_transactions(limit=None, category_type=None, start_date=None, end_date=None):
    """
    Retrieve transactions with optional filters
    
    Args:
        limit: Maximum number of transactions to return
        category_type: Filter by 'income' or 'expense'
        start_date: Filter transactions from this date (YYYY-MM-DD)
        end_date: Filter transactions up to this date (YYYY-MM-DD)
    
    Returns:
        List of transaction dictionaries with category info
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    query = '''
        SELECT 
            t.transaction_id,
            t.amount,
            t.description,
            t.date,
            c.category_name,
            c.type as category_type
        FROM transactions t
        JOIN categories c ON t.category_id = c.category_id
    '''
    
    conditions = []
    params = []
    
    if category_type:
        conditions.append('c.type = ?')
        params.append(category_type)
    
    if start_date:
        conditions.append('t.date >= ?')
        params.append(start_date)
    
    if end_date:
        conditions.append('t.date <= ?')
        params.append(end_date)
    
    if conditions:
        query += ' WHERE ' + ' AND '.join(conditions)
    
    query += ' ORDER BY t.date DESC, t.transaction_id DESC'
    
    if limit:
        query += f' LIMIT {limit}'
    
    cursor.execute(query, params)
    transactions = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return transactions


def get_transaction_by_id(transaction_id):
    """
    Get a specific transaction by its ID
    
    Args:
        transaction_id: ID of the transaction
    
    Returns:
        Transaction dictionary or None if not found
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        '''SELECT 
            t.transaction_id,
            t.category_id,
            t.amount,
            t.description,
            t.date,
            c.category_name,
            c.type as category_type
        FROM transactions t
        JOIN categories c ON t.category_id = c.category_id
        WHERE t.transaction_id = ?''',
        (transaction_id,)
    )
    
    row = cursor.fetchone()
    conn.close()
    
    return dict(row) if row else None


def delete_transaction(transaction_id):
    """
    Delete a transaction by its ID
    
    Args:
        transaction_id: ID of the transaction to delete
    
    Returns:
        True if successful, False otherwise
    """
    # Get transaction details before deleting
    transaction = get_transaction_by_id(transaction_id)
    
    if not transaction:
        print("Error: Transaction not found")
        return False
    
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM transactions WHERE transaction_id = ?', (transaction_id,))
        conn.commit()
        conn.close()
        
        print(f"Transaction deleted successfully")
        print(f"  ID: {transaction_id}")
        print(f"  Category: {transaction['category_name']}")
        print(f"  Amount: ${transaction['amount']:.2f}")
        
        return True
    
    except Exception as e:
        print(f"Error deleting transaction: {e}")
        return False


def display_transactions(transactions):
    """
    Display transactions in a formatted table
    
    Args:
        transactions: List of transaction dictionaries
    """
    if not transactions:
        print("\nNo transactions found.")
        return
    
    print("\n" + "="*100)
    print(f"{'ID':<6} {'Date':<12} {'Type':<10} {'Category':<20} {'Amount':<12} {'Description':<30}")
    print("="*100)
    
    for trans in transactions:
        trans_type = trans['category_type'].capitalize()
        amount_str = f"${trans['amount']:,.2f}"
        desc = trans['description'] if trans['description'] else "-"
        
        # Color code income vs expense (if terminal supports it)
        if trans['category_type'] == 'income':
            amount_str = f"+{amount_str}"
        else:
            amount_str = f"-{amount_str}"
        
        print(f"{trans['transaction_id']:<6} {trans['date']:<12} {trans_type:<10} "
              f"{trans['category_name']:<20} {amount_str:<12} {desc:<30}")
    
    print("="*100)
    print(f"Total transactions: {len(transactions)}\n")


def get_recent_transactions(days=30, category_type=None):
    """
    Get transactions from the last N days
    
    Args:
        days: Number of days to look back
        category_type: Optional filter for 'income' or 'expense'
    
    Returns:
        List of transaction dictionaries
    """
    from datetime import timedelta
    
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
    
    return get_all_transactions(
        category_type=category_type,
        start_date=start_date,
        end_date=end_date
    )


if __name__ == '__main__':
    # Example usage
    print("Transaction Management Module")
    print("This module should be used through main.py")
    
    # Show recent transactions
    print("\nRecent Transactions (Last 30 days):")
    recent = get_recent_transactions(30)
    display_transactions(recent)
