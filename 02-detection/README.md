# 2. Detection

[Back to the hub](../README.md) | [Indicators (CSV)](iocs.csv) | [Starter rules](rules/README.md) | [Defense map (PDF)](break-the-loop-defense-map.pdf)

**Hunt for behavior first, indicators second.** Forks change names, icons and user agents. Timing, order and volume are harder to hide.

## One-page defense map

[**Break the Loop: a one-page defense map (PDF)**](break-the-loop-defense-map.pdf) covers ARTEX and similar tools such as Cairn, PentAGI, HexStrike and CyberStrikeAI. It takes each part of the attack loop (planner, workers, shared memory, model, credentials and outbound access) and gives its weakness, a control, where you would see it, and a response to approve in advance.

## Behavior to hunt for

| Where | What to look for | Source |
|---|---|---|
| Web logs | 100 or more distinct paths and 50 or more 4xx errors from one source in one minute | Microsoft |
| Web logs | One IP rotating several types of user agent, or reading pages without loading scripts, styles or images | Presentation |
| Web logs | Repeated failures with a small change each time; sequential record lookups | FBI |
| App sign-ins | Three or more apps from one IP in an hour, with both failures and successes. Entra error codes 7000215 and 7000222 mean an invalid or expired secret | Microsoft |
| Directory audit | A new app credential and a role assignment by the same identity within an hour | Microsoft |
| Directory audit | Several accounts with similar names created within seconds | FBI |
| Servers | A web server process starting shells or download tools: 10 or more distinct commands in 5 minutes | Microsoft |
| Servers | One process touching three or more kinds of secret file (.env, SSH keys, cloud credentials) in 10 minutes | Microsoft |
| Servers | New .aspx or .jsp files in unexpected application paths | FBI |
| Cloud | Files written and deleted in under a second, and deployment dry runs across resource types | FBI |
| Cloud | New public IPs, VM launches or SSH keys that no change request explains | Presentation |
| Outbound | Servers calling AI model APIs or webhook.site with no business reason | FBI |

Treat the thresholds as starting points and tune them to your traffic.

## Using the indicators

[iocs.csv](iocs.csv) lists addresses, domains, user agents, files and hashes. Addresses and domains are defanged. The `checked` column says whether the entry was matched to the original publication for this repo (`source`) or comes from the presentation (`deck`).

1. **Match the window.** Search logs from October and November 2026, when most of these were active.
2. **Check that it is still bad.** Cloud addresses are rented for short periods and get reassigned.
3. **Confirm with behavior.** Look for the patterns above around the same time.
4. **Rule out your own testers.** Authorized red teams use ARTEX too.
5. **Then act.** Contain once two signals agree.

Do not load this file into a blocklist. The FBI says to vet addresses before blocking. For the 102 addresses it published on 5 December, go to the [FBI announcement](https://www.ic3.gov/PSA/2026/PSA261205) itself.

## Check your own Docker hosts

If any host pulled `tomicdd/artex` or `congdonglinux/artex`, treat it as compromised: isolate it, keep the evidence, rebuild it, and rotate every key it held.

```
docker image ls --digests | grep -Ei 'tomicdd/artex|congdonglinux/artex'
docker ps -a --format '{{.Image}} {{.Names}} {{.CreatedAt}}' | grep -i artex
```

## Decoys work well against agents

Agents read everything and try every secret they find. That makes planted fakes a strong early alarm.

- Plant fake cloud keys, tokens in repositories and pipelines, decoy admin accounts, and internal links nobody should visit.
- Give them no real use, so every hit is worth a look.
- Make them realistic, vary them, and rotate them.
- Send hits straight to the SOC, with a containment playbook attached.

Microsoft reports that honeypots, decoys and tarpits reduced the attack traffic reaching real assets in its testing. A decoy is a sensor, not a shield, so pair every alarm with fast containment.

Next: [Hardening checklist](../03-hardening/README.md)
