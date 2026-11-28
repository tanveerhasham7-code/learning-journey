# Lab 04 — Windows Defender Firewall Inspection

## Objective
Inspect Windows Defender Firewall profile status, enabled inbound rules, logging configuration, and the firewall service using read-only PowerShell commands.

## Environment
- Windows 11 Pro (user-reported system)
- PowerShell run as Administrator
- Inspection only; no firewall rules or settings were changed.

## Results

### Firewall profiles
All three profiles—Domain, Private, and Public—were enabled. Their displayed default inbound and outbound actions were `NotConfigured`.

### Enabled inbound rules
The inspection returned 209 enabled inbound rules with the action `Allow` and 2 with the action `Block`. These are rule counts, not a count of open ports.

Both enabled inbound Block rules were named `Packet Tracer Executable` and applied to the Public profile.

### Firewall logging
For Domain, Private, and Public profiles, both `LogAllowed` and `LogBlocked` were `False`. The configured log path was:

`%systemroot%\system32\LogFiles\Firewall\pfirewall.log`

Because logging was disabled in the displayed configuration, this inspection does not establish that the file contains records.

### Firewall service
The `MpsSvc` service was `Running` with startup type `Automatic`.

## Evidence screenshots

### Firewall profile configuration
![Firewall profile status and default actions](../screenshort/lab-04/Screenshot%202026-11-28%20210237.png)

### Enabled inbound rule actions
![Enabled inbound rule counts](../screenshort/lab-04/Screenshot%202026-11-28%20210442.png)

### Firewall logging configuration
![Firewall logging configuration](../screenshort/lab-04/Screenshot%202026-11-28%20210535.png)

## Conclusion
The three firewall profiles were enabled and the Windows Defender Firewall service was running. The review also identified two Public-profile inbound Block rules for Packet Tracer Executable and found that allowed/blocked traffic logging was disabled for all profiles. No configuration changes were made.

## SOC relevance
This exercise practices a basic endpoint firewall review: checking profile state, reviewing inbound rule actions, noting logging visibility, and verifying the firewall service. In a real investigation, rule details and applicable conditions should be reviewed before drawing conclusions about reachable services.
