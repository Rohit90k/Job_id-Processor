from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO, emit
import datetime
import time
import queue
import random

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
CORS(app, resources={r"/*": {"origins": "*"}})
socketio = SocketIO(app, cors_allowed_origins="*")

# --- Architecture Simulation Components ---

# 1. The Queue (Simulating Azure Storage Queue)
# This holds messages sent from Function 1 (Producer) to Function 2 (Consumer)
job_queue = queue.Queue()

# 2. Function 1: The "Watcher" (Simulating Timer Trigger + Databricks API)
def function_1_timer_trigger():
    """
    Simulates an Azure Function with a Timer Trigger.
    It 'wakes up' periodically, checks Databricks (mocked), 
    and if it finds a failed job, sends a message to the Queue.
    """
    print("Function 1: Service started. Monitoring text 'Databricks'...")
    while True:
        try:
            # Simulate the Timer Trigger interval (e.g., every 10 seconds for demo)
            # IMPORTANT: Use socketio.sleep to yield control in async modes
            socketio.sleep(10)
            
            print("Function 1: Waking up...")
            
            # --- MOCK DATABRICKS API CALL ---
            # 30% chance to find a failed job
            data_found = random.choice([True, False, False])
            
            if data_found:
                # Generate a mock failed job
                failed_job_id = random.randint(10000, 99999)
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
                
                print(f"Function 1: [!] Found failed job {failed_job_id} from Databricks API.")
                
                # Create the message package
                message = {
                    "job_id": failed_job_id,
                    "failed_at": timestamp,
                    "status": "FAILED",
                    "reason": "Simulated Databricks Error"
                }
                
                # Send to Queue (Simulating Output Binding)
                job_queue.put(message)
                print(f"Function 1: Sent message to Azure Queue -> {message}")
            else:
                print("Function 1: No failed jobs found this run.")
                
        except Exception as e:
            print(f"Function 1 Error: {e}")

# 3. Function 2: The "Broadcaster" (Simulating Queue Trigger + SignalR)
def function_2_queue_processor():
    """
    Simulates an Azure Function with a Queue Trigger.
    It polls waiting for messages in the Queue. When one arrives, it 'wakes up'
    and broadcasts it to the UI (simulating SignalR).
    """
    print("Function 2: Service started. Listening to Queue...")
    while True:
        try:
            # Poll the queue non-blocking to avoid freezing the WebSocket loop
            try:
                message = job_queue.get(block=False)
            except queue.Empty:
                socketio.sleep(1)
                continue
            
            print(f"Function 2: [!] Triggered! Received message from Queue: {message}")
            
            # Process the message (e.g., save to DB or just broadcast)
            # Here we simulate sending to SignalR via SocketIO
            print("Function 2: Broadcasting to React UI via SignalR (SocketIO)...")
            
            # Emit the event to all connected clients
            socketio.emit('failed_job_alert', message)
            
            # Mark task as done in queue
            job_queue.task_done()
            
        except Exception as e:
            print(f"Function 2 Error: {e}")

if __name__ == '__main__':
    # Start the background tasks using SocketIO's manager
    socketio.start_background_task(function_1_timer_trigger)
    socketio.start_background_task(function_2_queue_processor)

    # Use socketio.run instead of app.run for WebSocket support
    print("SYSTEM: Starting Cloud Simulation...")
    socketio.run(app, debug=False, port=5000)
