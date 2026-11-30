# 03 – Home SOC Lab

**Status:** Planned

## Goal

Build a small SOC lab at home: collect logs in a SIEM, simulate attacks, and write and tune detection rules, documenting each step.

## Tools

- SIEM: Wazuh or Elastic Security
- Endpoints: Windows and Linux VMs with Sysmon / auditd, set up as in the [VM lab guide](vm-lab/)
- Attack simulation: Atomic Red Team, Caldera, or manual techniques from a Kali VM
- Mapping: MITRE ATT&CK
- Local AWS emulation: [LocalStack](localstack/), for practicing AWS API calls and log collection without a real account

## Deliverables

- Lab architecture diagram and setup guide
- Detection rules (Sigma and/or native SIEM rules), each mapped to an ATT&CK technique
- For each simulated attack: what was run, what was detected, what was missed, and how the rule was tuned
- Dashboard screenshots and a short incident report example
