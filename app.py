# Import required libraries
from flask import Flask, request, jsonify  # Flask web framework
from flask_cors import CORS  # Enable cross-origin requests
from db import Database  # Our database handler
import hashlib  # For password hashing

# Create Flask application
app = Flask(__name__)
CORS(app)  # Allow frontend to connect from different domain

# Function to hash passwords for security
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# API Endpoint: Register new user
@app.route('/api/register', methods=['POST'])
def register():
    data = request.json  # Get data from request
    db = Database()  # Connect to database
    try:
        # Create new user with hashed password
        user_id = db.add_user(data['email'], hash_password(data['password']), data['name'])
        # Create default Personal account for user
        db.add_account(user_id, 'Personal', 0.00)
        db.close()  # Close database connection
        return jsonify({'success': True, 'user_id': user_id})
    except:
        # Return error if user already exists
        return jsonify({'success': False, 'error': 'User already exists'}), 400

# API Endpoint: Login user
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json  # Get login credentials
    db = Database()
    # Check if user exists with matching email and password
    db.cursor.execute("SELECT id, full_name FROM users WHERE email=? AND password=?", 
                      (data['email'], hash_password(data['password'])))
    user = db.cursor.fetchone()  # Get user data
    db.close()
    if user:
        # Return user info if login successful
        return jsonify({'success': True, 'user_id': user[0], 'name': user[1]})
    # Return error if credentials invalid
    return jsonify({'success': False, 'error': 'Invalid credentials'}), 401

# API Endpoint: Get all accounts for a user
@app.route('/api/accounts/<int:user_id>', methods=['GET'])
def get_accounts(user_id):
    db = Database()
    accounts = db.get_user_accounts(user_id)  # Fetch user's accounts
    db.close()
    # Return accounts as JSON array
    return jsonify([{'id': a[0], 'type': a[2], 'balance': a[3], 'currency': a[4]} for a in accounts])

# API Endpoint: Get all transactions for an account
@app.route('/api/transactions/<int:account_id>', methods=['GET'])
def get_transactions(account_id):
    db = Database()
    transactions = db.get_transactions(account_id)  # Fetch account transactions
    db.close()
    # Return transactions as JSON array
    return jsonify([{'id': t[0], 'type': t[2], 'amount': t[3], 'description': t[4], 'date': t[5]} for t in transactions])

# API Endpoint: Add new transaction
@app.route('/api/transaction', methods=['POST'])
def add_transaction():
    data = request.json  # Get transaction data
    db = Database()
    # Add transaction to database
    db.add_transaction(data['account_id'], data['type'], data['amount'], data.get('description', ''))
    db.close()
    return jsonify({'success': True})

# API Endpoint: Admin - Get all users
@app.route('/api/admin/users', methods=['GET'])
def get_all_users():
    db = Database()
    db.cursor.execute("SELECT id, email, full_name, created_at FROM users")
    users = db.cursor.fetchall()
    db.close()
    return jsonify([{'id': u[0], 'email': u[1], 'name': u[2], 'created_at': u[3]} for u in users])

# API Endpoint: Admin - Update user
@app.route('/api/admin/user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json
    db = Database()
    db.cursor.execute("UPDATE users SET full_name = ? WHERE id = ?", (data['name'], user_id))
    db.conn.commit()
    db.close()
    return jsonify({'success': True})

# API Endpoint: Admin - Delete user
@app.route('/api/admin/user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    db = Database()
    # Get all accounts for this user
    db.cursor.execute("SELECT id FROM accounts WHERE user_id = ?", (user_id,))
    accounts = db.cursor.fetchall()
    # Delete all transactions for each account
    for acc in accounts:
        db.cursor.execute("DELETE FROM transactions WHERE account_id = ?", (acc[0],))
    # Delete all accounts
    db.cursor.execute("DELETE FROM accounts WHERE user_id = ?", (user_id,))
    # Delete user
    db.cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    db.conn.commit()
    db.close()
    return jsonify({'success': True})

# Run the Flask server
if __name__ == '__main__':
    app.run(debug=True, port=5000)  # Start server on port 5000
