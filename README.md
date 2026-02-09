# Azure Databricks Monitoring Dashboard (Prototype)

This project is a Proof of Concept (PoC) for a real-time monitoring dashboard designed to track Azure Databricks job failures. It simulates a cloud-native Event-Driven Architecture using local Python threads and WebSockets.

## 🚀 Project Overview

The dashboard mimics a production-grade system where failed jobs are detected, queued, and instantly pushed to a frontend UI for operations teams to see. It is designed to demonstrate how to decouple **detection logic** from **notification logic**.

### Simulated Architecture
Instead of deploying to Azure immediately, this project simulates the cloud environment locally:
*   **Watcher (Function 1):** Simulates an Azure Function (Timer Trigger) that polls the Databricks Mock API for failures.
*   **The Queue:** Simulates an Azure Storage Queue for decoupling components.
*   **Broadcaster (Function 2):** Simulates an Azure Function (Queue Trigger) that picks up messages and broadcasts them.
*   **SignalR (SocketIO):** Simulates Azure SignalR Service to push real-time updates to the React frontend.

## 🛠️ Tech Stack

### Backend
*   **Language:** Python 3.10+
*   **Framework:** Flask
*   **Real-time:** Flask-SocketIO (WebSockets)
*   **Concurrency:** Eventlet / Threading

### Frontend
*   **Framework:** React 18
*   **Real-time Client:** Socket.io-client
*   **Styling:** CSS (App.css)

## ⚡ Getting Started

### Prerequisites
*   [Node.js](https://nodejs.org/) (v16 or higher)
*   [Python](https://www.python.org/downloads/) (v3.8 or higher)

### 1. Backend Setup
Navigate to the backend folder and install dependencies:

```bash
cd backend
pip install -r requirements.txt
python app.py
```
*The server will start on `http://localhost:5000` and begin simulating job checks in the background.*

### 2. Frontend Setup
Open a new terminal, navigate to the frontend folder, and start the React app:

```bash
cd frontend
npm install
npm start
```
*The application should launch automatically at `http://localhost:3000`.*

## 📖 How it Works
1.  **Detection:** Every 10 seconds, the backend "Watcher" wakes up and checks for failed jobs (randomly generated for this demo).
2.  **Queueing:** If a failure is found, it is pushed to an internal Queue.
3.  **Broadcasting:** The "Broacaster" immediately picks up the message and emits a `failed_job_alert` over WebSockets.
4.  **Display:** The React dashboard receives the event and updates the UI instantly without a page refresh.

## ☁️ Azure Migration Path
This local prototype maps 1:1 to Azure services for production deployment:
*   **Python Threads** → Azure Functions (Timer & Queue Triggers)
*   **Python Queue** → Azure Storage Queue
*   **SocketIO** → Azure SignalR Service
*   **React App** → Azure Static Web Apps

---
*For detailed internal documentation, please refer to `Project_Documentation.md`.*
