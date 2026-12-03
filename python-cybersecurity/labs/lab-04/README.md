# Lab 04 — Functions and Modules

## Objective
Practice writing reusable Python functions, passing parameters, returning values, and importing built-in modules. The examples use synthetic login data and demonstrate how small helper functions can support defensive security scripts.

## Environment
- Language: Python
- Editor: PyCharm
- Script: `lab04_functions_modules.py`

## Tasks performed

1. **Create and call a function** — `display_message()` prints a welcome message.
2. **Use parameters** — `check_login(username, status)` displays a username and its sample login status.
3. **Return a value** — `count_failed_logins(events)` counts entries marked `failed` and returns the total.
4. **Import a module** — Python's `random` module generates a sample four-digit alert ID.
5. **Use date and time** — Python's `datetime` module adds the current report time to a sample security report.
6. **Combine functions** — `create_security_report()` labels three or more failed attempts as suspicious for review in this exercise.
7. **Run final checks** — tested the functions with sample usernames and synthetic login events.

## Test results

| Test | Expected result |
|---|---|
| Display message | Both welcome messages print |
| Login display | Sample usernames and statuses print |
| Failed-login counter | Three failures in the first sample list |
| Alert ID | A random number from 1000 to 9999 |
| Security report | 4 failed attempts: Suspicious Activity; 1: Normal Activity |
| Final test list | 3 failed attempts are counted |

The alert ID is generated with `random` for learning only. It is not a secure token or password generator. The failed-attempt threshold is a simple demonstration rule, not proof that an account was attacked; a real SOC investigation needs timestamps, source IPs, surrounding events and account context.

## Evidence

The uploaded screenshot is embedded below.

![Lab 04 — Functions and Modules: PyCharm output](https://raw.githubusercontent.com/tanveerhasham7-code/learning-journey/main/python-cybersecurity/labs/screenshort/lab-05/Screenshot%202026-12-03%20072249.png)

The script and screenshot are currently stored in the repository's `screenshort/lab-05` directory, although the script is named for Lab 04. The screenshot is embedded from its actual uploaded location.

- [View the Python script](../screenshort/lab-05/lab04_functions_modules.py)
- [View the evidence folder](../screenshort/lab-05/)

## Learning outcome
This lab provided practice with defining functions, using parameters, returning values, importing standard-library modules, and combining these concepts in a small synthetic login-reporting example.

## Status
- [x] Practical steps run in PyCharm
- [x] Final test section executed
- [x] Screenshot evidence uploaded and embedded
- [x] Script uploaded
