events = [
    {"username": "ali", "event": "success"},
    {"username": "ahmad", "event": "failed"},
    {"username": "ali", "event": "failed"},
    {"username": "sara", "event": "success"},
    {"username": "ahmad", "event": "failed"},
    {"username": "ali", "event": "success"},
    {"username": "sara", "event": "failed"}
]

print("Login Events:")
for event in events:
    print(event)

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

    username_counts = {}

    for event in events:
        username = event["username"]
        username_counts[username] = username_counts.get(username, 0) + 1

    print("\nEvents by Username:")
    for username, count in username_counts.items():
        print(username, ":", count)

# Security Analysis:
# High failed login counts may indicate suspicious activity.
# However, event counts alone do not prove an attack.
# We must also check the time, source IP, and login history.