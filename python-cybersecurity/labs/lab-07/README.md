# Lab 07 — CSV Security Log Analysis

## Objective
Use Python's built-in `csv` module to read structured security events, count successful and failed login attempts, and identify accounts with repeated failures for further review.

## Lab environment
- Language: Python
- IDE: PyCharm
- Input: `security_events.csv`
- Data: Synthetic login events created for this exercise

## Practical work completed
1. Created a CSV file with timestamp, username, event, and status columns.
2. Read the CSV records with `csv.DictReader`.
3. Counted successful and failed login events.
4. Grouped failed login attempts by username.
5. Displayed a warning when an account had two or more failed attempts.

## Results
The six synthetic records produced:
- Successful logins: **3**
- Failed logins: **3**
- Total events: **6**
- Ahmad: **2** failed attempts
- Ali: **1** failed attempt

The script flags Ahmad for review because the sample contains multiple failed attempts. This is an investigation lead, not proof of compromise or a confirmed brute-force attack.

## Files
- [Python analysis script](../screenshort/lab-07/lab07_csv_log_analysis.py)
- [Synthetic CSV input](../screenshort/lab-07/security_events.csv)

## Evidence

The screenshot below shows the practical execution evidence uploaded for this lab.

![Lab 07 — CSV Security Log Analysis](../screenshort/lab-07/Screenshot%202026-12-09%20082327.png)

## Skills practiced
- Reading structured CSV data with `csv.DictReader`
- Iterating through records
- Conditional logic and counters
- Using dictionaries to group events by username
- Identifying repeated failed logins for defensive triage

## Security note
Repeated failed logins should be correlated with timestamps, source information, account context, and other telemetry before drawing conclusions. This lab uses synthetic data only and does not access real user accounts or production logs.
