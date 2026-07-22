from collections import deque

service_line = deque()

customers = ["Almaz", "Selam", "Bekele", "Meron", "Yonas"]
for customer in customers:
    service_line.append(customer)
    print(f"{customer} joined the line")

print("Current line:", list(service_line))

print("\n--- Serving customers ---")
while service_line:
    served = service_line.popleft()
    print(f"Now serving: {served}")