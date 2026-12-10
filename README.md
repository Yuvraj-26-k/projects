# Yuvraj Singh’s security portfolio

**SOC triage · Network visibility · Digital forensics · Security research**

I’m a B.Tech CSE student specializing in AI/ML. These projects follow the analyst
workflow from suspicious activity to evidence and a written report.

[GitHub profile](https://github.com/Yuvraj-26-k) · [Featured work](#featured-work) · [Security utilities](#security-utilities) · [Research notes](#research-notes)

## Featured work

| Analyst task | Project | What to explore |
| --- | --- | --- |
| Triage an alert | [phish](https://github.com/Yuvraj-26-k/phish) | Review a sample email offline and follow a simulated endpoint event into a local case. |
| Review endpoint telemetry | [SentinelSOC](https://github.com/Yuvraj-26-k/Security-Operation-Center) | Explore Windows Sysmon events, detection alerts, and read-only triage briefs. |
| Understand network exposure | [Sentinel-AI](https://github.com/Yuvraj-26-k/Sentinel-AI) | Review network monitoring and service evidence, with optional AI explanations. |
| Document file evidence | [Security Evidence Collector](https://github.com/Yuvraj-26-k/security-evidence-collector) | Inventory local files by metadata, read supported embedded tags, and export JSON reports. |
| Write up findings | [Cybersecurity Field Notes](https://github.com/Yuvraj-26-k/cybersecurity-field-notes) | Use lab study indexes and report templates to document evidence and conclusions. |

### Start with phish

The bundled offline demo uses a sample email and a simulated endpoint event.

```bash
git clone https://github.com/Yuvraj-26-k/phish.git
cd phish
bash ./phish email examples/demo.eml --offline
bash ./phish workflow simulate sysmon_tampering
```

The [phish setup guide](https://github.com/Yuvraj-26-k/phish/blob/main/docs/setup.md)
covers Linux, PowerShell, and background monitoring.

## Security utilities

- [SOC Log Analyzer](https://github.com/Yuvraj-26-k/soc-log-analyzer) · Text-log summaries and candidate indicators for manual triage.
- [App Lens](https://github.com/Yuvraj-26-k/app-lens) · Static inspection of desktop executable metadata and sections.
- [Site Advisory Check](https://github.com/Yuvraj-26-k/site-advisory-check) · Passive website software inventory and NVD advisory matching.
- [Hash Generator](https://github.com/Yuvraj-26-k/Hash-Generator) · A Python exercise in text digests and reporting.
- [StarPass](https://github.com/Yuvraj-26-k/Starpass) · A Python exercise in password generation and composition checks.

## Research notes

- [Bug bounty notes](https://github.com/Yuvraj-26-k/Bug-bounty-notes-) · Introductory notes on responsible research and disclosure.
- [SQL injection notes](https://github.com/Yuvraj-26-k/SQL-injection-notes) · Database security concepts, prevention, and technical review.

## Applied software

- [ClearSkies](https://github.com/Yuvraj-26-k/promptwars) · A clean-air planning assistant for families and communities coping with winter smog.
- [SHEild](https://github.com/Yuvraj-26-k/SHEild) · A public-safety prototype with maps, historical data sources, and local reporting workflows.
