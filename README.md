# Job ID Processing App

This project consists of a Python backend (Flask) and a React frontend. The application allows a user to input a "job_id", which is sent to the backend for processing and then displayed back on the UI.

## Project Structure

- `backend/`: Contains the Flask Python application.
- `frontend/`: Contains the React application.

## Prerequisites

- [Python](https://www.python.org/downloads/) (3.8 or higher recommended)
- [Node.js](https://nodejs.org/) (with npm)

## Setup and Running

### 1. Backend Setup

Open a terminal and navigate to the `backend` directory:

```bash
cd backend
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Run the Flask application:

```bash
python app.py
```

The backend server will start at `http://localhost:5000`.

### 2. Frontend Setup

Open a **new** terminal window and navigate to the `frontend` directory:

```bash
cd frontend
```

Install the dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm start
```

The application will open in your browser at `http://localhost:3000`.

## Usage

1.  Ensure both the backend and frontend servers are running.
2.  Go to the web page running at `http://localhost:3000`.
3.  Enter a "Job ID" (e.g., `Job-12345`) in the input field.
4.  Click "Process Job".
5.  The application will send the ID to the Python backend.
6.  The result received from the backend (echoed ID, status, and message) will be displayed below the form.
