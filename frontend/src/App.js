import React, { useState, useEffect } from 'react';
import io from 'socket.io-client';
import './App.css';

// Connect to the Python backend WebSocket
const socket = io('http://localhost:5000');

function App() {
  const [failedJobs, setFailedJobs] = useState([]);
  const [connectionStatus, setConnectionStatus] = useState('Connecting...');

  useEffect(() => {
    // 1. Establish connection
    socket.on('connect', () => {
      setConnectionStatus('Connected to Monitoring System');
      console.log('Connected to WebSocket server');
    });

    socket.on('disconnect', () => {
      setConnectionStatus('Disconnected');
      console.log('Disconnected from WebSocket server');
    });

    // 2. Listen for the 'failed_job_alert' event from Function 2
    socket.on('failed_job_alert', (newJob) => {
      console.log('Received alert:', newJob);
      // Add the new failed job to the top of the list
      setFailedJobs((prevJobs) => [newJob, ...prevJobs]);
    });

    // Cleanup on component unmount
    return () => {
      socket.off('connect');
      socket.off('disconnect');
      socket.off('failed_job_alert');
    };
  }, []);

  return (
    <div className="App">
      <header className="App-header">
        <h1>Azure Databricks Monitoring Dashboard</h1>
        <p className="status-indicator">Status: {connectionStatus}</p>
      </header>
      
      <main className="dashboard-container">
        <div className="monitor-box">
          <h2>Failed Jobs Stream</h2>
          <p className="subtitle">Real-time alerts from Azure Function 2</p>
          
          <div className="job-list">
            {failedJobs.length === 0 ? (
              <p className="waiting-text">Waiting for failed jobs...</p>
            ) : (
              failedJobs.map((job, index) => (
                <div key={index} className="job-card error">
                  <span className="icon">⚠️</span>
                  <div className="job-details">
                    <strong>job_id {job.job_id} failed</strong> at {job.failed_at}
                    <div className="job-reason">Reason: {job.reason}</div>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
