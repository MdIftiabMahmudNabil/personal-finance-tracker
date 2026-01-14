"""
Database setup and schema creation for Personal Finance Tracker
Handles SQLite database initialization, table creation, and default categories
"""

import sqlite3
from datetime import datetime


def get_connection():
    """Create and return a database connection"""
    conn = sqlite3.connect('finance.db')
    conn.row_factory = sqlite3.Row  # Return rows as dictionaries
    return conn


def initialize_database():
    """
    Create tables and populate with default categories
    This function is idempotent - safe to run multiple times
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    # Create categories table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            category_id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_name TEXT UNIQUE NOT NULL,
            type TEXT NOT NULL CHECK(type IN ('income', 'expense')),
            budget_limit REAL DEFAULT 0.0
        )
    ''')
    
    # Create transactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            description TEXT,
            date DATE NOT NULL,
            FOREIGN KEY (category_id) REFERENCES categories(category_id)
        )
    ''')
    
    # Insert default categories if table is empty
    cursor.execute('SELECT COUNT(*) FROM categories')
    if cursor.fetchone()[0] == 0:
        default_categories = [
            # Income categories
            ('Salary', 'income', 0.0),
            ('Freelance', 'income', 0.0),
            ('Investment', 'income', 0.0),
            ('Other Income', 'income', 0.0),
            
            # Expense categories
            ('Food', 'expense', 0.0),
            ('Transportation', 'expense', 0.0),
            ('Entertainment', 'expense', 0.0),
            ('Shopping', 'expense', 0.0),
            ('Bills', 'expense', 0.0),
            ('Healthcare', 'expense', 0.0),
            ('Education', 'expense', 0.0),
            ('Other Expenses', 'expense', 0.0)
        ]
        
        cursor.executemany(
            'INSERT INTO categories (category_name, type, budget_limit) VALUES (?, ?, ?)',
            default_categories
        )
        print("Default categories created successfully")
    
    conn.commit()
    conn.close()
    print("Database initialized successfully")


def add_category(name, category_type, budget_limit=0.0):
    """
    Add a new category to the database
    
    Args:
        name: Category name (must be unique)
        category_type: Either 'income' or 'expense'
        budget_limit: Monthly budget limit (default 0.0)
    
    Returns:
        category_id if successful, None if error
    """
    if category_type not in ['income', 'expense']:
        print("Error: Category type must be 'income' or 'expense'")
        return None
    
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            'INSERT INTO categories (category_name, type, budget_limit) VALUES (?, ?, ?)',
            (name, category_type, budget_limit)
        )
        
        category_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        print(f"Category '{name}' added successfully")
        return category_id
    
    except sqlite3.IntegrityError:
        print(f"Error: Category '{name}' already exists")
        return None
    except Exception as e:
        print(f"Error adding category: {e}")
        return None


def get_all_categories(category_type=None):
    """
    Retrieve all categories, optionally filtered by type
    
    Args:
        category_type: Optional filter ('income' or 'expense')
    
    Returns:
        List of category dictionaries
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    if category_type:
        cursor.execute(
            'SELECT * FROM categories WHERE type = ? ORDER BY category_name',
            (category_type,)
        )
    else:
        cursor.execute('SELECT * FROM categories ORDER BY type, category_name')
    
    categories = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return categories


def update_budget_limit(category_id, new_limit):
    """
    Update the budget limit for a category
    
    Args:
        category_id: ID of the category to update
        new_limit: New budget limit amount
    
    Returns:
        True if successful, False otherwise
    """
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            'UPDATE categories SET budget_limit = ? WHERE category_id = ?',
            (new_limit, category_id)
        )
        
        if cursor.rowcount == 0:
            print("Error: Category not found")
            conn.close()
            return False
        
        conn.commit()
        conn.close()
        print("Budget limit updated successfully")
        return True
    
    except Exception as e:
        print(f"Error updating budget limit: {e}")
        return False


def get_category_by_id(category_id):
    """
    Get a category by its ID
    
    Args:
        category_id: ID of the category
    
    Returns:
        Category dictionary or None if not found
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM categories WHERE category_id = ?', (category_id,))
    row = cursor.fetchone()
    conn.close()
    
    return dict(row) if row else None


if __name__ == '__main__':
    # Initialize database when this script is run directly
    initialize_database()
    
    # Display all categories
    print("\nAvailable Categories:")
    print("\n--- INCOME CATEGORIES ---")
    for cat in get_all_categories('income'):
        print(f"  ID: {cat['category_id']} | {cat['category_name']}")
    
    print("\n--- EXPENSE CATEGORIES ---")
    for cat in get_all_categories('expense'):
        print(f"  ID: {cat['category_id']} | {cat['category_name']} | Budget: ${cat['budget_limit']:.2f}")
