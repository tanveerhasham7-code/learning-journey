# Lab 04: Functions and Modules
# Python for Cybersecurity

def display_message():
    print("Welcome to Python for Cybersecurity!")
    print("We are learning reusable functions.")

# Call the function
display_message()

def check_login(username, status):
    print("Username:", username)
    print("Login Status:", status)

# Call the function
check_login("ali", "success")
check_login("ahmad", "failed")

def count_failed_logins(events):
    failed_count = 0

    for event in events:
        if event == "failed":
            failed_count += 1

    return failed_count

# Sample login events
login_events = [
    "success",
    "failed",
    "failed",
    "success",
    "failed"
]

result = count_failed_logins(login_events)

print("Total Failed Logins:", result)

import random

def generate_alert_id():
    alert_id = random.randint(1000, 9999)
    return alert_id


# Generate a security alert ID
alert = generate_alert_id()

print("Security Alert ID:", alert)

import datetime

def create_security_report(username, failed_attempts):
    report_time = datetime.datetime.now()

    print("\n--- Security Report ---")
    print("Username:", username)
    print("Failed Attempts:", failed_attempts)
    print("Report Time:", report_time)

    if failed_attempts >= 3:
        print("Status: Suspicious Activity")
    else:
        print("Status: Normal Activity")


create_security_report("ahmad", 4)
create_security_report("ali", 1)

# Final Lab 04 Testing

print("\n--- Final Testing ---")

# Test 1: Function test
display_message()

# Test 2: Login function test
check_login("sara", "success")

# Test 3: Failed login counter test
test_events = ["failed", "success", "failed", "failed"]
print("Failed Login Count:", count_failed_logins(test_events))

# Test 4: Security alert ID test
print("Generated Alert ID:", generate_alert_id())

# Test 5: Security report test
create_security_report("sara", 3)

print("\nLab 04 Testing Completed Successfully!")