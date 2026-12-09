import csv

filename = "security_events.csv"

successful_logins = 0
failed_logins = 0
user_failures = {}

with open(filename, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        username = row["username"]
        status = row["status"]

        if status == "success":
            successful_logins += 1
        elif status == "failed":
            failed_logins += 1
            user_failures[username] = user_failures.get(username, 0) + 1

print("CSV Security Log Analysis")
print("-------------------------")
print("Successful Logins:", successful_logins)
print("Failed Logins:", failed_logins)
print("Total Events:", successful_logins + failed_logins)

print("\nFailed Login Attempts by User:")
for username, count in user_failures.items():
    print(username, ":", count)

print("\nSecurity Observation:")
for username, count in user_failures.items():
    if count >= 2:
        print("WARNING:", username, "has multiple failed login attempts.")
