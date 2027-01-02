![ARTEX Defense Hub: understand, detect and stop AI-driven attacks. By Anshu Gupta, with the Tejas, G-CISO and Fixin Security logos.](assets/banner.jpg)

# ARTEX Defense Hub: How to Defend Against ARTEX and AI-Driven Attacks

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-blue)](LICENSE) [![GitHub stars](https://img.shields.io/github/stars/anshug/artex-defense-hub)](https://github.com/anshug/artex-defense-hub/stargazers)

**Start here: the video and the presentation**

| Watch the video | Open the presentation |
|---|---|
| [![Watch the ARTEX video on YouTube](assets/video-card.jpg)](https://youtu.be/-pWjzODkgqA) | [![Open the ARTEX presentation in Google Slides](assets/deck-card.jpg)](https://docs.google.com/presentation/d/1QVNjUjyfCbgEH-4Kk5gQQWM0jvZpgmxg4zX0TaJO_Qo/edit?usp=sharing) |
| [**What Is ARTEX? The FBI Warning Explained and What to Do Now**](https://youtu.be/-pWjzODkgqA) | [**ARTEX - What You Need to Know and What to Do About It**](https://docs.google.com/presentation/d/1QVNjUjyfCbgEH-4Kk5gQQWM0jvZpgmxg4zX0TaJO_Qo/edit?usp=sharing) |

**Free ARTEX detection rules, indicators of compromise (IOCs), a hardening checklist, an incident response playbook and a board briefing.** For CISOs, SOC analysts, threat hunters, and cloud and identity teams who need to understand ARTEX, find out whether it has touched them, and make the next attempt fail.

**Jump to:** [What is ARTEX](01-what-is-artex/README.md) | [Detection](02-detection/README.md) | [One-page defense map (PDF)](02-detection/break-the-loop-defense-map.pdf) | [Rules](02-detection/rules/README.md) | [Checklist](03-hardening/README.md) | [Incident response](04-incident-response/README.md) | [Tabletop](04-incident-response/tabletop-exercise.md) | [Board briefing](05-executive-briefing/README.md) | [Advisories](06-references/README.md)

Created by [Anshu Gupta](https://www.linkedin.com/in/fromanshu/). Facts last checked: **25 December 2026**. Read it as a website: [anshug.github.io/artex-defense-hub](https://anshug.github.io/artex-defense-hub/)

Also available at [anshugupta.com](https://www.anshugupta.com/resources/artex-defense-hub) and [fixinsecurity.com](https://www.fixinsecurity.com/artex-defense-hub.html).

## ARTEX in one minute

- **What it is.** An open-source penetration testing framework, released on GitHub in July 2026, that uses AI agents to plan and run an attack from a goal typed in plain language.
- **Why it matters.** Criminals and state-backed groups use it in real intrusions. The FBI says some went from first targeting to privileged access in under three hours.
- **What is new.** Speed and scale, not technique. The ways in are familiar: exposed apps, leaked keys, weak passwords and over-trusted app identities.
- **Why the takedown did not end it.** The original repository was removed on 8 October 2026. Forks, archived copies and a paid edition are still in use.
- **What works.** Expose less, make stolen credentials useless, hunt for behavior instead of the tool's name, and approve containment before you need it.

## What is in the hub

| Section | Use it to |
|---|---|
| [1. What is ARTEX](01-what-is-artex/README.md) | Learn how it works, how it spread, and what happened in the reported incidents |
| [2. Detection](02-detection/README.md) | Hunt by behavior, search the [indicators (CSV)](02-detection/iocs.csv), start from [KQL, Sigma, Suricata and YARA rules](02-detection/rules/README.md), and print the [Break the Loop defense map (PDF)](02-detection/break-the-loop-defense-map.pdf) |
| [3. Hardening checklist](03-hardening/README.md) | Reduce exposure in priority order: first week, 30 days, 90 days |
| [4. Incident response](04-incident-response/README.md) | Contain fast without losing evidence, report to the FBI, and rehearse with a [tabletop exercise](04-incident-response/tabletop-exercise.md) |
| [5. Executive briefing](05-executive-briefing/README.md) | Brief a board or leadership team in five minutes |
| [6. Advisories and references](06-references/README.md) | Go to the government advisories and vendor research, sorted by name |

## Do these five things first

1. **List everything that faces the internet**, including partner portals, mobile backends and apps no central team owns.
2. **Take admin interfaces off the internet**, and turn off password-based deployment.
3. **Find and rotate exposed secrets** in repositories, pipelines and configuration. Deleting the file is not enough.
4. **Review app identities**: new credentials, new consents, new roles, and sign-ins from networks you have never seen.
5. **Pre-approve containment**, so the on-call analyst can disable a key or session at 2 a.m. without waiting for sign-off.

The [full checklist](03-hardening/README.md) covers the rest.

## FAQ

**Is ARTEX malware?**
No. It was built as a penetration testing tool, and authorized testers use it too. A match on an ARTEX indicator starts an investigation. It does not prove an attack.

**Can I block ARTEX with a list of IP addresses?**
Not reliably. Addresses are rented for short periods and forks change the tool's name. Use the indicators to search old logs, and use behavior to detect new activity.

**Does it only matter for large companies?**
No. It looks for whatever is exposed, and attackers reach large targets through smaller suppliers.

**Is ARTEX the only tool like this?**
No. CISA's 30 November 2026 alert also names Cairn, PentAGI, HexStrike and Cyber Strike AI. The defenses here are aimed at the behavior they share.

**Does this repo contain ARTEX?**
No. It holds no ARTEX code, and it does not link to copies of the tool.

## Things to know

- This is general guidance, not legal advice or a guarantee. Test every rule and change in your own environment.
- The threat is changing week by week. Check the [primary sources](06-references/README.md) before you act on a date, number or address.
- Each figure names its source where it appears. Figures marked "from the presentation" come from the session deck and were not re-checked for this repo.

## Contribute, share and cite

Corrections, detections and new advisories are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). To cite the hub, use **Cite this repository** in the sidebar.

If the hub helps you, please star it so other defenders can find it.

## About the author

[Anshu Gupta](https://www.linkedin.com/in/fromanshu/) is Founder and CISO of [Fixin Security](https://www.fixinsecurity.com) and founder of [Tejas Cyber Network](https://www.tejascybernetwork.com), a global cybersecurity community. [Join Tejas](https://www.tejascybernetwork.com) | [anshugupta.com](https://www.anshugupta.com) | [YouTube](https://www.youtube.com/@tohimanshu)

## License

Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may use, share and adapt it, including commercially, with attribution. For example: "ARTEX Defense Hub by [Anshu Gupta](https://www.linkedin.com/in/fromanshu/), licensed under CC BY 4.0", with a link to the license and a note if you changed it.

Copyright 2026 [Anshu Gupta](https://www.linkedin.com/in/fromanshu/). Provided as is, without warranty of any kind.
