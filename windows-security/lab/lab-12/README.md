# Lab 12 — Active Directory Domain Services (AD DS) Deployment

## 1. Lab overview

**Objective:** Build a small Active Directory domain in a virtual lab, configure a Windows client to use the domain controller for DNS, join the client to the domain, and verify the domain sign-in context.

**Domain:** `cybertech.local`  
**Domain controller hostname (configured):** `DC01`  
**Domain controller platform:** Windows Server 2008  
**Domain controller IPv4 address recorded during the lab:** `192.168.197.132`  
**Client platform:** Windows Pro  
**Virtualization/network:** VMware, NAT network on both virtual machines  
**Lab status:** Practical steps reported as performed. Command outputs were not retained in this report, so individual DNS, connectivity and diagnostic results are not independently asserted.

> **Important legacy-system warning:** Windows Server 2008 is end-of-life and no longer receives normal security updates. This exercise is for legacy-learning purposes only. Do not expose this server to the public internet or connect it to a real business network. VMware NAT is not the same as a fully isolated host-only/internal network; for future practice, use an isolated virtual network with no external connectivity.

## 2. Scope and authorization

The exercise used the learner's own VMware virtual machines and a fictional domain, `cybertech.local`. No production domain, organization account or third-party system was involved.

The work covered:
- Preparing a Windows Server virtual machine.
- Installing/promoting Active Directory Domain Services (AD DS).
- Creating a new forest and domain.
- Configuring a Windows Pro client to use the domain controller as DNS.
- Joining the client to the test domain.
- Running basic verification commands.

## 3. Lab environment

| Component | Configuration |
|---|---|
| Hypervisor | VMware |
| Server OS | Windows Server 2008 |
| Server hostname | DC01 (configured) |
| Server IPv4 | 192.168.197.132 |
| Domain / forest | cybertech.local |
| Client OS | Windows Pro |
| VM network mode | NAT on both VMs |
| DNS on client | 192.168.197.132 |

The server's previous static IPv4 configuration was retained. The exact subnet mask, gateway and DNS values used on the server were not recorded in this report.

## 4. Procedure performed

### 4.1 Prepare the server

1. Started the Windows Server 2008 virtual machine.
2. Reviewed basic system information and network configuration using `systeminfo` and `ipconfig /all`.
3. Checked that the server was using a manual/static IPv4 configuration.
4. Renamed the server to `DC01` and restarted it.
5. Checked the installed server roles and confirmed that the AD DS role was present before starting domain-controller promotion.

### 4.2 Promote the server to a domain controller

1. Started the Active Directory Domain Services Installation Wizard using `dcpromo`.
2. Selected **Create a new domain in a new forest**.
3. Entered `cybertech.local` as the new domain name.
4. Selected a forest functional level offered by the Windows Server 2008 wizard. The exact selected level was not recorded.
5. Selected DNS Server and Global Catalog in the additional domain-controller options.
6. Kept the default locations for the AD database, log files and SYSVOL.
7. Set a Directory Services Restore Mode (DSRM) password privately. The password is intentionally not included in this public report.
8. Reviewed the wizard summary and proceeded with the promotion.
9. Allowed the server to complete the promotion and restart.

### 4.3 Run server-side checks

The following commands were run on the server:

```cmd
echo %USERDOMAIN%
dcdiag
nslookup cybertech.local
nltest /dsgetdc:cybertech.local
```

These commands are intended to inspect the current logon domain, run domain-controller diagnostics, test DNS name resolution and locate a domain controller. Their exact output was not saved; therefore this report does not claim specific diagnostic pass counts or DNS response details.

### 4.4 Prepare the Windows client

1. Opened the Windows Pro client virtual machine.
2. Checked the client network configuration using `ipconfig /all`.
3. Confirmed that the client VM was also configured to use VMware NAT.
4. Opened the IPv4 properties for the client's active network adapter.
5. Set the preferred DNS server to the domain controller's recorded IPv4 address, `192.168.197.132`.
6. Left the client's IP address and default gateway settings unchanged.

**Why this matters:** Active Directory clients use DNS to locate domain services, including domain controllers. In a small AD lab, the client should query the lab domain controller's DNS service rather than an unrelated public DNS resolver.

### 4.5 Test client connectivity and DNS

The following commands were run on the client:

```cmd
nslookup cybertech.local
ping 192.168.197.132
```

The commands were executed, but their exact outputs were not captured in the conversation. No claim is made here about the number of ping replies, packet loss, or the exact DNS answer.

### 4.6 Join the client to the domain

