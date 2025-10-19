# Import required libraries
import sqlite3  # SQLite database
from datetime import datetime  # For timestamps

# Database handler class
class Database:
    # Initialize database connection
    def __init__(self, db_name='finance.db'):
        self.conn = sqlite3.connect(db_name)  # Connect to database file
        self.cursor = self.conn.cursor()  # Create cursor for queries
        self.create_tables()  # Create tables if they don't exist
    
    # Create database tables
    def create_tables(self):
        # Always use IF NOT EXISTS to avoid errors
        self.conn.executescript('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email VARCHAR(255) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                full_name VARCHAR(100) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                account_type VARCHAR(50) NOT NULL,
                balance DECIMAL(15, 2) DEFAULT 0.00,
                currency VARCHAR(3) DEFAULT 'GBP',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            );
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                account_id INTEGER NOT NULL,
                type VARCHAR(20) NOT NULL,
                amount DECIMAL(15, 2) NOT NULL,
                description VARCHAR(255),
                transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (account_id) REFERENCES accounts(id)
            );
        ''')
        self.conn.commit()
    
    # Add new user to database
    def add_user(self, email, password, full_name):
        self.cursor.execute(
            "INSERT INTO users (email, password, full_name) VALUES (?, ?, ?)",
            (email, password, full_name)
        )
        self.conn.commit()  # Save to database
        return self.cursor.lastrowid  # Return new user ID
    
    # Add new account for user
    def add_account(self, user_id, account_type, balance=0.00, currency='GBP'):
        self.cursor.execute(
            "INSERT INTO accounts (user_id, account_type, balance, currency) VALUES (?, ?, ?, ?)",
            (user_id, account_type, balance, currency)
        )
        self.conn.commit()  # Save to database
        return self.cursor.lastrowid  # Return new account ID
    
    # Add transaction to account
    def add_transaction(self, account_id, type, amount, description=''):
        self.cursor.execute(
            "INSERT INTO transactions (account_id, type, amount, description) VALUES (?, ?, ?, ?)",
            (account_id, type, amount, description)
        )
        self.conn.commit()  # Save to database
    
    # Get all accounts for a user
    def get_user_accounts(self, user_id):
        self.cursor.execute("SELECT * FROM accounts WHERE user_id = ?", (user_id,))
        return self.cursor.fetchall()  # Return all matching accounts
    
    # Get all transactions for an account
    def get_transactions(self, account_id):
        self.cursor.execute("SELECT * FROM transactions WHERE account_id = ? ORDER BY transaction_date DESC", (account_id,))
        return self.cursor.fetchall()  # Return transactions newest first
    
    # Close database connection
    def close(self):
        self.conn.close()  # Close connection to free resources
