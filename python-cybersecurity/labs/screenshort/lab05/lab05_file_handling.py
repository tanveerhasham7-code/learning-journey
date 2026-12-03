# Lab 05 - File Handling
# Read security logs and create a summary report

file_name = "sample_security.log"
summary_file = "security_summary.txt"

try:
    with open(file_name, "r", encoding="utf-8") as file:
        logs = file.readlines()

    successful_logins = 0
    failed_logins = 0

    for line in logs:
        if "LOGIN_SUCCESS" in line:
            successful_logins += 1
        elif "LOGIN_FAILED" in line:
            failed_logins += 1

    with open(summary_file, "w", encoding="utf-8") as report:
        report.write("SECURITY LOG SUMMARY\n")
        report.write("====================\n")
        report.write(f"Total log records: {len(logs)}\n")
        report.write(f"Successful logins: {successful_logins}\n")
        report.write(f"Failed logins: {failed_logins}\n")

    print("Security summary created successfully!")
    print(f"Total records: {len(logs)}")
    print(f"Successful logins: {successful_logins}")
    print(f"Failed logins: {failed_logins}")

except FileNotFoundError:
    print("Error: Security log file not found.")