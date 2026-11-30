# 02 – LLM Red-Team Harness

**Status:** Planned

## Goal

Build a repeatable test harness that probes LLM applications for prompt injection, jailbreaks, and sensitive data leakage, and reports results mapped to recognized frameworks.

## Frameworks, datasets and tools

- Frameworks: [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/), [MITRE ATLAS](https://atlas.mitre.org/)
- Tools: Python, pytest, an LLM API or local model (e.g. via Ollama), a small RAG demo app as the target
- Reference tools to compare against: garak, PyRIT, promptfoo

## Deliverables

- Test suite of attack cases (direct and indirect prompt injection, system prompt leakage, data exfiltration through RAG)
- Each test tagged with its OWASP LLM risk ID and MITRE ATLAS technique ID
- Report output (pass/fail per case, per category) that can run in CI
- Mitigations tested (input/output filtering, privilege separation) with before/after results
- Write-up of findings
