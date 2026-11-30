# AI Security Portfolio

Public portfolio of hands-on projects at the intersection of **machine learning** and **cybersecurity**.

## About me

Technical Support Analyst moving into AI security. I am completing a Master's degree in Artificial Intelligence at UNIR (Universidad Internacional de La Rioja), finishing in May 2027, and I am building this portfolio toward an AI security role in Spain / the EU.

## Focus

- **ML for threat detection**: anomaly and intrusion detection on network and log data, with honest evaluation (metrics, false-positive analysis).
- **LLM / AI security**: prompt injection, data leakage, and adversarial testing of AI systems, mapped to the OWASP Top 10 for LLM Applications and MITRE ATLAS.

## Projects

36 projects across five tracks (★ = stretch goal). Each project ships with a README, tests or a reproducible run, one measured result against a baseline, and a short case study. Projects without a link have not started yet; their folder is created when work begins.

### AI / LLM security
| # | Project | Quarter | Status |
|---|---------|---------|--------|
| 02 | [LLM red-team harness](02-llm-red-team-harness/) (OWASP LLM Top 10 + MITRE ATLAS, runs in CI) | Q2 2027 | Planned |
| 06 | [Master's thesis (TFM)](thesis/) on AI security | Q1–Q2 2027 | Planned |
| 07 | Vulnerable RAG lab: indirect prompt injection and data leakage, then fixes | Q5 | Planned |
| 08 | Guardrail benchmark (Llama Guard, Prompt Guard, NeMo Guardrails, regex baseline) | Q5 | Planned |
| 09 | Adversarial evasion of the intrusion-detection model + adversarial training | Q5 | Planned |
| 10 | Agent / MCP tool-use security: excessive agency, tool-output injection, sandboxing | Q5 | Planned |
| 11 | AI supply chain: model scanning, ML-BOM, model signing | Q5 | Planned |
| 12★ | Data poisoning / backdoor attack and detection | Q7 | Planned |
| 13★ | Membership inference vs differential privacy (DP-SGD) | Q7 | Planned |

### SOC / detection engineering
| # | Project | Quarter | Status |
|---|---------|---------|--------|
| 01 | [ML intrusion detection](01-ml-intrusion-detection/) (cross-dataset evaluation) | Q1 | Planned |
| 03 | [Home SOC lab](03-home-soc-lab/) (SIEM, Sysmon, Atomic Red Team, ATT&CK) | Q4 | Planned |
| 14 | Detection-as-code: Sigma rules with CI tests and auto-deploy | Q4 | Planned |
| 15 | UEBA: anomaly detection on authentication logs | Q4 | Planned |
| 16 | Threat-intel pipeline: feeds, enrichment, LLM summaries, STIX/MISP output | Q4 | Planned |
| 19 | Microsoft Sentinel lab: KQL hunting queries and analytics rules | Q4 | Planned |
| 17★ | Phishing detection: baseline vs transformer, with explanations | Q7 | Planned |
| 18★ | Static malware classification (EMBER) with SHAP | Q7 | Planned |

### Cloud security (AWS)
| # | Project | Quarter | Status |
|---|---------|---------|--------|
| 20 | [terraform-aws-security-baseline](https://github.com/Breif7/terraform-aws-security-baseline) v2: Organizations, SCPs, CIS/FSBP, Security Lake | Q3 | Planned |
| 21 | Cloud attack-detection lab: Stratus Red Team, CloudTrail/GuardDuty, Athena detections | Q3 | Planned |
| 22 | CloudGoat purple team: exploit each scenario, then fix it in Terraform | Q3 | Planned |
| 23 | IaC and pipeline security across my repos (Checkov, Trivy, OPA, gitleaks) | Q1 | Planned |
| 24 | Automated incident-response playbooks with Step Functions | Q3 | Planned |
| 25 | Secure GenAI reference architecture on AWS + STRIDE threat model | Q3 | Planned |
| 26★ | Kubernetes security lab (Falco, Kyverno, kube-bench) | Q8 | Planned |

### GRC, EU AI Act and Spanish compliance
| # | Project | Quarter | Status |
|---|---------|---------|--------|
| 05 | [EU AI Act security requirements](05-eu-ai-act-security/) | Q6 | Planned |
| 27 | ISO 27001 + ISO 42001 gap-assessment toolkit for a fictional SME | Q6 | Planned |
| 28 | ENS + NIS2 compliance mapping for a fictional Spanish company (in Spanish) | Q6 | Planned |
| 29 | Model card and AI Act Annex IV documentation generator | Q6 | Planned |
| 30 | DPIA (EIPD, AEPD method) for the thesis system | Q2 | Planned |
| 31 | Compliance-as-code: Prowler checks mapped to ENS / ISO controls | Q6 | Planned |

### Offensive practice and community
| # | Project | Quarter | Status |
|---|---------|---------|--------|
| 04 | [CTF write-ups](04-ctf-writeups/), one per month | Ongoing | Planned |
| 32 | Pentest of my own web app against OWASP ASVS Level 2 | Q7 | Planned |
| 34 | Open-source contributions (garak, promptfoo, SigmaHQ, Prowler) | Ongoing | Planned |
| 35 | Blog posts (Spanish and English) and a conference or meetup talk | Ongoing | Planned |
| 36 | Bilingual portfolio website | Q1 | Planned |
| 33★ | Bug bounty on European platforms | Q7–Q8 | Planned |

Testing is done only on systems I own, intentionally vulnerable labs, CTFs, and in-scope bug-bounty targets.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for the timeline of projects and certifications.

## License

[MIT](LICENSE)
