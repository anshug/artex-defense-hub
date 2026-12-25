# 3. Hardening checklist

[Back to the hub](../README.md)

The controls come from the [presentation](https://docs.google.com/presentation/d/1QVNjUjyfCbgEH-4Kk5gQQWM0jvZpgmxg4zX0TaJO_Qo/edit?usp=sharing), the FBI's published mitigations and CISA's 30 November alert. The order is a suggestion: exposure and stolen credentials first, because that is how most reported intrusions began.

## First week

- [ ] List every internet-facing app and IP, including partner portals, mobile backends, employee apps, sales tools, legacy services and third-party integrations. Give each one an owner.
- [ ] Take admin interfaces off the internet: cloud administration, network devices, app publishing (such as Azure Kudu/SCM), hypervisors and backup platforms.
- [ ] Turn off FTP and password-based deployment. Deploy with single sign-on, a workload identity or short-lived tokens.
- [ ] Scan repositories and pipelines for secrets. Revoke and reissue anything exposed, then check the logs for use of the old one.
- [ ] Review app identities for new credentials, owners, roles and consents since 1 October 2026.
- [ ] If you use ConnectWise products, search every tenant for the affected app IDs and follow the vendor's and the FBI's instructions.
- [ ] Decide which containment actions the on-call analyst may take without further approval, and write it down.
- [ ] Extend retention for sign-in, audit and cloud logs, and confirm that you can export them.

## Within 30 days

**Exposure**
- [ ] Block new public IPs by default. Require an architecture review, an owner and an inventory entry for each exception.
- [ ] Alert on any public IP that skipped review.

**Identity**
- [ ] Require phishing-resistant MFA for admins and remote access, and remove legacy authentication.
- [ ] Limit user consent to verified publishers and low-risk permissions. Send the rest to an admin.
- [ ] Review successful and failed app sign-ins separately. Do not rely on a vendor's published IP list alone.
- [ ] Alert in real time on changes to high-privilege apps and admin roles.

**Applications**
- [ ] Rate limit login, search, lookup and other high-impact APIs.
- [ ] Check on the server that the user may open that exact record, and return only the fields needed.
- [ ] Alert on sequential lookups and unusually high record counts per session.
- [ ] Show outsiders a generic error and a reference ID. Keep stack traces and SQL errors in internal logs.

**Early warning**
- [ ] Plant decoy keys, accounts and links, and route every hit to the SOC. See [Detection](../02-detection/README.md#decoys-work-well-against-agents).

## Within 90 days

- [ ] Move enterprise apps behind Zero Trust access, so scanners see the broker and not the app.
- [ ] Make deployed code read-only: immutable images, or packages mounted read-only. Fix issues by redeploying.
- [ ] Replace permanent machine credentials with short-lived, task-specific tokens.
- [ ] Add transaction thresholds and recipient limits to payment, messaging and export APIs.
- [ ] Require approval for certificate enrollment that lets the requester choose the subject, or that covers a privileged user. Turn on Extended Protection for Authentication where supported.
- [ ] Map which vendors, apps and pipelines can reach your environment. Cut access to what each needs, and retire keys when a relationship ends.
- [ ] Require human approval before internal AI tools that read untrusted input can pay, change records or change settings.
- [ ] Automate the core containment actions, then run the [tabletop exercise](../04-incident-response/tabletop-exercise.md).

## Measure it

| Measure | Why it matters |
|---|---|
| Internet-facing assets with a named owner (%) | You cannot protect what is not on the list |
| Admin interfaces reachable from the internet | The target is zero |
| Time from secret exposure to revocation | Agents can use a leaked key within minutes |
| High-privilege apps with real-time change alerts (%) | App identities do not trigger MFA |
| Time from high-confidence alert to containment | Attackers may need less than three hours |

Next: [Incident response](../04-incident-response/README.md)
