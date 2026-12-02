# Windows Administration & Security

A cybersecurity-focused notebook for Windows administration, endpoint defense, identity management, monitoring and practical labs.

> Portfolio honesty: these are learning notes and lab instructions. Mark a lab complete only after you perform it, verify the result and add your own evidence.

## Learning outcomes
- Understand Windows architecture, editions, accounts, services, registry and NTFS.
- Manage local users, groups and file permissions using supported tools.
- Use PowerShell for system inventory and defensive administration.
- Investigate Windows events and build a basic timeline.
- Inspect Windows Defender Firewall and Microsoft Defender Antivirus.
- Understand UAC, Group Policy, Active Directory, DNS and Kerberos.
- Apply and verify a safe Windows hardening baseline.

## Recommended lab setup
Use a Windows 10/11 virtual machine with snapshots. For advanced Active Directory practice, add a separate Windows Server Evaluation VM and a Windows client on an isolated internal/host-only virtual network.

## Study chapters
1. [Windows fundamentals](01-windows-fundamentals.md)
2. [Accounts, groups and authentication](02-accounts-groups-authentication.md)
3. [NTFS permissions](03-ntfs-permissions.md)
4. [PowerShell](04-powershell.md)
5. [Processes, services and scheduled tasks](05-processes-services-tasks.md)
6. [Windows networking](06-windows-networking.md)
7. [Event Viewer and logging](07-event-viewer-logging.md)
8. [Windows Defender Firewall](08-windows-firewall.md)
9. [Microsoft Defender](09-microsoft-defender.md)
10. [Registry, UAC and security controls](10-registry-uac-security-controls.md)
11. [Group Policy](11-group-policy.md)
12. [Active Directory](12-active-directory.md)
13. [Windows hardening](13-windows-hardening.md)
14. [Incident triage](14-incident-triage.md)
15. [Practical labs](15-practical-labs.md)
16. [Troubleshooting](16-troubleshooting.md)
17. [Checklist, glossary and resources](17-checklist-glossary-resources.md)
18. [Lab report template](LAB-REPORT-TEMPLATE.md)

## Completed practical labs

- [x] [Lab 01 — Windows System Baseline](lab/lab-01/README.md) — Performed system inventory using `winver`, CMD and PowerShell, with practical screenshots embedded in the report.
- [x] [Lab 02 — Local Accounts and Groups](lab/lab-02/README.md) — Reviewed local users and groups, checked Administrators membership, created and verified a temporary standard account, and ran controlled privilege checks.
- [x] [Lab 03 — User Account Control (UAC) and Windows Privilege Checks](lab/lab-03/README.md) — Reviewed UAC settings and registry values, inspected local group membership, compared elevated and standard sessions, and documented the privilege boundary.
- [x] [Lab 04 — Windows Defender Firewall Inspection](lab/lab-04/README.md) — Inspected firewall profiles, enabled inbound rule actions, logging configuration and the firewall service using read-only commands, with screenshots recorded in the report.
- [x] [Lab 05 — Processes and Services](lab/lab-05/README.md) — Enumerated processes and services, reviewed three selected Windows services and their purpose, state and startup type, and checked the number of running services using PowerShell, with screenshots embedded in the report.
- [x] [Lab 06 — Network Configuration](lab/lab-06/README.md) — Inspected adapter/IP configuration and DNS client settings, performed a DNS lookup and tested TCP connectivity to HTTPS port 443 using PowerShell, with screenshots embedded in the report.
- [x] [Lab 07 — Event Viewer and Windows Event Logs](lab/lab-07/README.md) — Reviewed System, Application and Security logs in Event Viewer, queried recent events with PowerShell and prepared a basic event timeline, with screenshots embedded in the report.
- [x] [Lab 08 — Windows Defender Firewall Review](lab/lab-08/README.md) — Reviewed firewall profile configuration, identified the active Wi-Fi network as Public with Internet connectivity, and inspected enabled inbound rules using read-only PowerShell queries, with screenshots embedded in the report.
- [x] [Lab 09 — Microsoft Defender Status Review](lab/lab-09/README.md) — Performed Defender status and preference checks, reviewed Protection History, checked for updates, and ran a Quick Scan. Screenshots were intentionally omitted; exact command outputs and status values were not recorded.
- [x] [Lab 10 — Group Policy Security Review](lab/lab-10/README.md) — Inspected password, account-lockout, audit, Defender and Windows Update policy areas; reviewed user/computer Group Policy results; generated and reviewed an HTML report. Uploaded screenshots are linked in the lab report.
- [x] [Lab 11 — Active Directory Design](lab/lab-11/README.md) — Designed a fictional OU hierarchy, sample users, role-based security groups, access permissions and privileged-account separation. This was a design exercise only; no live Active Directory was configured, and screenshots were intentionally omitted.
- [x] [Lab 12 — Active Directory Domain Services (AD DS) Deployment](lab/lab-12/README.md) — Built a legacy Windows Server 2008 domain-controller lab for the fictional `cybertech.local` domain, configured a Windows Pro client to use the server for DNS, performed the domain-join and domain sign-in workflow, and ran verification commands. Command outputs and screenshots were not retained; the report records this limitation and highlights the security risks of the unsupported server and NAT networking.
- [x] [Lab 13 — Windows Security Hardening Review](lab/lab-13/README.md) — Reviewed Windows Update, firewall profiles, Defender, local Administrators, sign-in/screen-lock settings and device encryption. No settings were changed; exact statuses and outputs were not retained, so the report marks findings as Not recorded.

## Evidence folders
Save sanitized screenshots in windows-security/evidence/lab-01-system-baseline, lab-02-accounts, lab-03-permissions, lab-04-powershell, lab-05-logging, lab-06-firewall, lab-07-defender and so on. Never include passwords, personal data or licence keys.

## Final project
Build a Windows endpoint security baseline report containing system inventory, account review, NTFS test, network configuration, firewall and Defender status, event-log review, hardening checklist, evidence and a remediation plan.

## Progress
- [ ] Study the chapters
- [ ] Perform the practical labs in an isolated VM
- [ ] Capture and sanitize evidence
- [ ] Complete and review the final project
