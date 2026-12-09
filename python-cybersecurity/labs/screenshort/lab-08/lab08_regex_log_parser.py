import re

LOG_PATTERN = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"(?P<level>INFO|WARN|ERROR) "
    r"user=(?P<user>\w+) "
    r"action=(?P<action>\w+) "
    r"status=(?P<status>success|failed) "
    r"ip=(?P<ip>\d{1,3}(?:\.\d{1,3}){3})"
)

valid_records = []
malformed_count = 0
failed_logins = 0

with open("sample_auth.log", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        match = LOG_PATTERN.fullmatch(line)

        if match:
            record = match.groupdict()
            valid_records.append(record)

            if record["status"] == "failed":
                failed_logins += 1
        else:
            malformed_count += 1

print("REGEX LOG PARSER")
print("----------------")

for record in valid_records:
    print(record)

print("\nTotal valid records:", len(valid_records))
print("Malformed lines:", malformed_count)
print("Failed login attempts:", failed_logins)
