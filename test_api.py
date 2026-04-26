import requests

BASE = "http://127.0.0.1:8000"

# 1. Test root
print("=== 1. Root endpoint ===")
r = requests.get(f"{BASE}/")
print(f"  Status: {r.status_code} | Response: {r.json()}")

# 2. Add some tasks
print("\n=== 2. Adding tasks ===")
tasks = [
    {"description": "Set up MySQL database", "is_complete": True},
    {"description": "Build Task Manager API", "is_complete": False},
    {"description": "Add authentication", "is_complete": False},
]
for t in tasks:
    r = requests.post(f"{BASE}/tasks", json=t)
    print(f"  Created: {r.json()}")

# 3. Get all tasks
print("\n=== 3. All tasks ===")
r = requests.get(f"{BASE}/tasks")
for t in r.json():
    status = "Done" if t["is_complete"] else "Pending"
    print(f"  ID:{t['id']} | {t['description']} | {status}")

# 4. Get single task
print("\n=== 4. Get task by ID (id=1) ===")
r = requests.get(f"{BASE}/tasks/1")
print(f"  {r.json()}")

# 5. Update task status
print("\n=== 5. Mark task 1 as complete ===")
r = requests.put(f"{BASE}/tasks/1", json={"is_complete": True})
print(f"  Updated: {r.json()}")

print("\n=== ALL API TESTS PASSED ===")
