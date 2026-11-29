# Lab 10 — Group Policy Security Review

## Objective

Inspect Local Group Policy availability, review selected account and security policy areas, identify applied Group Policy Objects (GPOs), and generate an HTML Group Policy Results report. The purpose is to understand how Windows policy settings can affect endpoint security without changing the system configuration.

## Environment

- Operating system: Windows 11 Pro
- Tools: Local Group Policy Editor (`gpedit.msc`), Command Prompt / PowerShell
- Scope: Read-only inspection and report generation
- Policy changes: None intentionally made

## Activities performed

### 1. Verify Local Group Policy Editor

Opened the Run dialog and launched:

```text
gpedit.msc
```

This checks whether the Local Group Policy Editor is available on the Windows edition.

### 2. Review applied user and computer policies

Ran:

```powershell
gpresult /r
```

This command displays a Resultant Set of Policy (RSoP) summary, including user and computer policy information and applied GPOs.

### 3. Inspect Password Policy

Navigated to:

```text
Computer Configuration
  → Windows Settings
    → Security Settings
      → Account Policies
        → Password Policy
```

Reviewed the available password-policy settings without modifying them.

### 4. Inspect Account Lockout Policy

Navigated to:

```text
Computer Configuration
  → Windows Settings
    → Security Settings
      → Account Policies
        → Account Lockout Policy
```

Reviewed account-lockout policy options without changing their values.

### 5. Inspect Audit Policy

Navigated to:

```text
Computer Configuration
  → Windows Settings
    → Security Settings
      → Local Policies
        → Audit Policy
```

Reviewed the available audit-policy categories. No audit setting was intentionally changed.

### 6. Inspect Microsoft Defender policy area

Navigated to:

```text
Computer Configuration
  → Administrative Templates
    → Windows Components
      → Microsoft Defender Antivirus
```

Reviewed the Defender policy area, including the policy named **Turn off Microsoft Defender Antivirus**. No policy was changed.

### 7. Inspect Windows Update policy area

Navigated to:

```text
Computer Configuration
  → Administrative Templates
    → Windows Components
      → Windows Update
```

Reviewed the available Windows Update policy settings without changing them.

### 8. Review computer-scope Group Policy results

Ran:

```powershell
gpresult /scope computer /r
```

This command displays the computer-scope Group Policy summary, including applied GPO information where available.

### 9. Generate an HTML Group Policy report

Ran:

```powershell
gpresult /h "$env:USERPROFILE\Desktop\Lab10-GPResult.html"
```

The command generates an HTML report on the Desktop. Such reports can contain usernames, computer names, domain details, and policy configuration information; they should be reviewed and sanitized before sharing publicly.

### 10. Review the generated report

Opened `Lab10-GPResult.html` and reviewed the computer details, user details, applied Group Policy Objects, and security-settings sections.

## Screenshot evidence

The following eight screenshot files were found in the repository's Lab 10 screenshot folder and linked below. The images are linked as the uploaded evidence set; the exact text or values shown inside each image have not been transcribed into this report. Therefore, no specific policy values or applied-GPO names are claimed.

### Screenshot 1

![Lab 10 evidence 1](../screenshort/lab-10/Screenshot%202026-11-29%20204253.png)

### Screenshot 2

![Lab 10 evidence 2](../screenshort/lab-10/Screenshot%202026-11-29%20204315.png)

### Screenshot 3

![Lab 10 evidence 3](../screenshort/lab-10/Screenshot%202026-11-29%20204449.png)

### Screenshot 4

![Lab 10 evidence 4](../screenshort/lab-10/Screenshot%202026-11-29%20204559.png)

### Screenshot 5

![Lab 10 evidence 5](../screenshort/lab-10/Screenshot%202026-11-29%20204627.png)

### Screenshot 6

![Lab 10 evidence 6](../screenshort/lab-10/Screenshot%202026-11-29%20204948.png)

### Screenshot 7

![Lab 10 evidence 7](../screenshort/lab-10/Screenshot%202026-11-29%20205152.png)

### Screenshot 8

![Lab 10 evidence 8](../screenshort/lab-10/Screenshot%202026-11-29%20205252.png)

[Open the Lab 10 screenshot folder](../screenshort/lab-10/)

## Findings and limitations

- The Local Group Policy Editor was opened and the listed policy areas were inspected.
- User-scope and computer-scope Group Policy result commands were run.
- An HTML Group Policy Results report was generated and reviewed.
- No policy values, GPO names, or specific audit outcomes are asserted because their exact values were not recorded in the lab notes.
- No policy configuration was intentionally changed.
- The generated HTML report is not embedded in this repository because it may contain identifying system information.

## Safety

This lab focused on inspection and reporting. Avoid changing security policies on a working computer without understanding the impact, recording the original value, and having a rollback plan. Keep Group Policy reports private until sensitive host and account details have been reviewed and redacted.

## SOC relevance

Group Policy helps administrators enforce consistent endpoint security settings. A SOC Level 1 analyst can use GPO context to understand password controls, account lockout, audit coverage, Defender configuration, and update policies during endpoint triage. Group Policy Results can help identify which policies apply to a computer or user, but findings should be verified against the actual policy output and endpoint state.

## Result

The Group Policy inspection workflow and HTML report generation were completed. The uploaded screenshot evidence is linked above. Specific policy values are intentionally left unreported where they were not captured in the lab notes.
