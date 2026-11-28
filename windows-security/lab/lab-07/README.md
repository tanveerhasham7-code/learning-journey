# Lab 07 — Event Viewer and Windows Event Logs

## Objective
Practice locating and reviewing Windows event records through Event Viewer and PowerShell. This is a foundational SOC skill because event logs provide timestamps and event metadata that support endpoint monitoring and investigation.

## Environment
- Windows 11 Pro lab environment
- Event Viewer (`eventvwr.msc`)
- Windows PowerShell
- Logs reviewed: System, Application and Security

## Activities performed
1. Opened Event Viewer and expanded **Windows Logs**.
2. Opened the **System** log and reviewed event entries and their General details.
3. Opened the **Application** log and reviewed application-related entries.
4. Queried the latest System events with PowerShell:
   ```powershell
   Get-WinEvent -LogName System -MaxEvents 20 |
   Select-Object TimeCreated, Id, LevelDisplayName, ProviderName, Message |
   Format-Table -Wrap
   ```
5. Queried the latest Application events:
   ```powershell
   Get-WinEvent -LogName Application -MaxEvents 10 |
   Select-Object TimeCreated, Id, LevelDisplayName, ProviderName |
   Format-Table -AutoSize
   ```
6. Opened the **Security** log and reviewed available event entries.
7. Queried recent Security events:
   ```powershell
   Get-WinEvent -LogName Security -MaxEvents 10 |
   Select-Object TimeCreated, Id, LevelDisplayName, ProviderName |
   Format-Table -AutoSize
   ```
8. Prepared a basic event timeline view from recent System events:
   ```powershell
   Get-WinEvent -LogName System -MaxEvents 10 |
   Select-Object TimeCreated, Id, ProviderName, LevelDisplayName |
   Format-List
   ```

## Evidence

The following screenshots were uploaded to the Lab 07 evidence folder. They are linked below in upload order. The repository stores the original image files separately so the evidence can be opened at full size.

### Event Viewer and log review

![Lab 07 screenshot 1](../screenshort/lab-07/Screenshot%202026-11-28%20214545.png)

![Lab 07 screenshot 2](../screenshort/lab-07/Screenshot%202026-11-28%20214604.png)

![Lab 07 screenshot 3](../screenshort/lab-07/Screenshot%202026-11-28%20214721.png)

![Lab 07 screenshot 4](../screenshort/lab-07/Screenshot%202026-11-28%20214844.png)

![Lab 07 screenshot 5](../screenshort/lab-07/Screenshot%202026-11-28%20214955.png)

### PowerShell event queries and timeline

![Lab 07 screenshot 6](../screenshort/lab-07/Screenshot%202026-11-28%20220334.png)

![Lab 07 screenshot 7](../screenshort/lab-07/Screenshot%202026-11-28%20220549.png)

![Lab 07 screenshot 8](../screenshort/lab-07/Screenshot%202026-11-28%20220700.png)

![Lab 07 screenshot 9](../screenshort/lab-07/Screenshot%202026-11-28%20220741.png)

## SOC learning notes
- **System** events can help investigate operating-system, driver, service and startup-related activity.
- **Application** events can help identify application errors and runtime issues.
- **Security** events can provide audit evidence for logons and other security-relevant activity, depending on the audit policy and permissions.
- A useful event record should be interpreted using its timestamp, Event ID, provider/source, level and message.
- Event IDs such as **4624** (successful logon) and **4625** (failed logon) are useful examples for Windows logon investigation. Their presence in this machine's captured output should be confirmed from the actual event details before drawing conclusions.

## Investigation timeline template

| Time | Log | Event ID | Provider | Level | Analyst observation |
|---|---|---|---|---|---|
| Record from event details | System / Application / Security | Record actual ID | Record provider | Record level | Summarize the observed message |

## Result
The lab activities covered GUI-based review of Windows System, Application and Security logs, PowerShell retrieval of recent events, and a basic timestamp-oriented timeline view. The screenshots provide the practical evidence for the steps performed.

**Evidence limitation:** This report does not claim that the machine experienced a security incident, a failed logon, or a particular event outcome. Event-specific findings should be added only after reading the corresponding event details and recording the actual values.

## Safety
All commands used for this exercise are read-only event queries. No audit policy, log retention setting or Windows security configuration was changed as part of the documented steps.
