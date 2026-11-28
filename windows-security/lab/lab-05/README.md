# Lab 05 — Processes and Services

## Objective
Review running processes and Windows services with PowerShell, then inspect selected services to understand their purpose, current state and startup configuration.

## Environment
- Windows 11 Pro (user-reported system)
- PowerShell
- Read-only inspection; no processes or services were stopped, started or reconfigured.

## Commands performed

```powershell
Get-Process
Get-Service
Get-CimInstance Win32_Service |
    Select-Object -First 3 Name, DisplayName, State, StartMode
Get-Service ADPSvc, ALG, AppIDSvc |
    Select-Object Name, DisplayName, Status, StartType
(Get-Service | Where-Object {$_.Status -eq "Running"}).Count
```

## Selected service findings

The service inventory returned these three entries:

| Service | Purpose | State | Startup type |
|---|---|---|---|
| ADPSvc — Aggregated Data Platform Service | Supports Windows connected-device/user activity data aggregation features. | Stopped | Manual |
| ALG — Application Layer Gateway Service | Provides support for application-layer protocol plug-ins used by network sharing/Internet Connection Sharing scenarios. | Stopped | Manual |
| AppIDSvc — Application Identity | Identifies applications for AppLocker and related application-control policy enforcement. | Stopped | Manual |

The observed state and startup configuration are recorded as displayed during this lab. A service being stopped is not, by itself, evidence of a security issue; service requirements depend on Windows features and the system's configuration.

## Evidence screenshots

### Process and service inventory
![PowerShell process and service inventory](../screenshort/lab-05/Screenshot%202026-11-28%20211528.png)

### Selected services and their properties
![Selected Windows service details](../screenshort/lab-05/Screenshot%202026-11-28%20211604.png)

### Running services count check
![PowerShell running services count check](../screenshort/lab-05/Screenshot%202026-11-28%20211848.png)

## Conclusion
The lab used PowerShell to enumerate processes and services, inspect three selected Windows services, and run a check for the number of currently running services. ADPSvc, ALG and AppIDSvc were each shown as Stopped with Manual startup type in the captured inventory. No service configuration was changed.

## SOC relevance
Processes and services are important endpoint investigation artefacts. Analysts use them to understand what is executing, identify unexpected services, review service states and startup behavior, and decide whether further investigation is required. Service names and states should always be assessed in context rather than treating every stopped service as suspicious.
