"""
Data visualization module for Personal Finance Tracker
Creates charts and graphs using matplotlib
"""

import matplotlib.pyplot as plt
from datetime import datetime
from reports import get_spending_by_category, get_multi_month_trends


def plot_spending_by_category(start_date=None, end_date=None, save_path=None):
    """
    Create a bar chart of spending by category
    
    Args:
        start_date: Start date for data (YYYY-MM-DD)
        end_date: End date for data (YYYY-MM-DD)
        save_path: Optional path to save the chart
    """
    data = get_spending_by_category(start_date, end_date, 'expense')
    
    # Filter out categories with no spending
    data = [cat for cat in data if cat['total_amount'] > 0]
    
    if not data:
        print("No expense data available for the selected period.")
        return
    
    categories = [cat['category_name'] for cat in data]
    amounts = [cat['total_amount'] for cat in data]
    
    # Create figure
    plt.figure(figsize=(12, 6))
    bars = plt.bar(categories, amounts, color='#e74c3c', alpha=0.8, edgecolor='black')
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'${height:,.0f}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.xlabel('Category', fontsize=12, fontweight='bold')
    plt.ylabel('Amount Spent ($)', fontsize=12, fontweight='bold')
    plt.title('Spending by Category', fontsize=14, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', alpha=0.3, linestyle='--')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Chart saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def plot_expense_distribution(start_date=None, end_date=None, save_path=None):
    """
    Create a pie chart of expense distribution
    
    Args:
        start_date: Start date for data (YYYY-MM-DD)
        end_date: End date for data (YYYY-MM-DD)
        save_path: Optional path to save the chart
    """
    data = get_spending_by_category(start_date, end_date, 'expense')
    
    # Filter out categories with no spending
    data = [cat for cat in data if cat['total_amount'] > 0]
    
    if not data:
        print("No expense data available for the selected period.")
        return
    
    # Get top categories and group small ones as "Other"
    data.sort(key=lambda x: x['total_amount'], reverse=True)
    
    if len(data) > 7:
        top_data = data[:6]
        other_amount = sum(cat['total_amount'] for cat in data[6:])
        top_data.append({'category_name': 'Other', 'total_amount': other_amount})
        data = top_data
    
    categories = [cat['category_name'] for cat in data]
    amounts = [cat['total_amount'] for cat in data]
    
    # Create color palette
    colors = ['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6', '#1abc9c', '#95a5a6']
    
    # Create figure
    plt.figure(figsize=(10, 8))
    wedges, texts, autotexts = plt.pie(amounts, labels=categories, autopct='%1.1f%%',
                                         colors=colors, startangle=90,
                                         textprops={'fontsize': 11, 'fontweight': 'bold'})
    
    # Enhance text
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    plt.title('Expense Distribution by Category', fontsize=14, fontweight='bold', pad=20)
    
    # Add legend with amounts
    legend_labels = [f"{cat} (${amt:,.2f})" for cat, amt in zip(categories, amounts)]
    plt.legend(legend_labels, loc='center left', bbox_to_anchor=(1, 0.5), fontsize=10)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Chart saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def plot_income_vs_expenses(months=6, save_path=None):
    """
    Create a line chart comparing income vs expenses over time
    
    Args:
        months: Number of months to display
        save_path: Optional path to save the chart
    """
    trends = get_multi_month_trends(months)
    
    if not trends:
        print("No data available for trends.")
        return
    
    # Extract data
    month_labels = [f"{t['month_name'][:3]} {t['year']}" for t in trends]
    income = [t['total_income'] for t in trends]
    expenses = [t['total_expenses'] for t in trends]
    savings = [t['net_savings'] for t in trends]
    
    # Create figure
    plt.figure(figsize=(12, 6))
    
    x = range(len(month_labels))
    
    plt.plot(x, income, marker='o', linewidth=2, color='#2ecc71', 
             label='Income', markersize=8)
    plt.plot(x, expenses, marker='s', linewidth=2, color='#e74c3c', 
             label='Expenses', markersize=8)
    plt.plot(x, savings, marker='^', linewidth=2, color='#3498db', 
             label='Savings', markersize=8, linestyle='--')
    
    # Add zero line
    plt.axhline(y=0, color='black', linestyle='-', linewidth=0.5, alpha=0.3)
    
    plt.xlabel('Month', fontsize=12, fontweight='bold')
    plt.ylabel('Amount ($)', fontsize=12, fontweight='bold')
    plt.title('Income vs Expenses Trend', fontsize=14, fontweight='bold')
    plt.xticks(x, month_labels, rotation=45, ha='right')
    plt.legend(loc='best', fontsize=11)
    plt.grid(True, alpha=0.3, linestyle='--')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Chart saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def plot_budget_comparison(start_date=None, end_date=None, save_path=None):
    """
    Create a bar chart comparing spending vs budget limits
    
    Args:
        start_date: Start date for data (YYYY-MM-DD)
        end_date: End date for data (YYYY-MM-DD)
        save_path: Optional path to save the chart
    """
    data = get_spending_by_category(start_date, end_date, 'expense')
    
    # Filter for categories with budget limits
    data = [cat for cat in data if cat['budget_limit'] > 0]
    
    if not data:
        print("No budget data available.")
        return
    
    categories = [cat['category_name'] for cat in data]
    spent = [cat['total_amount'] for cat in data]
    budgets = [cat['budget_limit'] for cat in data]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(12, 6))
    
    x = range(len(categories))
    width = 0.35
    
    bars1 = ax.bar([i - width/2 for i in x], spent, width, 
                    label='Spent', color='#e74c3c', alpha=0.8, edgecolor='black')
    bars2 = ax.bar([i + width/2 for i in x], budgets, width, 
                    label='Budget', color='#95a5a6', alpha=0.8, edgecolor='black')
    
    # Add value labels
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'${height:,.0f}',
                   ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    ax.set_xlabel('Category', fontsize=12, fontweight='bold')
    ax.set_ylabel('Amount ($)', fontsize=12, fontweight='bold')
    ax.set_title('Spending vs Budget', fontsize=14, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(categories, rotation=45, ha='right')
    ax.legend(fontsize=11)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Chart saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def plot_savings_rate_trend(months=6, save_path=None):
    """
    Create a line chart showing savings rate over time
    
    Args:
        months: Number of months to display
        save_path: Optional path to save the chart
    """
    trends = get_multi_month_trends(months)
    
    if not trends:
        print("No data available for trends.")
        return
    
    # Extract data
    month_labels = [f"{t['month_name'][:3]} {t['year']}" for t in trends]
    savings_rates = [t['savings_rate'] for t in trends]
    
    # Create figure
    plt.figure(figsize=(12, 6))
    
    x = range(len(month_labels))
    
    plt.plot(x, savings_rates, marker='o', linewidth=3, color='#2ecc71', 
             markersize=10)
    
    # Fill area under curve
    plt.fill_between(x, savings_rates, alpha=0.3, color='#2ecc71')
    
    # Add target line at 20%
    plt.axhline(y=20, color='#3498db', linestyle='--', linewidth=2, 
                label='Recommended (20%)', alpha=0.7)
    
    # Add zero line
    plt.axhline(y=0, color='red', linestyle='-', linewidth=1, alpha=0.5)
    
    # Add value labels
    for i, rate in enumerate(savings_rates):
        plt.text(i, rate + 2, f"{rate:.1f}%", ha='center', 
                fontsize=10, fontweight='bold')
    
    plt.xlabel('Month', fontsize=12, fontweight='bold')
    plt.ylabel('Savings Rate (%)', fontsize=12, fontweight='bold')
    plt.title('Savings Rate Trend', fontsize=14, fontweight='bold')
    plt.xticks(x, month_labels, rotation=45, ha='right')
    plt.legend(loc='best', fontsize=11)
    plt.grid(True, alpha=0.3, linestyle='--')
    plt.ylim(min(savings_rates) - 10, max(savings_rates) + 10)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Chart saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def create_all_visualizations(output_dir='charts', months=6):
    """
    Generate all visualization charts and save them
    
    Args:
        output_dir: Directory to save charts
        months: Number of months for trend charts
    """
    import os
    
    # Create output directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created directory: {output_dir}")
    
    # Get current month date range
    today = datetime.now()
    start_date = today.replace(day=1).strftime('%Y-%m-%d')
    end_date = today.strftime('%Y-%m-%d')
    
    print("\nGenerating all visualizations...")
    print("="*60)
    
    # Generate each chart
    try:
        print("\n1. Creating spending by category chart...")
        plot_spending_by_category(start_date, end_date, 
                                 f'{output_dir}/spending_by_category.png')
        
        print("\n2. Creating expense distribution chart...")
        plot_expense_distribution(start_date, end_date, 
                                 f'{output_dir}/expense_distribution.png')
        
        print("\n3. Creating income vs expenses trend...")
        plot_income_vs_expenses(months, f'{output_dir}/income_vs_expenses.png')
        
        print("\n4. Creating budget comparison chart...")
        plot_budget_comparison(start_date, end_date, 
                             f'{output_dir}/budget_comparison.png')
        
        print("\n5. Creating savings rate trend...")
        plot_savings_rate_trend(months, f'{output_dir}/savings_rate_trend.png')
        
        print("\n" + "="*60)
        print(f"All charts saved to '{output_dir}/' directory")
        print("="*60 + "\n")
    
    except Exception as e:
        print(f"\nError generating charts: {e}")


if __name__ == '__main__':
    # Example usage
    print("Data Visualization Module")
    print("This module should be used through main.py")
    print("\nGenerating sample charts...")
    
    # Create sample visualizations
    # create_all_visualizations()
