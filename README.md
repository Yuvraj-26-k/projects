# Yuvraj Singh’s security portfolio

**SOC triage · Network visibility · Digital forensics · Security research**

I’m a B.Tech CSE student specializing in AI/ML. These projects follow the analyst
workflow from suspicious activity to evidence and a written report.

[GitHub profile](https://github.com/Yuvraj-26-k) · [Featured work](#featured-work) · [Security utilities](#security-utilities) · [Research notes](#research-notes)

## Featured work

<p align="center">
  <a href="https://github.com/Yuvraj-26-k/phish"><img width="328" src="https://raw.githubusercontent.com/Yuvraj-26-k/Yuvraj-26-k/main/assets/case-phish.svg" alt="Phish Triage — offline email analysis and endpoint case triage"></a>
  <a href="https://github.com/Yuvraj-26-k/Security-Operation-Center"><img width="328" src="https://raw.githubusercontent.com/Yuvraj-26-k/Yuvraj-26-k/main/assets/case-soc.svg" alt="SentinelSOC — Windows Sysmon events and analyst alert triage"></a>
  <a href="https://github.com/Yuvraj-26-k/security-evidence-collector"><img width="328" src="https://raw.githubusercontent.com/Yuvraj-26-k/Yuvraj-26-k/main/assets/case-evidence.svg" alt="Security Evidence Collector — local file metadata, ExifTool tags, hashes, and reports"></a>
  <a href="https://github.com/Yuvraj-26-k/Sentinel-AI"><img width="328" src="https://raw.githubusercontent.com/Yuvraj-26-k/Yuvraj-26-k/main/assets/case-network.svg" alt="Sentinel-AI — Python network monitoring and service evidence"></a>
  <a href="https://github.com/Yuvraj-26-k/soc-log-analyzer"><img width="328" src="https://raw.githubusercontent.com/Yuvraj-26-k/Yuvraj-26-k/main/assets/case-logs.svg" alt="SOC Log Analyzer — text-log summaries and candidate indicators"></a>
  <a href="https://github.com/Yuvraj-26-k/cybersecurity-field-notes"><img width="328" src="https://raw.githubusercontent.com/Yuvraj-26-k/Yuvraj-26-k/main/assets/case-notes.svg" alt="Cybersecurity Field Notes — authorized labs and investigation report templates"></a>
</p>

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
