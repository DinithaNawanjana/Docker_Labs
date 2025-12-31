# Docker Volume Mounting (Hot Reload)

This project demonstrates how to use Docker Volumes to enable "Hot Reloading". This allows developers to see changes in their code instantly without rebuilding the Docker image.

## Concepts Covered
- **Bind Mounts:** Linking a host directory to a container directory.
- **Live Updates:** Editing files on the host and seeing changes in the container immediately.

## Instructions

### 1. The Command
Run the container mounting the current directory (`PWD`) to the `/app` directory inside the container.

**For PowerShell (Windows):**
```powershell
docker run -d -p 8080:8000 -v ${PWD}:/app --name my-live-site my-web-server
```bash
docker run -d -p 8080:8000 -v $(pwd):/app --name my-live-site my-web-server