# Lab 08 — Regex Log Parser

## Objective

Build a beginner-friendly Python log parser using regular expressions (`re`). The parser extracts selected fields from synthetic authentication log entries and identifies malformed lines.

## Tools and files

- Python 3
- PyCharm
- Python standard-library `re` module
- [Parser script](../screenshort/lab-08/lab08_regex_log_parser.py)
- [Synthetic input log](../screenshort/lab-08/sample_auth.log)

## Practical work

The sample file contains six lines: five structured authentication events and one deliberately malformed line (`INVALID LOG RECORD`).

The parser uses a compiled regular expression with named capture groups to extract:

- Timestamp
- Severity level
- Username
- Action
- Login status
- IP address

Each line is checked with `fullmatch()`. Matching lines are stored as records; lines that do not match are counted as malformed. The script also counts records whose status is `failed`.

## Observed result

The uploaded run screenshot shows the parser output. For the supplied sample log, the expected summary is:

- Valid records: **5**
- Malformed lines: **1**
- Failed login attempts: **3**

## Security learning

A regular expression can help normalize text logs into fields that are easier to search and investigate. Malformed records should be retained or reviewed rather than silently discarded, because unexpected formats can indicate logging changes, corruption or incomplete data. A failed-login count is a triage signal only; it does not by itself prove malicious activity.

The log entries and IP addresses in this exercise are synthetic documentation examples, not real user activity.

## Evidence

![Lab 08 Regex Log Parser execution output](../screenshort/lab-08/Screenshot%202026-12-09%20223731.png)

## Skills practiced

- Python regular expressions with named capture groups
- Reading text files safely
- Validating complete log-line formats
- Extracting structured fields
- Counting malformed records and failed logins
- Interpreting basic authentication-log signals
