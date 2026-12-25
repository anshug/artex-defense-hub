# Tabletop exercise: The 2 a.m. App Sign-In

[Back to Incident response](README.md)

A 60-minute discussion exercise. The company and events are fictional. No systems are touched.

**Goal:** find out whether you can contain an AI-driven intrusion in minutes, using the people and permissions you have today.

**Who:** SOC lead, identity or cloud admin, IT operations, legal, communications, an executive with decision authority, and a facilitator who keeps time.

## Scenario

It is Saturday, 02:10. Your company uses a third-party backup app that has access to your cloud tenant. The vendor has not announced any problem.

| Clock | What happens | Ask the group |
|---|---|---|
| 02:10 | An alert shows 40 failed sign-ins by three app identities from a hosting provider you have never seen. One succeeds. | Who sees this alert at 2 a.m.? How do you rule out a penetration test? |
| 02:18 | The backup app has a new secret. Nobody on call created it. | Can the on-call analyst disable the app alone? What breaks if they do? |
| 02:31 | The app grants itself a directory role. A decoy cloud key planted in a repository is used. | Which actions are pre-approved? What are you preserving, and where? |
| 02:55 | A storage account shows hundreds of small write-then-delete tests. A new VM starts in a region you do not use. | What do you isolate first? Who can stop spending and new deployments? |
| 04:30 | An executive asks if customer data was taken. You do not know yet. | What do you say, and what do you avoid saying? |
| 07:00 | The vendor confirms that its app identities were stolen and says to wait for instructions. | How long can you run without the app? Who tells customers, regulators and the FBI? |

## Score it

| Question | Yes / No | Owner | Due |
|---|---|---|---|
| Could we have disabled the app within 15 minutes? | | | |
| Did anyone need an approval that was not available? | | | |
| Would our logs reach back at least 90 days? | | | |
| Could we list everything that app can reach? | | | |
| Did we know who decides on outside notification? | | | |

Turn each "No" into an action with an owner and a date before people leave the room.
