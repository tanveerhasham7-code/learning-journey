# Lab 06 — SHA-256 File Integrity

## Objective

Learn how to calculate a SHA-256 hash for a file and use it to detect whether the file content has changed.

## Environment and files

- Python 3
- PyCharm
- Python standard-library `hashlib` module
- Test file: `integrity_sample.txt`
- Script: [`lab06_sha256_integrity.py`](../screenshort/lab-06/lab06_sha256_integrity.py)

## Practical work

1. Created a harmless text file named `integrity_sample.txt`.
2. Read the file in binary mode (`rb`) and calculated its SHA-256 digest using `hashlib.sha256()`.
3. Modified the sample file and calculated its hash again.
4. Compared the current hash with the original hash.
5. The verification reported **File has been modified!** when the hashes did not match.

## Result

The test demonstrated that changing the file content changes its SHA-256 digest. Comparing a trusted original hash with a newly calculated hash can therefore help detect unexpected file modifications.

## Evidence

### Initial SHA-256 calculation

![Initial SHA-256 calculation](../screenshort/lab-06/Screenshot%202026-12-03%20075150.png)

### Recalculated hash after modifying the file

![Recalculated SHA-256 hash](../screenshort/lab-06/Screenshot%202026-12-03%20075331.png)

### Integrity verification result

![Integrity verification result](../screenshort/lab-06/Screenshot%202026-12-03%20080042.png)

## Skills practiced

- Using Python's `hashlib` module
- Reading files in binary mode
- Calculating SHA-256 hashes
- Comparing hashes to detect file changes
- Basic file-integrity verification

## Security note

SHA-256 hashing is not encryption. It does not hide or recover file contents. Integrity verification is meaningful only when the original hash is obtained from a trusted source and protected from unauthorized modification.
