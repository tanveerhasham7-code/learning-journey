# Lab 09 — Microsoft Defender Status Review

## Objective

Review Microsoft Defender Antivirus status, protection settings, detection history, security intelligence updates, and Quick Scan metadata using Windows Security and read-only PowerShell commands.

## Environment

- Operating system: Windows 11 Pro
- Tools: Windows Security and PowerShell
- Scope: Local endpoint status review; no protection settings were intentionally changed.

## Activities performed

### 1. Windows Security status review

Opened **Windows Security → Virus & threat protection** and reviewed the current-threats area, real-time protection, protection updates, and last-scan information.

The exact GUI status values were not transcribed into the lab notes, so this report does not claim specific protection states or detection results.

### 2. Defender service and antivirus status

Ran the following read-only PowerShell query:

```powershell
Get-MpComputerStatus |
Select-Object AMServiceEnabled, AntivirusEnabled, AntispywareEnabled, RealTimeProtectionEnabled, AntivirusSignatureLastUpdated, AntivirusSignatureVersion
```

This query displays Defender service, antivirus, antispyware, real-time protection, and signature update details. The command was run, but its output was not saved in the lab notes.

### 3. Defender protection preferences

Ran:

```powershell
Get-MpPreference |
Select-Object DisableRealtimeMonitoring, DisableBehaviorMonitoring, DisableIOAVProtection, DisableScriptScanning
```

This read-only query checks selected Defender protection preference flags. Exact values were not recorded.

### 4. Protection history review

Opened **Windows Security → Virus & threat protection → Protection history** and reviewed the available entries. No specific detection or action details were recorded in the notes; therefore, this report does not infer whether detections were present.

### 5. Threat detection records

Ran:

```powershell
Get-MpThreatDetection |
Select-Object InitialDetectionTime, ThreatID, ActionSuccess, ThreatStatusID
```

This query checks available Defender threat-detection records. The output was not transcribed, so no claim is made about the presence or absence of detections.

### 6. Protection updates

Opened **Protection updates** in Windows Security and selected **Check for updates**. The action was performed; the resulting signature version or update status was not recorded.

### 7. Quick Scan

Started a Defender Quick Scan with:

```powershell
Start-MpScan -ScanType QuickScan
```

The scan step was completed. This report does not state that the scan found or cleared threats because no scan-result details were recorded.

### 8. Quick Scan metadata

Ran:

```powershell
Get-MpComputerStatus |
Select-Object QuickScanStartTime, QuickScanEndTime, QuickScanAge
```

This query checks the recorded Quick Scan timestamps and age. The returned values were not saved in the lab notes.

## Findings and limitations

- The Windows Security status review, Defender status and preference queries, Protection History review, update check, Quick Scan, and scan-metadata query were performed.
- The exact command outputs and GUI status values were not retained in the notes provided for this report.
- No specific claim is made about whether protection was enabled, whether signatures were current, or whether threats were detected.
- No screenshots are included, as requested.

## Safety

The exercise used status inspection and a Quick Scan. No real malware was used, and no instruction in this lab required disabling Defender protection.

## SOC relevance

A SOC Level 1 analyst may use Defender status, protection history, signature freshness, and scan metadata as endpoint context during initial triage. Findings should be based on recorded output and correlated with relevant alerts or event logs before deciding whether to escalate.

## Result

The practical steps were completed and documented. This report records the commands and scope while clearly identifying the result details that were not captured.
