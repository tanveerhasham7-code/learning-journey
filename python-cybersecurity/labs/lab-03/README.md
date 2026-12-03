# Lab 03 — Event Counters

## Lab details
- **Track:** Python for Cybersecurity
- **Lab:** 03 of 16
- **Status:** Performed and tested
- **Environment:** Python 3.14.2 with PyCharm on Windows 11 Pro
- **Data:** Synthetic login-event records created specifically for this exercise

## Objective
Build a small Python program that counts successful and failed login events, groups events by username, and explains why event counts alone cannot confirm an attack.

## Concepts practised
- Python lists and dictionaries
- `for` loops
- Conditional statements (`if` / `elif`)
- Counters and dictionary updates
- Reading simple security-event summaries carefully

## Procedure performed
1. Created seven synthetic login-event dictionaries. Each record contains a username and an event type.
2. Printed the supplied events to review the input data.
3. Used separate counters to count `success` and `failed` events.
4. Used a dictionary to count the number of events associated with each username.
5. Added a security-analysis note explaining that high failure counts are only a review signal and require more context.

## Results

### Event-type summary

| Event type | Count |
|---|---:|
| Successful logins | 3 |
| Failed logins | 4 |
| **Total events** | **7** |

### Events by username

| Username | Events |
|---|---:|
| ali | 3 |
| ahmad | 2 |
| sara | 2 |

The totals match the seven synthetic records: three successful events and four failed events.

## Security analysis and limitations
A high number of failed logins for an account can be suspicious and may justify further investigation. However, a counter does not establish that an attack occurred. It does not show when the events happened, where they came from, whether they were part of one session, or whether any access succeeded afterward.

A real SOC investigation would correlate timestamps, source IP addresses, device and location context, authentication outcomes, surrounding activity, and relevant identity-provider or endpoint logs. The records in this lab are synthetic and contain no real user or production data.

## Evidence
The screenshot below was found in the Lab 03 evidence folder. The Python script is also stored alongside the evidence.

![Lab 03 — Event Counters execution](https://raw.githubusercontent.com/tanveerhasham7-code/learning-journey/main/python-cybersecurity/labs/screenshort/lab-03/Screenshot%202026-12-03%20070158.png)

- [View Lab 03 screenshot folder](../screenshort/lab-03/)
- [View the Python script](../screenshort/lab-03/lab03_event_counters.py)

## Learning outcome
Completed a basic login-event counter and username summary using Python dictionaries, loops, and conditions. Also learned to distinguish a suspicious indicator from a confirmed security incident.

## Status
- [x] Lab performed
- [x] Code executed and expected counts verified
- [x] Security limitations documented
- [x] Screenshot evidence linked
- [x] Report published
