# Lab 01 — Python Setup

<badge>Performed and verified</badge>

## Objective

Install and verify Python 3, create a PyCharm project with an isolated virtual environment, run a basic Python script, and record the interpreter and package-tool versions.

## Environment

| Item | Recorded value |
|---|---|
| Operating system | Windows 11 Pro (build 26300.9974 as shown in the terminal screenshot) |
| Python | 3.14.2 |
| IDE | PyCharm |
| Project | `python-cybersecurity-lab1` |
| Virtual environment | `.venv` |
| pip | 25.1.1 |

## Procedure

1. Verified the installed Python version with `python --version`.
2. Created the `python-cybersecurity-lab1` project in PyCharm.
3. Selected **New Virtualenv** and configured the project interpreter using Python 3.14.2.
4. Created `hello.py` in the project.
5. Added and executed this code:

   ```python
   print("Hello, Cybersecurity!")
   ```

6. Confirmed the script printed `Hello, Cybersecurity!` and finished with exit code 0.
7. Checked the Python version from the PyCharm terminal: `Python 3.14.2`.
8. Checked pip: `pip 25.1.1`.
9. Confirmed the active interpreter path:

   ```text
   C:\Users\hp\PycharmProjects\python-cybersecurity-lab1\.venv\Scripts\python.exe
   ```

10. Ran a final environment test:

   ```text
   Python environment is ready for cybersecurity labs!
   ```

## Results and interpretation

- Python 3.14.2 was available and executable.
- PyCharm successfully ran `hello.py`.
- The project used its own `.venv` interpreter rather than relying on an unverified global interpreter path.
- pip 25.1.1 was available inside the virtual environment.
- The final verification command printed the expected message.

The `.venv` folder isolates project packages from other Python projects. This helps keep future cybersecurity lab dependencies organized and reduces package-version conflicts.

## Evidence

The screenshots below are the evidence uploaded for this lab.

### Python script and successful execution

![PyCharm hello.py with successful output](../screenshort/lab-01/Screenshot%202026-12-02%20165800.png)

### Python installation version

![Python 3.14.2 version check](../screenshort/lab-01/Screenshot%202026-12-02%20164540.png)

### PyCharm terminal version check

![Python version inside the project terminal](../screenshort/lab-01/Screenshot%202026-12-02%20165934.png)

### Virtual environment interpreter and final test

![Virtual environment interpreter path and successful final test](../screenshort/lab-01/Screenshot%202026-12-02%20170249.png)

## Scope and data safety

This was a local setup exercise on the user's own Windows computer. No external systems, production logs, credentials, or personal datasets were used.

## Limitations

This lab verifies the Python installation, project interpreter, virtual environment, pip availability, and execution of a basic script. It does not yet test cybersecurity functionality or third-party security packages; those are covered in later practical labs.

## Status

- [x] Planned
- [x] Performed
- [x] Tested
- [x] Evidence captured
- [x] Reviewed
- [x] Published
