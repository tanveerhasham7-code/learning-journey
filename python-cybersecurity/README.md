# Python for Cybersecurity

A defensive Python notebook for cybersecurity students, covering programming foundations, automation, log analysis, networking, integrity checking, testing and practical labs.

> These notes and sample scripts are learning material, not proof that the labs have been performed. Mark a lab complete only after you run it, understand the result and add your own sanitized evidence.

## Learning outcomes
- Write Python programs with variables, conditions, loops, functions and data structures.
- Handle files, exceptions, modules, packages and virtual environments.
- Parse text, CSV, JSON and logs.
- Use operating-system information, command-line arguments and subprocess safely.
- Understand sockets, DNS, TCP/UDP, HTTP and APIs.
- Apply SHA-256 and HMAC correctly; understand password-storage principles.
- Build defensive tools for integrity checks, event summaries and IOC matching.
- Test, document and safely maintain scripts.

## Chapters
1. [Python and cybersecurity overview](01-overview.md)
2. [Setup and environment](02-setup.md)
3. [Syntax, variables and data types](03-basics.md)
4. [Conditions and loops](04-control-flow.md)
5. [Strings and data structures](05-data-structures.md)
6. [Functions and modules](06-functions.md)
7. [Files, paths and exceptions](07-files.md)
8. [Packages, pip and virtual environments](08-packages.md)
9. [CLI and subprocess](09-cli.md)
10. [Regex and log analysis](10-logs-regex.md)
11. [CSV and JSON](11-structured-data.md)
12. [Operating-system automation](12-os-automation.md)
13. [Networking and sockets](13-networking.md)
14. [HTTP, APIs and web security](14-http-apis.md)
15. [Hashing and cryptography](15-crypto.md)
16. [Defensive automation patterns](16-defensive-automation.md)
17. [Testing, debugging and quality](17-testing.md)
18. [16 practical labs](18-practical-labs.md)
19. [Capstone project](19-capstone.md)
20. [Checklist and resources](20-resources.md)
21. [Lab report template](LAB-REPORT-TEMPLATE.md)

## Practical lab reports

- [Lab 01 — Python Setup](labs/lab-01/README.md) — Python 3.14.2, PyCharm project, isolated `.venv`, pip verification, successful `hello.py` execution, and linked screenshots.
- [Lab 02 — Input Validation](labs/lab-02/README.md) — validates numeric port input and rejects letters, negative values, zero and values above 65535; six test cases completed with linked screenshot evidence.
- [Lab 03 — Event Counters](labs/lab-03/README.md) — counts synthetic successful and failed logins, summarizes events by username, and documents why counts alone do not prove an attack; screenshot and script linked.
- [Lab 04 — Functions and Modules](labs/lab-04/README.md) — practices reusable functions, parameters, return values, and Python's `random` and `datetime` modules using synthetic login examples; screenshot embedded in the report.
- [Lab 05 — File Handling](labs/lab-05/README.md) — reads synthetic security logs, handles missing-file errors, counts successful and failed logins, and writes a separate summary report; three screenshots embedded in the report.
- [Lab 06 — SHA-256 File Integrity](labs/lab-06/README.md) — calculates SHA-256 hashes, compares the original and modified file hashes, and documents the integrity verification with three embedded screenshots.
- [Lab 07 — CSV Security Log Analysis](labs/lab-07/README.md) — reads synthetic CSV login events, counts successful and failed attempts, groups failures by username, and embeds the practical screenshot.
- [Lab 08 — Regex Log Parser](labs/lab-08/README.md) — extracts timestamp, severity, username, action, status and IP fields from synthetic authentication logs; counts malformed lines and failed logins, with screenshot evidence embedded in the report.

## Safe lab rules
Use your own computer or disposable VM. Network exercises must target localhost, your own lab VMs or systems for which you have explicit permission. Use synthetic logs and test files. Do not scan public ranges, brute-force accounts, deploy malware, bypass access controls or collect other people's data.

## Sample scripts
- scripts/file_integrity.py — SHA-256 manifest for a dedicated lab folder.
- scripts/log_summary.py — summarizes synthetic CSV events.
- scripts/ioc_matcher.py — matches supplied test indicators to synthetic events.
- scripts/system_inventory.py — collects minimal local system details.

Never publish passwords, API tokens, private keys, production logs, personal data or sensitive network details. Use the lab report template and add evidence only after doing the work.
