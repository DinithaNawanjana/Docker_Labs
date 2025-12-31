# Node.js Docker Challenge

This project demonstrates how to Dockerize a simple Node.js Express application. It includes best practices like layer caching and using a `.dockerignore` file.

## Project Structure
.
├── Dockerfile       # Defines the image build steps
├── package.json     # Node.js dependencies
├── server.js        # Entry point for the application
├── .dockerignore    # Files to exclude from the build context
└── README.md        # Documentation

## Instructions

### 1. Build the Image
Run the following command to build the Docker image.
```bash
docker build -t my-node-app .