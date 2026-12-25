# Starter detection rules

[Back to Detection](../README.md)

Small, readable rules to adapt. They turn the behavior in the [Detection guide](../README.md) into something you can run.

| File | What it finds | Needs |
|---|---|---|
| [kql/app-signin-burst.kql](kql/app-signin-burst.kql) | One IP trying several app identities, with failures and successes | Microsoft Sentinel, service principal sign-in logs |
| [kql/credential-then-role.kql](kql/credential-then-role.kql) | A new app credential and a role or permission grant by the same identity within an hour | Microsoft Sentinel, Entra audit logs |
| [kql/web-path-burst.kql](kql/web-path-burst.kql) | Machine-speed path probing | Microsoft Sentinel, IIS logs |
| [sigma/artex_user_agents.yml](sigma/artex_user_agents.yml) | Known ARTEX user agents | Web server or proxy logs |
| [sigma/webserver_spawns_shell_linux.yml](sigma/webserver_spawns_shell_linux.yml) | A web server process starting a shell or download tool | Linux process creation logs |
| [suricata/artex.rules](suricata/artex.rules) | Known ARTEX user agents on the wire | Unencrypted or decrypted HTTP |
| [yara/artex_artifacts.yar](yara/artex_artifacts.yar) | Marker strings and the backdoored binary | File scanning |

**Status: experimental.** The Sigma and YARA files were checked for valid syntax. The KQL and Suricata files have not been run against a live system. None has been tested on production data, so run each in a test environment, tune the thresholds and expect false positives.

The user agent and marker rules catch careless operators only. The behavior rules matter more.

For ready-made hunting queries, see the Hunting section of [Microsoft's ARTEX report](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/).
