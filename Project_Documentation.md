# Azure Databricks Monitoring Dashboard - Project Documentation

## 1. Project Overview

This project implements a real-time monitoring dashboard for Azure Databricks jobs. It follows an Event-Driven Architecture designed to decouple the detection of failed jobs from the notification system.

The current implementation is a local prototype (Proof of Concept) that simulates the behavior of Azure Cloud Services using standard Python threading and WebSockets. This allows for immediate demonstration and testing of the logic without incurring cloud costs or requiring complex configuration.

## 2. Architecture Diagram

**Concept:**
[Databricks API] -> (Poll) -> [Function 1] -> (Queue) -> [Function 2] -> (SignalR) -> [React UI]

**Simulated Implementation:**
[Mock Data Generator] -> (Timer Thread) -> [Python Queue] -> (Worker Thread) -> [WebSockets] -> [React UI]

## 3. Workflow Description

The data flow consists of four main stages:

### Stage 1: Detection (The Watcher)
*   **Component:** `Function 1` (Python Background Thread)
*   **Trigger:** Timer-based (runs every 10 seconds).
*   **Action:** Simulates querying the Databricks Jobs API. In a real scenario, this would potentially use the endpoint `GET /api/2.1/jobs/runs/list`.
*   **Logic:** It randomly determines if a job has failed to demonstrate the system's response capabilities.
*   **Output:** If a failure is detected, a JSON message containing the `job_id`, `failed_at` timestamp, and `reason` is constructed.

### Stage 2: Handoff (The Queue)
*   **Component:** In-Memory Queue
*   **Purpose:** Decouples the producer (Function 1) from the consumer (Function 2).
*   **Simulation:** Uses Python's native `queue.Queue` to mimic an Azure Storage Queue. This ensures that if the processing function is busy, messages are not lost.

### Stage 3: Notification (The Broadcaster)
*   **Component:** `Function 2` (Python Background Thread)
*   **Trigger:** Event-based (wakes up immediately when a message arrives in the Queue).
*   **Action:** Processes the failure message.
*   **Communication:** Uses `Socket.IO` (WebSockets) to broadcast the message physically to the frontend. This simulates the behavior of Azure SignalR Service, which allows server-side code to push content to connected clients instantly.

### Stage 4: Visualization (The Dashboard)
*   **Component:** React Frontend
*   **Behavior:** Maintains a persistent WebSocket connection to the backend.
*   **Update:** Upon receiving a `failed_job_alert` event, the React state is updated instantly, adding the new failure to the top of the list without requiring the user to refresh the page.

## 4. Migration Plan to Azure

To transition this prototype to a production-ready Azure solution, the following component swaps are recommended:

| Current Local Component | Target Azure Service | Configuration Notes |
| :--- | :--- | :--- |
| **Python Timer Thread** | **Azure Function (Timer Trigger)** | Configure cron expression in `function.json` (e.g., `0 */5 * * * *`). |
| **Mock Databricks API** | **Databricks Jobs API 2.1** | Use `requests` library with a Personal Access Token (PAT) for authentication. |
| **Python Queue** | **Azure Storage Queue** | Use Azure SDK output bindings to write messages to a queue named `failed-jobs`. |
| **Python Queue Worker** | **Azure Function (Queue Trigger)** | Use a queue trigger binding to automatically fire on new messages. |
| **Socket.IO / WebSockets** | **Azure SignalR Service** | Use the SignalR output binding in the Azure Function to broadcast messages. |
| **React Localhost** | **Azure Static Web Apps** | Deploy the React build artifacts. Azure Static Web Apps provides automatic SSL and global scaling. |

## 5. Technical Requirements

### Backend
*   Python 3.10+
*   Flask (Web Framework)
*   Flask-SocketIO (WebSocket Support)
*   Eventlet (Async Worker)

### Frontend
*   React 18
*   Socket.io-client
*   Box Icons (Optional for UI)

## 6. How to Run the Prototype

1.  **Start Backend:**
    ```bash
    cd backend
    python app.py
    ```
    *Note: Ensure `flask-socketio` and `eventlet` are installed.*

2.  **Start Frontend:**
    ```bash
    cd frontend
    npm start
    ```

3.  **View Dashboard:**
    Open browser to `http://localhost:3000`. Alerts will appear automatically every ~30 seconds.
