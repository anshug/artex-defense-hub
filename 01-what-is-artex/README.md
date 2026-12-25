# 1. What is ARTEX

[Back to the hub](../README.md) | [Watch the video](https://youtu.be/-pWjzODkgqA) | [Open the presentation](https://docs.google.com/presentation/d/1QVNjUjyfCbgEH-4Kk5gQQWM0jvZpgmxg4zX0TaJO_Qo/edit?usp=sharing)

ARTEX is an open-source penetration testing framework driven by large language models. A developer using the name "Autumn-27" released it on GitHub in July 2026. An operator types a goal, and AI agents do the work: reconnaissance, exploitation, credential abuse and data theft.

It adds no new attack technique. It runs known ones much faster, on many targets at once, and it is noisy.

## How it works

| Part | What it does |
|---|---|
| Operator | Sets the goal, scope and budget in plain language |
| Planner agent | Turns the goal into steps, and wakes up on every new result |
| Worker agents | Claim a step, run real tools and write back what they learn |
| Shared attack graph | One live map of every host, login, error and finding, used by all agents |
| AI model | Powers the agents. None is built in: operators connect a commercial or local model |

The shared graph is the part to understand. What one agent finds, every agent can use at once, and a dead end sends the planner to the next path.

The hands are standard security tools, such as nmap, nuclei, sqlmap, ffuf, hydra and a headless browser. That is why hunting for one brand of tool does not work.

### The safety controls do not protect you

ARTEX shipped with command approval, scope limits and budgets. The operator controls all of them and can turn them off. Its default blocklist covers only a few domain endings (.gov, .edu, .gov.cn and .edu.cn), matches names as text, and can be deleted. Do not assume your sector is off limits. (From the presentation.)

## Timeline

| Date (2026) | What happened | Source |
|---|---|---|
| July | Released on GitHub | FBI |
| August | Earliest known use in campaigns | FBI |
| 21 September | DIVD, a Dutch vulnerability disclosure nonprofit, is breached by an AI agent | DIVD, via The Register |
| 8 October | Original repository removed after reports of abuse | FBI |
| 17 October | VAPOR PANDA campaign begins | CrowdStrike |
| 21 October | Microsoft links the ConnectWise supply chain compromise to Storm-0940 | Microsoft |
| 5 November | CERT-EU and Check Point publish their reports | CERT-EU, Check Point |
| 13 November | FBI FLASH-20261113-001 | FBI |
| 30 November | CISA alert on agentic offensive frameworks | CISA |
| 5 December | FBI announcement I-120526-PSA, with 102 more IP addresses | FBI |
| 10 December | CrowdStrike raises the VAPOR PANDA target count to about 290 organizations | CrowdStrike |

Links are in [Advisories and references](../06-references/README.md).

## Reported incidents

"Targeted" and "breached" are different things, and the reports do not always separate them. This table does.

| Incident | What was reported | Lesson |
|---|---|---|
| **South Korean finance** | Data on about 67,000 people stolen (FBI). Attackers came in through a loan-status service and an employee mobile app (from the presentation) | Side systems hold real customer data |
| **ConnectWise supply chain** | Stolen app identities used to attempt sign-ins at more than 2,250 downstream tenants. Several intrusions reached privileged access in under three hours (FBI, Microsoft) | A supplier's app identity is a door into your tenant |
| **VAPOR PANDA** | More than 200 organizations **targeted** in at least 14 countries in 11 days, with post-exploitation activity **confirmed at nine**. By 10 December, about 290 targeted in nearly 60 countries and territories (CrowdStrike) | One operator can now run many intrusions at once |
| **European Commission** | Staff systems disrupted for more than ten days. ARTEX use was reported by POLITICO, citing an EU official. The extent of any data loss was not settled in November reports | Internal HR and staff apps are targets too |
| **DIVD** | An AI agent chained two zero-days and went from first access to root in 12 minutes (DIVD) | Detection in a day is too late without automatic containment |
| **Barracuda** | One old access key, given to a vendor and never retired, was chained across about 10 cloud accounts in 44 hours. Barracuda says the activity matches ARTEX (from the presentation) | Retire keys when the relationship ends |
| **iOS app-signing services** | More than 300 signing certificates stolen from 10 services, for roughly $700 to $1,500 in model fees (Check Point, from the presentation) | Attacks are now cheap to run |
| **Backdoored ARTEX image** | A tampered Docker image was pulled about 9,000 times and gave anyone who knew the trigger a root shell in the container. 62 consoles were seen serving it in early November (Cloud Security Alliance) | Your own testers may have pulled it. Check |

## Why the takedown did not stop it

- Forks and archived copies were already in circulation, and a commercial edition called ARTEX PRO exists (FBI).
- Counts of exposed consoles in early November differ by method: 1,465 (Censys), 1,608 live (Check Point) and more than 1,600 (FBI). Some belong to authorized testers.
- Forks rename the console and change icons and user agents, but the way the agents behave stays similar.

## Not only ARTEX

ARTEX is one of a growing family. CISA also names Cairn, PentAGI, HexStrike and Cyber Strike AI. The tool names will change. Exposed systems, stolen credentials and machine-speed trial and error will not.

Next: [Detection](../02-detection/README.md)
