# Simple Docker Web Server

This project demonstrates how to run a basic Python-based web server using Docker. It serves a static HTML file.

## Prerequisites
- Docker installed on your machine.

## Project Structure
.
├── Dockerfile      # Instructions to build the image
├── index.html      # The HTML content to serve
└── README.md       # Project documentation

## Instructions

### 1. Build the Docker Image
Run the following command to build the image from the Dockerfile.
```bash
docker build -t my-web-server .