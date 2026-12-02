# Lab 13 — Windows Security Hardening Review

## Objective
Review the Windows endpoint's basic security posture and identify areas that may need hardening, without changing security settings during the review.

## Environment
- Operating system: Windows 11 Pro
- Build: 26300
- Review type: Read-only configuration review
- Evidence: No screenshots or exact status values were retained for this report.

## Review activities performed
The following areas were opened and reviewed during the lab:

1. Windows Update status
2. Windows Defender Firewall network profiles
3. Microsoft Defender Antivirus status and real-time protection
4. Local Administrators group membership using PowerShell
5. Sign-in / screen-lock options
6. Device encryption or BitLocker availability/status

The review steps were completed. However, the individual settings and command output were not recorded in the conversation, so their actual state cannot be verified from this report.

## Findings register

| Control | Review completed | Recorded status |
|---|---:|---|
| Windows Update | Yes | Not recorded |
| Firewall — Domain profile | Yes | Not recorded |
| Firewall — Private profile | Yes | Not recorded |
| Firewall — Public profile | Yes | Not recorded |
| Microsoft Defender / real-time protection | Yes | Not recorded |
| Local Administrators membership | Yes | Not recorded |
| Screen-lock / sign-in requirement | Yes | Not recorded |
| Device encryption / BitLocker | Yes | Not recorded |

**Important:** “Not recorded” does not mean enabled, disabled, or unavailable. No configuration changes were made as part of this review.

## Safe hardening recommendations
- Install supported Windows and security updates after reviewing the update status and choosing an appropriate maintenance window.
- Keep Microsoft Defender real-time protection enabled and investigate any warnings shown in Windows Security.
- Keep firewall protection enabled for all applicable network profiles; review rules before changing them.
- Limit membership of the local Administrators group to accounts that require administrative access.
- Require sign-in after the device is locked or resumes, using an appropriate timeout.
- If the device supports BitLocker/device encryption, protect the recovery key securely and verify recovery access before enabling encryption.
- Recheck each control after any approved remediation and record the observed state.

## Limitations
- Exact values, member names, warnings, and command output were not captured.
- No screenshots were retained for this report.
- This report documents the review workflow, not a verified pass/fail security assessment.

## Completion
The review steps were performed without changing settings. The report is complete as a record of the activity, but the findings remain **Not recorded** until the observed values are added.
