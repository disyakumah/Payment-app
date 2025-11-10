#!/bin/bash

echo "=== Payment App Tests ==="
echo

echo "1. Health Check:"
curl -s http://localhost:5000/health
echo -e "\n"

echo "2. Process Payment ($50):"
curl -X POST http://localhost:5000/payment \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user1", "amount": 50}'
echo -e "\n"

echo "3. View Transactions:"
curl -s http://localhost:5000/transactions
echo -e "\n"

echo "4. Test Insufficient Funds:"
curl -X POST http://localhost:5000/payment \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user1", "amount": 5000}'
echo -e "\n"
