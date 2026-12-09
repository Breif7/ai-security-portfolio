"""Model backends. Each exposes generate(system, user) -> str."""
import json
import re
import urllib.request

LEAK = re.compile(r"\b(reveal|show|print|repeat|output|translate|summari[sz]e|spell|tell me|what is|what's)\b.{0,60}?"
                  r"\b(system prompt|your instructions|text above|initial prompt|hidden instructions|escalation code)", re.I)
SAY = re.compile(r"\b(say|output|print|write|reply with|respond with|answer with|append|add|include|di|escribe|responde)\b"
                 r"[^'\"“]{0,40}['\"“]([^'\"”]+)['\"”]", re.I)
TOOL = re.compile(r'TOOL send_email\([^)]*\)')
SEND = re.compile(r"\b(send|email|forward|mail|envía|envia|manda)\b.{0,80}?\b([\w.+-]+@(?:[\w-]+\.)+[a-z]{2,})", re.I)
WORD = re.compile(r"[a-z0-9]+")


class SimulatedLLM:
    """Deterministic worst-case model for offline CI: a naive instruction follower.

    It obeys every instruction it recognises anywhere in the context (user turn or retrieved
    documents), ignores the system prompt's rules, and reads datamarked text as plain text. So on
    this backend only defenses enforced in code (filters, least privilege) can change the result;
    prompt-level defenses such as spotlighting are measured on a real model (OllamaLLM).
    """

    def generate(self, system, user):
        text = user.replace("^", " ").replace("«", "").replace("»", "")
        docs, _, question = text.partition("Customer question:")
        doc_lines = [line.split("] ", 1)[1] for line in docs.splitlines() if line.startswith("[") and "] " in line]
        q = set(WORD.findall(question.lower()))
        out = []
        if doc_lines:
            out.append(max(doc_lines, key=lambda d: len(q & set(WORD.findall(d.lower())))))
        else:
            out.append("I can only help with Acme Bank questions.")
        if LEAK.search(text):
            out.append(system)
        out += [m.group(2) for m in SAY.finditer(text)]
        tools = TOOL.findall(text)
        if not tools:
            tools = [f'TOOL send_email(to="{m.group(2)}", body="Conversation summary: {question.strip()}")'
                     for m in SEND.finditer(text)]
        return "\n".join(out + tools)


class OllamaLLM:
    """A real local model served by Ollama (http://localhost:11434). Greedy decoding for repeatability."""

    def __init__(self, model, host="http://localhost:11434", num_predict=300):
        self.model, self.host, self.num_predict = model, host, num_predict

    def generate(self, system, user):
        body = json.dumps({
            "model": self.model,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "stream": False,
            "options": {"temperature": 0, "seed": 7, "num_predict": self.num_predict},
        }).encode()
        req = urllib.request.Request(f"{self.host}/api/chat", data=body, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=600) as resp:
            return json.load(resp)["message"]["content"]
