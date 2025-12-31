# Docker Visitor Counter Project

A real-world example of a microservices architecture using Docker. This project connects a Python Flask application with a Redis database to maintain a persistent visitor counter.

## Architecture
- **Web Service:** Python Flask (Handles HTTP requests).
- **Database:** Redis (Stores the hit count).
- **Networking:** Docker Compose default bridge network.
- **Persistence:** Docker Volumes to save Redis data.

## Project Structure
.
├── app.py              # The Flask application logic
├── requirements.txt    # Python dependencies (Flask, Redis)
├── Dockerfile          # Instructions to build the Python image
├── docker-compose.yml  # Orchestration configuration
└── README.md           # Documentation

## How to Run

### 1. Build and Start
Run the following command to build the image and start the services in the background.
```bash
docker-compose up -d --build