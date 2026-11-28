# Lab 06 — Windows Network Configuration

## Objective

Inspect the Windows host's network configuration, identify the role of its IP address, subnet mask, default gateway and DNS servers, and perform basic DNS-resolution and HTTPS-connectivity checks using built-in PowerShell tools.

## Environment and scope

- Platform: Windows 11
- Shell: PowerShell
- Assessment type: Read-only network inspection and connectivity testing
- Target: The local Windows system and the public test domain `example.com`

No network settings, firewall rules or DNS configuration were changed during this lab.

## Commands performed

### 1. Complete network adapter configuration

```powershell
ipconfig /all
```

Displays detailed configuration for network adapters, including IPv4/IPv6 addresses, subnet masks, default gateways, DNS suffixes, physical addresses and DHCP information.

### 2. PowerShell network configuration

```powershell
Get-NetIPConfiguration
```

Provides a structured view of network interfaces and their IPv4/IPv6 addressing, gateway and DNS configuration. This is useful for quickly identifying the active network path.

### 3. Configured DNS servers

```powershell
Get-DnsClientServerAddress
```

Lists DNS server addresses configured for each network interface and address family. DNS servers translate domain names into IP addresses.

### 4. DNS name-resolution test

```powershell
nslookup example.com
```

Queries DNS to resolve `example.com`. A successful response indicates that the configured DNS resolution path returned an address for the requested name. The actual response should be interpreted from the captured terminal output.

### 5. HTTPS connectivity test

```powershell
Test-NetConnection example.com -Port 443
```

Tests TCP connectivity to `example.com` on port 443, the standard HTTPS port. The key field is `TcpTestSucceeded`:
- `True`: the TCP connection to the destination and port succeeded at the time of the test.
- `False`: the connection could not be established; this may be caused by routing, firewall, DNS, proxy or remote-service conditions.

This test confirms TCP reachability to port 443; it does not by itself validate a complete TLS certificate exchange or the security of a website.

## Key networking concepts

- **IP address:** Identifies a host/interface on an IP network.
- **Subnet mask / prefix length:** Defines which addresses are considered part of the local subnet.
- **Default gateway:** The router or next-hop device used to reach destinations outside the local subnet.
- **DNS server:** Resolves human-readable domain names into IP addresses.
- **HTTPS / TCP 443:** HTTPS commonly uses TCP port 443 for encrypted web communication.

## Evidence

The following screenshots were uploaded to `windows-security/lab/screenshort/lab-06/`. They are embedded below as the practical evidence set.

### Screenshot 1 — Network adapter details

![Lab 06 screenshot 1](../screenshort/lab-06/Screenshot%202026-11-28%20213320.png)

### Screenshot 2 — PowerShell IP configuration

![Lab 06 screenshot 2](../screenshort/lab-06/Screenshot%202026-11-28%20213422.png)

### Screenshot 3 — DNS client configuration

![Lab 06 screenshot 3](../screenshort/lab-06/Screenshot%202026-11-28%20213459.png)

### Screenshot 4 — DNS lookup

![Lab 06 screenshot 4](../screenshort/lab-06/Screenshot%202026-11-28%20213609.png)

### Screenshot 5 — HTTPS connectivity test

![Lab 06 screenshot 5](../screenshort/lab-06/Screenshot%202026-11-28%20213701.png)

### Screenshot 6 — Additional terminal evidence

![Lab 06 screenshot 6](../screenshort/lab-06/Screenshot%202026-11-28%20213320.png)

## Security and privacy notes

Network configuration output can expose private or public IP addresses, MAC addresses, DNS servers, hostnames and network details. Review screenshots before sharing them publicly and blur identifying information where appropriate. Do not publish credentials, VPN details or sensitive organizational network information.

## Outcome

The lab's five read-only inspection and connectivity commands were performed, and six screenshot files are present in the Lab 06 evidence folder. This exercise documents how to inspect host networking, review DNS configuration, test name resolution and check TCP reachability to an HTTPS endpoint.

For an accurate technical conclusion, use the actual values visible in the screenshots; no specific IP, DNS address or test-success value is assumed in this report.

## Skills demonstrated

- Windows network configuration inspection
- PowerShell network cmdlets
- DNS client configuration review
- DNS troubleshooting with `nslookup`
- TCP connectivity testing with `Test-NetConnection`
- Evidence collection and privacy-aware documentation