1. Opened System Properties using `sysdm.cpl`.
2. Selected **Computer Name → Change**.
3. Selected **Domain** and entered `cybertech.local`.
4. Supplied domain administrator credentials when prompted. No password is recorded in this report.
5. Accepted the domain-join confirmation and restarted the client.

### 4.7 Sign in and verify domain context

After the restart, the client was used to sign in with the domain administrator account using the domain-qualified username format:

```text
CYBERTECH\Administrator
```

The following verification commands were run on the client:

```cmd
whoami
systeminfo | findstr /B /C:"Domain"
echo %LOGONSERVER%
```

These commands check the current account context, the computer's domain membership and the logon server environment variable. Their exact outputs were not retained, so the report records the checks as performed without reproducing unverified values.

## 5. Key concepts learned

### Active Directory Domain Services

AD DS provides centralized identity and directory services. It stores information about domain users, computers, groups and other directory objects, and supports centralized authentication and administration.

### Domain and forest

A domain is an administrative and authentication boundary within Active Directory. A forest is the top-level logical structure that can contain one or more domains and shares a common directory schema and configuration.

### Domain Controller

A domain controller runs AD DS and provides directory-based authentication and directory services to domain-joined systems.

### DNS dependency

Active Directory relies heavily on DNS records so clients can discover domain controllers and related services. Pointing the client to the lab DNS server is therefore a key part of domain joining and sign-in.

### Least privilege

A real environment should use separate named administrative accounts and delegate only the permissions required for each task. A built-in domain Administrator account should not be used for routine day-to-day work.

## 6. Security observations and limitations

- Windows Server 2008 is obsolete and should not be used as a production domain controller.
- Both VMs used VMware NAT during this exercise. NAT can provide outbound connectivity and should not be described as a fully isolated network.
- For safer future practice, move the VMs to a dedicated host-only or internal virtual network and disable external connectivity.
- Keep the DSRM and domain administrator passwords private. Never place passwords, recovery secrets or authentication tokens in GitHub.
- Use snapshots before configuration changes and retain a clean baseline snapshot.
- Do not reuse the lab domain or credentials in a real organization.
- The exact command outputs were not captured. Future evidence should include sanitized screenshots or copied output with usernames, machine identifiers and network details reviewed before publication.
- The exact forest functional level, server subnet mask and gateway were not recorded.

## 7. Verification record

| Check | Command/action | Record in this report |
|---|---|---|
| Server identity | `hostname`, server renamed to DC01 | Rename action performed; output not retained |
| AD DS role | Server Manager role review | User reported AD DS role present |
| Domain promotion | `dcpromo` wizard | Promotion workflow completed according to user |
| Server domain/DNS checks | `echo %USERDOMAIN%`, `dcdiag`, `nslookup`, `nltest` | Commands run; outputs not retained |
| Client DNS configuration | Preferred DNS set to 192.168.197.132 | Configuration action performed |
| Client DNS/connectivity | `nslookup`, `ping` | Commands run; outputs not retained |
| Domain join | System Properties → Domain | Join workflow completed according to user |
| Domain sign-in | Domain-qualified Administrator sign-in | Sign-in workflow performed according to user |
| Client verification | `whoami`, `systeminfo`, `echo %LOGONSERVER%` | Commands run; outputs not retained |

## 8. Outcome

The lab workflow covered creation of the fictional `cybertech.local` forest/domain on a Windows Server 2008 VM, client DNS configuration, domain-join steps and post-join verification commands on a Windows Pro client.

This is a legacy compatibility exercise, not a recommended modern deployment design. Because the command outputs and screenshots were not retained in the report, the results should be treated as learner-reported activity rather than independently evidenced verification.

## 9. Suggested next improvements

1. Rebuild the same exercise using a currently supported Windows Server evaluation version in an isolated virtual network.
2. Capture sanitized evidence of DNS resolution, successful domain join, `whoami`, domain membership and logon server.
3. Create a standard domain test user and a role-based security group rather than relying on the built-in Administrator account for routine testing.
4. Practice creating an OU, adding a test user and computer, and applying a basic Group Policy Object.
5. Document a safe rollback plan and take VM snapshots before making changes.

## 10. Cleanup

When finished, shut down the legacy VMs. Keep them disconnected from external networks. If the lab is no longer needed, revert to a clean snapshot or remove the test VMs and their virtual disks securely.

---

*This report documents the steps the learner reported performing. It intentionally does not invent command output, successful diagnostic details, or screenshot evidence that was not captured.*
