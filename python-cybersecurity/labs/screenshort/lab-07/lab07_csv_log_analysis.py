import csv

filename = "security_events.csv"

with open(filename, "r", newline="") as file:
    reader = csv.DictReader(file)

    print("CSV Security Log Analysis")
    print("------------------------")

    for row in reader:
        print(
            "Time:", row["timestamp"],
            "| User:", row["username"],
            "| Event:", row["event"],
            "| Status:", row["status"]
        )

        import csv

        filename = "security_events.csv"

        successful_logins = 0
        failed_logins = 0

        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if row["status"] == "success":
                    successful_logins += 1

                elif row["status"] == "failed":
                    failed_logins += 1

        print("CSV Security Log Analysis")
        print("-------------------------")
        print("Successful Logins:", successful_logins)
        print("Failed Logins:", failed_logins)
        print("Total Events:", successful_logins + failed_logins)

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

                    if username not in user_failures:
                        user_failures[username] = 0

                    user_failures[username] += 1

        print("CSV Security Log Analysis")
        print("-------------------------")
        print("Successful Logins:", successful_logins)
        print("Failed Logins:", failed_logins)

        print("\nFailed Login Attempts by User:")

        for username, count in user_failures.items():
            print(username, ":", count)

        print("\nSecurity Observation:")

        for username, count in user_failures.items():
            if count >= 2:
                print("WARNING:", username, "has multiple failed login attempts.")

