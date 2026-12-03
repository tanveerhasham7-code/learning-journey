
# Lab 03: Event Counters
# Python for Cybersecurity

# Step 1: Create synthetic login events
events = [
    {"username": "ali", "event": "success"},
    {"username": "ahmad", "event": "failed"},
    {"username": "ali", "event": "failed"},
    {"username": "sara", "event": "success"},
    {"username": "ahmad", "event": "failed"},
    {"username": "ali", "event": "success"},
    {"username": "sara", "event": "failed"}
]

# Step 2: Display all login events
print("Login Events:")
for event in events:
    print(event)

# Step 3: Count successful and failed logins
success_count = 0
failed_count = 0

for event in events:
    if event["event"] == "success":
        success_count += 1
    elif event["event"] == "failed":
        failed_count += 1

print("\nEvent Summary:")
print("Successful logins:", success_count)
print("Failed logins:", failed_count)

# Step 4: Count events by username
username_counts = {}

for event in events:
    username = event["username"]
    username_counts[username] = username_counts.get(username, 0) + 1

print("\nEvents by Username:")
for username, count in username_counts.items():
    print(username, ":", count)

# Step 5: Security Analysis
print("\nSecurity Analysis:")
print("High failed login counts may indicate suspicious activity.")
print("Event counts alone do not prove an attack.")
print("Check timestamps, source IPs, and login history for context.")
