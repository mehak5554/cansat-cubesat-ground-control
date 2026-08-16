# CanSat/CubeSat Ground Control System

A Software-in-the-Loop Ground Control System developed for a simulated CanSat/CubeSat mission. The project simulates satellite telemetry and provides a real-time web-based dashboard for monitoring flight parameters and controlling mission operations.

## Overview

This project consists of a Python-based telemetry simulation server and an interactive web dashboard. The simulator generates realistic mission data such as altitude, temperature, pressure, GPS position, battery level, and spacecraft orientation.

Real-time communication between the telemetry server and the dashboard is implemented using WebSockets.

## Features

- Real-time telemetry simulation
- Altitude, temperature, and pressure monitoring
- GPS position tracking
- Battery status monitoring
- Pitch, roll, and yaw visualization
- Real-time telemetry graphs
- WebSocket-based communication
- Mission control commands
- Emergency parachute deployment simulation
- Mission error-code monitoring
- Telemetry data export and analysis

## Technologies Used

- Python
- HTML
- CSS
- JavaScript
- WebSockets
- Chart.js
- Leaflet.js

## System Architecture

The system follows a simple Software-in-the-Loop architecture:

1. The Python server simulates the CanSat/CubeSat mission and generates telemetry data.
2. The telemetry data is transmitted to the web dashboard through WebSocket communication.
3. The dashboard displays the incoming data in real time.
4. Users can monitor mission parameters and send control commands through the dashboard.

## Project Structure

CanSat-CubeSat-Ground-Control/
│
├── server.py
├── index.html
├── CanSat_Altitude.png
├── CanSat_Pressure.png
├── CanSat_Temperature.png
├── Screenshot 2026-08-04 093146.png
└── Screenshot 2026-08-04 093218.png      

### Ground Control Dashboard

How to Run
1. Clone the repository 

git clone YOUR_GITHUB_REPOSITORY_URL
cd YOUR_REPOSITORY_NAME

2. Start the telemetry server

python server.py

3. Open the dashboard

Open index.html in a web browser and connect it to the running telemetry server.
 
#### Project Context

This project was developed as part of technical training in space technology and applications, with a focus on CanSat/CubeSat systems and software-based mission simulation.

##### Author

Mehak Thakur