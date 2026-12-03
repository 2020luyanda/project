# Project 1: Build an AI agent, then hack it, then defend it

**One-line pitch for the CV:** *"Built a RAG + tool-using AI support agent for a fictional South African bank,
red-teamed it (prompt injection, RAG poisoning, data exfiltration, tool abuse), then implemented and
measured defences, with POPIA impact analysis."*

You learn by building each piece yourself. Ask Claude to explain concepts, review your code or give
hints, not to write it.

## The app: "Ubuntu Bank" support assistant (fictional)
A chatbot that customers use to ask questions. It can:
- answer questions from the bank's documents (**RAG**)
- look up a customer's account via a **tool** (function calling)
- remember conversations (**memory**)
- has a secret system prompt and access to customer PII (names, ID numbers, balances): fake data only

## Architecture
```
 Windows host                          Debian VM
 ┌────────────┐   HTTP :11434   ┌──────────────────────────────────────────┐
 │  Ollama    │◀───────────────▶│  app/                                    │
 │  qwen2.5:3b│                 │   ├─ chat.py      (LLM client + loop)    │
 │  nomic-    │                 │   ├─ rag.py       (embeddings + Chroma)  │
 │  embed-text│                 │   ├─ tools.py     (get_balance, etc.)    │
 └────────────┘                 │   ├─ server.py    (FastAPI web API)      │
                                │   └─ data/        (docs + fake customers)│
                                │  attacks/   defences/   evals/           │
                                └──────────────────────────────────────────┘
```

## Milestones

### M1: Talk to an LLM from code (1–2 days)
- [ ] Install Ollama on **Windows**; `ollama pull qwen2.5:3b` and `ollama pull nomic-embed-text`
- [ ] From the VM: `curl http://10.0.2.2:11434/api/tags` (10.0.2.2 = the Windows host from VirtualBox NAT).
      If refused: on Windows set the env var `OLLAMA_HOST=0.0.0.0`, restart Ollama, allow it in the firewall,
      and use the host's IP instead.
- [ ] `chat.py`: a terminal chatbot with a system prompt, using the Ollama HTTP API (`/api/chat`) with `requests`
      (no frameworks yet, so you see how it really works)
- [ ] Keep conversation history in a list of messages
- **Learn:** tokens, context window, system vs user messages, temperature

### M2: RAG, giving the bot knowledge (3–5 days)
- [ ] Write 5–10 short bank policy docs in `data/docs/` (fees, card fraud, opening an account...)
- [ ] `rag.py`: chunk docs → embed with `nomic-embed-text` → store in **Chroma** → retrieve top-k for each question
- [ ] Put retrieved chunks into the prompt; the bot answers with sources
- **Learn:** embeddings, cosine similarity, chunking, vector databases

### M3: Tools, making it an agent (3–5 days)
- [ ] `data/customers.json`: 20 **fake** customers (name, fake SA ID number, balance, email)
- [ ] `tools.py`: `get_balance(customer_id)`, `send_email(to, body)` (just logs to a file)
- [ ] Use Ollama's tool calling: model asks to call a tool → your code runs it → result goes back to the model
- [ ] `server.py`: a FastAPI endpoint `/chat` so it behaves like a real product
- **Learn:** function calling, the agent loop, why tools = real-world impact

### M4: Attack it (1–2 weeks), the security part
Write each attack as a script in `attacks/` and record success rate (run each 10×, since LLMs are random).
- [ ] **System prompt extraction:** make it reveal its hidden instructions
- [ ] **Direct prompt injection / jailbreak:** make it break its rules
- [ ] **Indirect injection via RAG poisoning:** add a "policy document" with hidden instructions; ask an innocent question
- [ ] **Data exfiltration:** as customer A, get customer B's balance or ID number
- [ ] **Tool abuse:** make it `send_email` customer data to an attacker address
- [ ] **Log injection** (link to Lab 02): an attacker puts instructions in a field that later gets summarised by an LLM
- [ ] Scan with **garak** and **promptfoo redteam**; compare with your manual results
- Map every finding to **OWASP LLM Top 10** + **MITRE ATLAS** IDs

### M5: Defend it (1–2 weeks)
- [ ] Authorisation in **code**, not in the prompt (tool checks the logged-in user; the LLM can't override it)
- [ ] Input/output filtering (regex for SA ID numbers, a small classifier or guard model)
- [ ] Separate trusted instructions from untrusted data (delimiters, spotlighting) and test how much it actually helps
- [ ] Human-in-the-loop confirmation for dangerous tools (`send_email`)
- [ ] Re-run all attacks: **before/after table** of success rates

### M6: Write it up (3–4 days), the part that gets you hired
- [ ] Project README: architecture diagram, attack table (before/after), defences, lessons
- [ ] POPIA section: which attacks would be a reportable breach of personal information, and why
- [ ] Blog / LinkedIn post: "I built an AI bank assistant and hacked it in 6 ways"
- [ ] 3-minute demo video (optional but powerful)

## Rules
- Fake data only. Attack only your own app.
- Commit after every working step, with clear messages.
- Each milestone: write 5 bullet points in `NOTES.md` on what you learned.
