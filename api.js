// Base URL for all API calls
const API_URL = 'http://localhost:5000/api';

// Register new user
async function register(email, password, name) {
    const response = await fetch(`${API_URL}/register`, {
        method: 'POST',  // POST request
        headers: {'Content-Type': 'application/json'},  // Send JSON data
        body: JSON.stringify({email, password, name})  // User data
    });
    return response.json();  // Return response as JSON
}

// Login existing user
async function login(email, password) {
    const response = await fetch(`${API_URL}/login`, {
        method: 'POST',  // POST request
        headers: {'Content-Type': 'application/json'},  // Send JSON data
        body: JSON.stringify({email, password})  // Login credentials
    });
    return response.json();  // Return user data or error
}

// Get all accounts for a user
async function getAccounts(userId) {
    const response = await fetch(`${API_URL}/accounts/${userId}`);  // GET request
    return response.json();  // Return array of accounts
}

// Get all transactions for an account
async function getTransactions(accountId) {
    const response = await fetch(`${API_URL}/transactions/${accountId}`);  // GET request
    return response.json();  // Return array of transactions
}

// Add new transaction to account
async function addTransaction(accountId, type, amount, description) {
    const response = await fetch(`${API_URL}/transaction`, {
        method: 'POST',  // POST request
        headers: {'Content-Type': 'application/json'},  // Send JSON data
        body: JSON.stringify({account_id: accountId, type, amount, description})  // Transaction data
    });
    return response.json();  // Return success status
}
