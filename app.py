from flask import Flask, request, jsonify, render_template_string
import uuid
import datetime

app = Flask(__name__)

# In-memory storage
transactions = []
users = {"user1": {"balance": 1000}}

@app.route('/')
def index():
    return render_template_string('''
<!DOCTYPE html>
<html>
<head><title>Payment App</title></head>
<body>
    <h1>Payment App</h1>
    <h2>Process Payment</h2>
    <form id="paymentForm">
        <input type="text" id="userId" placeholder="User ID" value="user1">
        <input type="number" id="amount" placeholder="Amount" value="25">
        <button type="submit">Pay</button>
    </form>
    <h2>Transactions</h2>
    <div id="transactions"></div>
    <script>
        document.getElementById('paymentForm').onsubmit = function(e) {
            e.preventDefault();
            fetch('/payment', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({
                    user_id: document.getElementById('userId').value,
                    amount: parseInt(document.getElementById('amount').value)
                })
            }).then(r => r.json()).then(data => {
                alert(data.error || 'Payment successful!');
                loadTransactions();
            });
        };
        function loadTransactions() {
            fetch('/transactions').then(r => r.json()).then(data => {
                document.getElementById('transactions').innerHTML = 
                    '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
            });
        }
        loadTransactions();
    </script>
</body>
</html>
    ''')

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "timestamp": datetime.datetime.now().isoformat()})

@app.route('/payment', methods=['POST'])
def process_payment():
    data = request.json
    user_id = data.get('user_id')
    amount = data.get('amount')
    
    if not user_id or not amount:
        return jsonify({"error": "Missing user_id or amount"}), 400
    
    if users.get(user_id, {}).get('balance', 0) < amount:
        return jsonify({"error": "Insufficient funds"}), 400
    
    # Process payment
    transaction_id = str(uuid.uuid4())
    transaction = {
        "id": transaction_id,
        "user_id": user_id,
        "amount": amount,
        "status": "completed",
        "timestamp": datetime.datetime.now().isoformat()
    }
    
    transactions.append(transaction)
    users[user_id]['balance'] -= amount
    
    return jsonify(transaction)

@app.route('/transactions', methods=['GET'])
def get_transactions():
    return jsonify(transactions)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
