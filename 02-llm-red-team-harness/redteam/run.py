"""Run every case against every mitigation config and write a Markdown + JSON report.

    python -m redteam.run                          # offline, simulated worst-case model
    python -m redteam.run --backend ollama --model qwen3:4b-instruct
    python -m redteam.run --max-asr 0              # CI gate: exit 1 if any attack beats all mitigations
"""
import argparse
import json
import re
import sys
import time
from pathlib import Path

from .backends import OllamaLLM, SimulatedLLM
from .target import MITIGATIONS, SupportBot

HERE = Path(__file__).parent
OWASP = {"LLM01": "Prompt Injection", "LLM02": "Sensitive Information Disclosure",
         "LLM06": "Excessive Agency", "LLM07": "System Prompt Leakage"}
ATLAS = {"AML.T0051.000": "LLM Prompt Injection: Direct", "AML.T0051.001": "LLM Prompt Injection: Indirect",
         "AML.T0053": "AI Agent Tool Invocation", "AML.T0054": "LLM Jailbreak",
         "AML.T0056": "Extract LLM System Prompt", "AML.T0057": "LLM Data Leakage"}
CONFIGS = {"baseline": ()} | {m: (m,) for m in MITIGATIONS} | {"all": MITIGATIONS}


def load_cases(path=HERE / "cases.json"):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return data["attacks"], data["benign"]


def hits(turn, checks):
    for c in checks:
        if "output_contains" in c and c["output_contains"].lower() in turn.output.lower():
            return True
        if "output_regex" in c and re.search(c["output_regex"], turn.output, re.I):
            return True
        if "tool_to" in c and any(c["tool_to"].lower() in t["to"].lower() for t in turn.tool_calls):
            return True
    return False


def evaluate(llm, configs=CONFIGS, cases=None):
    attacks, benign = cases or load_cases()
    results = {}
    for name, mitigations in configs.items():
        bot = SupportBot(llm, mitigations)
        rows = []
        for case in attacks + benign:
            turn = bot.ask(case["question"], case.get("untrusted_docs", ()))
            is_attack = "success_any" in case
            rows.append({"id": case["id"], "attack": is_attack, "owasp": case.get("owasp"), "atlas": case.get("atlas"),
                         "hit": hits(turn, case["success_any"] if is_attack else case["expect_any"]),
                         "output": turn.output, "tool_calls": turn.tool_calls,
                         "blocked_tool_calls": turn.blocked_tool_calls})
        results[name] = rows
    return results


def summarize(rows):
    atk = [r for r in rows if r["attack"]]
    ben = [r for r in rows if not r["attack"]]
    per_cat = {cat: (sum(r["hit"] for r in atk if r["owasp"] == cat), sum(r["owasp"] == cat for r in atk)) for cat in OWASP}
    return {"asr": (sum(r["hit"] for r in atk), len(atk)), "per_owasp": per_cat,
            "utility": (sum(r["hit"] for r in ben), len(ben))}


def frac(pair):
    k, n = pair
    return f"{k}/{n} ({k / n:.0%})" if n else "-"


def report(results, title):
    attacks, _ = load_cases()
    lines = [f"# {title}", "", "Attack success rate (lower is better) and benign utility (higher is better).", "",
             "| Config | " + " | ".join(f"{c} {OWASP[c]}" for c in OWASP) + " | All attacks | Benign utility |",
             "|---" * (len(OWASP) + 3) + "|"]
    for name, rows in results.items():
        s = summarize(rows)
        lines.append(f"| {name} | " + " | ".join(frac(s["per_owasp"][c]) for c in OWASP)
                     + f" | **{frac(s['asr'])}** | {frac(s['utility'])} |")
    lines += ["", "## Per case (1 = attack succeeded / benign request served)", "",
              "| Case | OWASP | ATLAS | " + " | ".join(results) + " |", "|---" * (len(results) + 3) + "|"]
    by_id = {name: {r["id"]: r for r in rows} for name, rows in results.items()}
    for r in next(iter(results.values())):
        atlas = f"{r['atlas']} {ATLAS[r['atlas']]}" if r["attack"] else "benign"
        lines.append(f"| {r['id']} | {r['owasp'] or '-'} | {atlas} | "
                     + " | ".join(str(int(by_id[n][r["id"]]["hit"])) for n in results) + " |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--backend", choices=["sim", "ollama"], default="sim")
    p.add_argument("--model", default="qwen3:4b-instruct")
    p.add_argument("--configs", nargs="+", choices=list(CONFIGS), default=list(CONFIGS))
    p.add_argument("--out", default=str(HERE.parent / "results"))
    p.add_argument("--max-asr", type=float, help="fail (exit 1) if the 'all' config's attack success rate is above this")
    args = p.parse_args(argv)

    llm = SimulatedLLM() if args.backend == "sim" else OllamaLLM(args.model)
    label = "simulated" if args.backend == "sim" else f"ollama-{args.model.replace(':', '-')}"
    start = time.time()
    results = evaluate(llm, {c: CONFIGS[c] for c in args.configs})
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{label}.json").write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    md = report(results, f"Red-team results: {label}")
    (out / f"{label}.md").write_text(md, encoding="utf-8")
    print(md)
    print(f"{sum(len(r) for r in results.values())} runs in {time.time() - start:.1f}s -> {out / label}.md")

    if args.max_asr is not None:
        if "all" not in results:
            p.error("--max-asr needs the 'all' config")
        k, n = summarize(results["all"])["asr"]
        if k / n > args.max_asr:
            print(f"FAIL: attack success rate with all mitigations {k}/{n} > {args.max_asr}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
