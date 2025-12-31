# Lab 03 – Create Your Own Dockerized Python Application

## 🎯 Objective
Learn how to create, build, and run your own Python application inside a Docker container using a Dockerfile.

---

## Step 1 – Create Project Folder

Create a folder named `docker-test` on your Desktop and open it using VS Code.

---

## Step 2 – Create Python File

Create a file named `main.py` and add the following code:

```python
import time

print("I am running inside a Docker container!")
print("Now counting from 1 to 5...")

for i in range(1, 6):
    print(f"Counting: {i}")
    time.sleep(1)

print("Task completed. Goodbye!")
