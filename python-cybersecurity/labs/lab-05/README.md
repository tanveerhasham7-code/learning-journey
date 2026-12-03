# Lab 05 — File Handling

## Objective

Practice reading a security log file, handling a missing-file error safely, counting login events, and writing a separate summary report.

## Lab environment

- Language: Python
- IDE: PyCharm
- Data: Synthetic security log records created for this exercise
- Main script: `lab05_file_handling.py`

## Files and evidence

- [Python script](../screenshort/lab05/lab05_file_handling.py)
- [Synthetic input log](../screenshort/lab05/sample_security.log)
- [Generated summary](../screenshort/lab05/security_summary.txt)

## Tasks performed

1. Created a synthetic log file containing five login events.
2. Read the file using `open()` with read mode and a `with` statement.
3. Used `try/except FileNotFoundError` to handle a missing log file without an unhandled crash.
4. Counted `LOGIN_SUCCESS` and `LOGIN_FAILED` records.
5. Wrote the results to a separate `security_summary.txt` file, leaving the source log unchanged.

## Verified result

The uploaded summary file contains:

```text
SECURITY LOG SUMMARY
====================
Total log records: 5
Successful logins: 2
Failed logins: 3
```

## Screenshot evidence

The following screenshots were uploaded to the repository as Lab 05 evidence.

![Lab 05 evidence — 1](../screenshort/lab05/Screenshot%202026-12-03%20073944.png)

![Lab 05 evidence — 2](../screenshort/lab05/Screenshot%202026-12-03%20074117.png)

![Lab 05 evidence — 3](../screenshort/lab05/Screenshot%202026-12-03%20074307.png)

## Skills practiced

- File reading with `open()` and `with`
- Exception handling with `FileNotFoundError`
- Iterating through log records
- Counting successful and failed login events
- Writing a separate text report
- Working with synthetic security logs

## Security note

All records used in this lab are synthetic. Real production logs may contain sensitive information and should be sanitized before being shared publicly.

## Status

**Completed** — the script, synthetic input log, generated summary, and screenshot evidence are present in the repository.
