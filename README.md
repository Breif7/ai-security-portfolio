# AI Security Portfolio

Public portfolio of hands-on projects at the intersection of **machine learning** and **cybersecurity**.

## About me

Technical Support Analyst moving into AI security. I am completing a Master's degree in Artificial Intelligence at UNIR (Universidad Internacional de La Rioja), finishing in May 2027, and I am building this portfolio toward an AI security role in Spain / the EU.

## Focus

- **ML for threat detection**: anomaly and intrusion detection on network and log data, with honest evaluation (metrics, false-positive analysis).
- **LLM / AI security**: prompt injection, data leakage, and adversarial testing of AI systems, mapped to the OWASP Top 10 for LLM Applications and MITRE ATLAS.

## Projects

**10 core projects** are the commitment through November 2028 (about 8 hours a week). Each one ships with a README, tests or a reproducible run, one measured result against a baseline, and a short case study. Everything else is a **backlog** of ideas, picked up only if a core project finishes early. Projects without a link have not started yet; their folder is created when work begins.

### Core (committed)
| # | Project | Track | Quarter | Status |
|---|---------|-------|---------|--------|
| 36 | Bilingual portfolio website (minimal) | Community | Q1 | Planned |
| 06 | [Master's thesis (TFM)](thesis/) on AI security | AI / LLM security | Q1–Q3 2027 (final in July) | Planned |
| 02 | [LLM red-team harness](02-llm-red-team-harness/) (OWASP LLM Top 10 + MITRE ATLAS, runs in CI) | AI / LLM security | Q2 | **Done (v1, Dec 2026)**: ASR 68% → 21% on a local 4B model |
| 01 | [ML intrusion detection](01-ml-intrusion-detection/) (cross-dataset evaluation) | SOC / detection | Q4 | Planned |
| 03 | [Home SOC lab](03-home-soc-lab/) (SIEM, Sysmon, Atomic Red Team, ATT&CK) | SOC / detection | Q4 | Planned |
| 14 | Detection-as-code: Sigma rules with CI tests and auto-deploy | SOC / detection | Q5 | Planned |
| 07 | Vulnerable RAG lab: indirect prompt injection and data leakage, then fixes | AI / LLM security | Q6 | Planned |
| 05 | [EU AI Act security requirements](05-eu-ai-act-security/) | GRC | Q7 | Planned |
| 28 | ENS + NIS2 compliance mapping for a fictional Spanish company (in Spanish) | GRC | Q7 | Planned |
| 04 | [CTF write-ups](04-ctf-writeups/), one per month | Offensive practice | Ongoing | Planned |

### Backlog (ideas, not committed)
| # | Project | Track |
|---|---------|-------|
| 08 | Guardrail benchmark (Llama Guard, Prompt Guard, NeMo Guardrails, regex baseline) | AI / LLM security |
| 09 | Adversarial evasion of the intrusion-detection model + adversarial training | AI / LLM security |
| 10 | Agent / MCP tool-use security: excessive agency, tool-output injection, sandboxing | AI / LLM security |
| 11 | AI supply chain: model scanning, ML-BOM, model signing | AI / LLM security |
| 12 | Data poisoning / backdoor attack and detection | AI / LLM security |
| 13 | Membership inference vs differential privacy (DP-SGD) | AI / LLM security |
| 15 | UEBA: anomaly detection on authentication logs | SOC / detection |
| 16 | Threat-intel pipeline: feeds, enrichment, LLM summaries, STIX/MISP output | SOC / detection |
| 17 | Phishing detection: baseline vs transformer, with explanations | SOC / detection |
| 18 | Static malware classification (EMBER) with SHAP | SOC / detection |
| 19 | Microsoft Sentinel lab: KQL hunting queries and analytics rules (good fit while studying SC-200) | SOC / detection |
| 20 | [terraform-aws-security-baseline](https://github.com/Breif7/terraform-aws-security-baseline) v2: Organizations, SCPs, CIS/FSBP, Security Lake | Cloud (AWS) |
| 21 | Cloud attack-detection lab: Stratus Red Team, CloudTrail/GuardDuty, Athena detections | Cloud (AWS) |
| 22 | CloudGoat purple team: exploit each scenario, then fix it in Terraform | Cloud (AWS) |
| 23 | IaC and pipeline security across my repos (Checkov, Trivy, OPA, gitleaks) | Cloud (AWS) |
| 24 | Automated incident-response playbooks with Step Functions | Cloud (AWS) |
| 25 | Secure GenAI reference architecture on AWS + STRIDE threat model | Cloud (AWS) |
| 26 | Kubernetes security lab (Falco, Kyverno, kube-bench) | Cloud |
| 27 | ISO 27001 + ISO 42001 gap-assessment toolkit for a fictional SME | GRC |
| 29 | Model card and AI Act Annex IV documentation generator | GRC |
| 30 | DPIA (EIPD, AEPD method) for the thesis system (can fold into the thesis) | GRC |
| 31 | Compliance-as-code: Prowler checks mapped to ENS / ISO controls | GRC |
| 32 | Pentest of my own web app against OWASP ASVS Level 2 | Offensive practice |
| 33 | Bug bounty on European platforms | Offensive practice |
| 34 | Open-source contributions (garak, promptfoo, SigmaHQ, Prowler) | Community |
| 35 | Blog posts (Spanish and English) and a conference or meetup talk | Community |

Testing is done only on systems I own, intentionally vulnerable labs, CTFs, and in-scope bug-bounty targets.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for the timeline of projects and certifications.

## License

[MIT](LICENSE)
