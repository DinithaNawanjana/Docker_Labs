# Multi-Service Docker Stack

This project orchestrates three services simultaneously using Docker Compose:
1. **Python App:** Serves the custom web content.
2. **Redis:** A key-value store database.
3. **Nginx:** A high-performance web server.

## Configuration (`docker-compose.yml`)

- **Version:** 3.8 (Standard for modern Docker features)
- **Services:**
  - `my-website`: Builds from local Dockerfile, maps port 8080.
  - `my-database`: Pulls `redis:alpine` image.
  - `my-nginx`: Pulls `nginx:alpine` image, maps port 80.

## Usage Commands

### Start the Stack
```bash
docker-compose up -d