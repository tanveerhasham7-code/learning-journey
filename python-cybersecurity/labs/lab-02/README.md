# Lab 02 — Input Validation

## Lab details
- **Lab number/title:** Lab 02 — Input Validation
- **Date performed:** 2026-12-02
- **Python version:** Python 3.14.2 (from the setup verified in Lab 01)
- **Operating system:** Windows 11 Pro
- **Editor/project:** PyCharm; local Python cybersecurity lab project
- **Virtual environment:** A `.venv` was created during Lab 01; use for this lab was not separately recorded.
- **Objective:** Accept a port number and reject letters, negative values, zero and values above 65535.

## Scope and authorization
This was a local Python programming exercise run on the user's own computer in PyCharm. No external systems, network scans or production data were involved.

## Theory
Input validation checks whether data entered by a user has the expected type and falls within an allowed range. TCP and UDP port numbers are in the range 1–65535. The script first uses Python's `str.isdigit()` method to check that the input contains digits, then converts it to an integer and checks the permitted range.

## Procedure

The following code was entered and run in `lab02_input_validation.py`:

```python
port = input("Enter a port number: ")

if port.isdigit():
    port = int(port)

    if 1 <= port <= 65535:
        print("Valid port number!")
    else:
        print("Invalid port number!")
else:
    print("Invalid input! Please enter numbers only.")
```

The program was run separately with the following inputs.

## Results

| Test input | Expected and reported result | Validation |
|---|---|---|
| `80` | `Valid port number!` | Accepted valid port |
| `abc` | `Invalid input! Please enter numbers only.` | Letters rejected |
| `-1` | `Invalid input! Please enter numbers only.` | Negative value rejected by `isdigit()` |
| `0` | `Invalid port number!` | Zero rejected by the range check |
| `65536` | `Invalid port number!` | Value above the maximum rejected |
| `65535` | `Valid port number!` | Maximum valid port accepted |

All six test cases were run by the learner and reported as completed. The outputs above are the expected outputs for the supplied code and the results confirmed during the step-by-step test.

## What the results mean
- The script accepts a numeric port within the inclusive range 1–65535.
- Alphabetic input and a negative number are rejected before integer conversion because `isdigit()` returns `False` for those strings.
- Zero and numbers greater than 65535 are rejected by the range condition.
- The test at 65535 confirms that the upper boundary is included.

## Data safety
- **Synthetic or authorized data used:** Only manually entered test values; no external or production data.
- **Secrets removed:** No secrets were used.
- **Personal/sensitive data removed:** No personal data was collected.
- **Original evidence preserved:** No screenshot evidence for Lab 02 was provided or linked at the time this report was published.

## Evidence

The learner uploaded six screenshots to the Lab 02 evidence folder. They are linked below so the code and test-run evidence can be reviewed alongside this report.

### Screenshots

![Lab 02 evidence 1](../screenshort/lab-02/Screenshot%202026-12-02%20172239.png)

![Lab 02 evidence 2](../screenshort/lab-02/Screenshot%202026-12-02%20172324.png)

![Lab 02 evidence 3](../screenshort/lab-02/Screenshot%202026-12-02%20172419.png)

![Lab 02 evidence 4](../screenshort/lab-02/Screenshot%202026-12-02%20172544.png)

![Lab 02 evidence 5](../screenshort/lab-02/Screenshot%202026-12-02%20172638.png)

![Lab 02 evidence 6](../screenshort/lab-02/Screenshot%202026-12-02%20172731.png)

- **Evidence folder:** [Lab 02 screenshots](../screenshort/lab-02/)
- **What it demonstrates:** The learner's program and input-validation test runs.
- **Sanitized:** Review screenshots before any future public sharing to ensure no unrelated personal information is visible.

## Limitations and false positives
- `str.isdigit()` accepts digit characters only; it rejects a leading minus sign and also rejects decimal notation and input containing spaces.
- This simple exercise validates the numeric range only. It does not determine whether a port is actually open, listening or permitted by a firewall.
- A valid port number does not by itself indicate that a service is safe.

## Troubleshooting and cleanup
No errors or troubleshooting steps were reported during the test sequence. No temporary network resources or files were created by this exercise.

## Learning reflection
This lab demonstrated how to validate user input before converting it to an integer, and how to enforce a numeric boundary with a comparison. Testing both invalid values and the maximum valid boundary helps confirm that the validation behaves as intended.

## Status
- [x] Planned
- [x] Performed
- [x] Tested
- [x] Evidence captured
- [x] Reviewed
- [x] Published

**Evidence note:** The practical tests were completed, but a screenshot has not yet been linked. Add sanitized screenshots to the lab's evidence folder if/when they are uploaded.
