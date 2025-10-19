import sqlite3
from datetime import datetime

# Connect to database
conn = sqlite3.connect('finance.db')
cursor = conn.cursor()

# Create text file
filename = f'users_data_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt'
with open(filename, 'w', encoding='utf-8') as f:
    f.write("=" * 80 + "\n")
    f.write("                    USER DATABASE EXPORT\n")
    f.write("=" * 80 + "\n")
    f.write(f"Export Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write("=" * 80 + "\n\n")
    
    # Get all users
    cursor.execute("SELECT id, full_name, email, created_at FROM users")
    users = cursor.fetchall()
    
    f.write(f"TOTAL USERS: {len(users)}\n\n")
    
    # For each user, get their details
    for user in users:
        user_id, name, email, created_at = user
        
        f.write("\n" + "=" * 80 + "\n")
        f.write(f"USER #{user_id}\n")
        f.write("=" * 80 + "\n")
        f.write(f"Name:              {name}\n")
        f.write(f"Email:             {email}\n")
        f.write(f"Registration Date: {created_at}\n")
        f.write("-" * 80 + "\n")
        
        # Get user's accounts
        cursor.execute("SELECT id, account_type, balance, currency FROM accounts WHERE user_id = ?", (user_id,))
        accounts = cursor.fetchall()
        
        if accounts:
            f.write(f"ACCOUNTS ({len(accounts)}):\n")
            for acc in accounts:
                acc_id, acc_type, balance, currency = acc
                f.write(f"  - Account ID: {acc_id}\n")
                f.write(f"    Type:       {acc_type}\n")
                f.write(f"    Balance:    {currency} {balance:.2f}\n")
                
                # Get transactions for this account
                cursor.execute("SELECT type, amount, description, transaction_date FROM transactions WHERE account_id = ? ORDER BY transaction_date DESC LIMIT 5", (acc_id,))
                transactions = cursor.fetchall()
                
                if transactions:
                    f.write(f"    Recent Transactions:\n")
                    for trans in transactions:
                        trans_type, amount, desc, date = trans
                        symbol = "+" if trans_type == "credit" else "-"
                        f.write(f"      {symbol}{currency} {abs(amount):.2f} - {desc or 'No description'} ({date})\n")
                f.write("\n")
        else:
            f.write("ACCOUNTS: None\n")
        
        f.write("\n")
    
    f.write("\n" + "=" * 80 + "\n")
    f.write("                         END OF REPORT\n")
    f.write("=" * 80 + "\n")

conn.close()

print(f"✓ User data exported to: {filename}")
print(f"\nOpening in Notepad...")

# Open in notepad
import os
os.system(f'notepad {filename}')
