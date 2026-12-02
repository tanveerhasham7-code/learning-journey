# Lab 11 — Active Directory Design

## Objective
Design a fictional company Active Directory structure using organizational units (OUs), role-based security groups and least-privilege access. This is a planning exercise, not a live Active Directory deployment.

## Scope and environment
- Fictional organization: CyberTech Solutions
- Departments: IT, HR, Finance and Security
- Work performed: documented the OU hierarchy, sample fictional users, role-based groups, access design and privileged-account separation.
- Evidence: design notes were completed. Screenshots were intentionally omitted at the user's request.

## Proposed OU hierarchy
```text
CyberTech Solutions
├── Users
│   ├── IT
│   ├── HR
│   ├── Finance
│   └── Security
├── Workstations
└── Servers
```

## Sample fictional users
| Department | Sample user | Username |
|---|---|---|
| IT | Ahmed Khan | ahmed.khan |
| HR | Sana Ali | sana.ali |
| Finance | Bilal Shah | bilal.shah |
| Security | Ayesha Noor | ayesha.noor |

These are fictional examples, not real account records.

## Role-based security groups
| Group | Intended access |
|---|---|
| Helpdesk-Readers | Read-only endpoint inventory |
| Finance-Users | Authorized Finance resources |
| HR-Users | Authorized HR resources |
| SOC-Analysts | Read access to security logs and alerts |

## Proposed access model
- Finance-Users → Finance shared folder: read/write
- HR-Users → HR shared folder: read/write
- SOC-Analysts → Security logs: read
- Helpdesk-Readers → Endpoint inventory: read-only

Access should be granted through role-based groups and limited to each role's business need.

## Privileged account separation
- Use standard accounts for everyday work.
- Use separate privileged accounts for administrative tasks.
- Restrict domain-level administrative access to authorized administrators.
- Do not give helpdesk users unnecessary administrative permissions.
- Apply strong authentication and limited access to privileged accounts.

## Security principles
- **Least privilege:** grant only the permissions needed for assigned duties.
- **Role-based access:** manage permissions through security groups.
- **Account separation:** keep daily-use and privileged accounts separate.

## Limitations
This report documents a fictional design only. No domain controller, OU, user, group, or permission was created or configured in a live Active Directory environment. No screenshot evidence is included.

## Learning outcome
Practiced planning a directory hierarchy and access model that separates users, devices, roles and privileged administration.
