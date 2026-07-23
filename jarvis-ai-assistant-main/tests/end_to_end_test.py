import sys, os
# Ensure workspace root is on sys.path so `engine` package is importable
sys.path.insert(0, os.path.abspath(os.getcwd()))
from engine import dual_ai, features

queries = [
    "who is chief minister of Assam",
    "what is the capital of France",
    "tell me a short joke"
]

print("=== AI Response Tests ===")
for q in queries:
    try:
        resp = dual_ai.get_simple_response(q)
        print(f"Q: {q}\nA: {resp}\n")
    except Exception as e:
        print(f"Error getting response for '{q}': {e}")

print("=== App Open Tests ===")
apps_to_try = ["notepad", "chrome", "calculator"]
for app in apps_to_try:
    cmd = f"open {app}"
    print(f"Trying: {cmd}")
    try:
        features.openCommand(cmd)
        print(f"Requested open {app}\n")
    except Exception as e:
        print(f"Failed to open {app}: {e}\n")

print('End-to-end test script completed.')
