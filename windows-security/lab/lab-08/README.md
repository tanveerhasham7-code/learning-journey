# Lab 08 — Windows Defender Firewall Review

## Objective

Review Windows Defender Firewall profile configuration and enabled inbound rules. Identify the active network category and understand how inbound rule actions and profile scope affect endpoint exposure.

## Environment

- Operating system: Windows 11 Pro lab environment
- Shell: Windows PowerShell
- Network interface observed: Wi-Fi
- Network category observed: Public
- IPv4 connectivity: Internet

## Activities performed

### 1. Review firewall profiles

Executed the following read-only command to inspect each firewall profile:

```powershell
Get-NetFirewallProfile |
Select-Object Name, Enabled, DefaultInboundAction, DefaultOutboundAction
```

This query returns the profile name, whether the firewall is enabled, and the default inbound and outbound actions.

### 2. Identify the active network profile

Executed:

```powershell
Get-NetConnectionProfile |
Select-Object InterfaceAlias, NetworkCategory, IPv4Connectivity
```

**Observed result:**

| Field | Observed value |
|---|---|
| InterfaceAlias | Wi-Fi |
| NetworkCategory | Public |
| IPv4Connectivity | Internet |

The active Wi-Fi connection was classified by Windows as a **Public** network with Internet connectivity. Public networks should be treated as untrusted; unnecessary inbound access should remain restricted.

### 3. Review enabled inbound rules

Executed the following read-only query to inspect a sample of enabled inbound rules:

```powershell
Get-NetFirewallRule -PolicyStore ActiveStore -Direction Inbound -Enabled True |
Select-Object -First 20 DisplayName, Profile, Action, Direction, Enabled
```

The query displays up to 20 enabled inbound rules and their display name, profile scope, action, direction and enabled state. Rule names and actions should be interpreted together with their profile scope; an enabled rule is not automatically unsafe, because its action and applicable profile determine its effect.

## Evidence

Screenshots uploaded to the Lab 08 evidence folder:

### Firewall profile and network profile review

![Lab 08 firewall profile and network profile evidence](../screenshort/lab-08/Screenshot%202026-11-28%20222152.png)

### Enabled inbound firewall rules

![Lab 08 enabled inbound rules evidence](../screenshort/lab-08/Screenshot%202026-11-28%20222309.png)

Original screenshots are available in the [Lab 08 screenshots folder](../screenshort/lab-08/).

## Security observations

- The active Wi-Fi connection was identified as **Public** with Internet connectivity.
- On a Public network, inbound access should be limited to services and applications that are genuinely required.
- Review the rule's **Action** (Allow or Block), **Profile** (Public, Private, Domain or Any), and **Enabled** state before deciding whether it creates exposure.
- Firewall profile status and default actions should be read from the captured `Get-NetFirewallProfile` output. This report does not invent specific Enabled or default-action values that were not transcribed into the lab notes.

## Safety and scope

All commands in this exercise are read-only inspection commands. No firewall profile was disabled, no inbound rule was changed, and no service was exposed to the Internet.

## Result

The practical review covered firewall profile settings, identification of the active network category, and inspection of enabled inbound rules. The captured evidence is stored separately in the repository. The key network finding recorded from the command output is that the Wi-Fi connection was categorized as Public.

## SOC relevance

Firewall review is a useful Level 1 SOC activity because it helps an analyst understand the endpoint's network exposure, identify unexpectedly permissive inbound rules, and collect configuration context before escalating a suspicious finding. Any proposed rule change should be justified, approved, and verified rather than made during an initial evidence-gathering review.
