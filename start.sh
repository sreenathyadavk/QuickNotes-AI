#!/bin/bash

# Ask user if they want to kill existing processes
read -p "Do you want to kill existing processes on ports 5173 and 8001? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]
then
    echo "Cleaning up ports 5173 and 8001..."
    fuser -k 5173/tcp > /dev/null 2>&1
    fuser -k 8001/tcp > /dev/null 2>&1
else
    echo "Skipping cleanup..."
fi

# Start Backend
echo "Starting Backend on port 8001..."
python3 backend/main.py &
BACKEND_PID=$!

# Wait for backend to initialize
echo "Waiting 5 seconds for backend to start..."
sleep 5

# Start Frontend
echo "Starting Frontend on port 5173..."
cd frontend && npm run dev &
FRONTEND_PID=$!

echo "App is running!"
echo "Frontend: http://localhost:5173"
echo "Backend:  http://localhost:8001"
echo "Press Ctrl+C to stop both."

# Handle shutdown
trap "kill $BACKEND_PID $FRONTEND_PID; exit" SIGINT SIGTERM

wait
