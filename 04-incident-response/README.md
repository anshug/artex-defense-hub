# 4. Incident response

[Back to the hub](../README.md) | [Tabletop exercise](tabletop-exercise.md)

**The rule: contain and preserve at the same time.** Do not hold urgent containment for a log export, and do not delete anything you may need as evidence.

## Playbook

### 1. Confirm (minutes)
- Check that it is not your own penetration test.
- Look for two signals that agree, such as an indicator match and a burst of failed app sign-ins.

### 2. Contain with steps you can undo
- Disable the affected app connections, accounts and keys.
- Revoke active sessions and tokens.
- Isolate affected hosts. Keep them powered on where you can.
- Block confirmed attacker infrastructure.

### 3. Preserve in parallel
- Export sign-in logs, directory audit records, cloud provider logs and SIEM data.
- Save app settings, permissions, owners and credential lists before you change them.
- Copy exports somewhere the affected identities cannot reach.

### 4. Look back further than the alert
- Work backward from the first alert. Failed sign-ins and password spraying can come days earlier.
- For ConnectWise-related activity, the FBI says to review from at least **1 October 2026**.
- Review service accounts and app identities separately from people.

### 5. Remove access
- After preserving evidence, remove rogue credentials, consents, owners, roles and accounts.
- Rotate every secret the attacker could have read, not only those you saw used.
- Check for new SSH keys, web shells, remote access tools and unexpected VMs.

### 6. Restore
- Keep affected third-party apps disabled until the vendor or your own team gives formal instructions.
- Rebuild from known-good images.

> **Do not delete the enterprise application as your first move.** Deleting it can destroy the configuration and evidence investigators need. Disable it first.

## Report it

In the United States, report to the [FBI's IC3](https://www.ic3.gov) or your local FBI field office. Reporting to them is voluntary, but other laws and contracts may set deadlines, so bring in counsel early.

Collect what the FBI asks for:

- [ ] ARTEX artifacts: consoles, configuration, screenshots
- [ ] Authentication and access logs, with source networks, user agents and times
- [ ] App, API and directory activity
- [ ] Connections to AI model providers, resellers or gateways, and unusual token use or billing
- [ ] Cloud and container activity
- [ ] Web shells, remote access tools, new accounts, OAuth changes and SSH keys
- [ ] How the attack behaved: bursts, repeated failures, duplicate requests, mass emails
- [ ] Impact: accounts affected, data accessed, attempted losses, time to detect and time to contain

## After the incident

Record these five numbers. They show whether the next one will go better.

| Measure | Value |
|---|---|
| Accounts or users affected | |
| Types and volume of data accessed or taken | |
| Time from first suspicious activity to detection | |
| Time from detection to containment | |
| Total attempted loss | |

Next: [Executive briefing](../05-executive-briefing/README.md)
