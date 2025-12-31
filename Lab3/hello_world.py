import time


print("Hello World!!!, Happy docker learning journey!!!")

print("----------------------------")
print("          Countdown         ")
print("----------------------------")

for i in reversed(range(1 ,6)):
    print(f"Countdown: {i}")
    time.sleep(1)

print("Countdown Over!!!, Boooommm!!!")