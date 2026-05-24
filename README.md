# Closira — AI Customer Support Agent

A Python-based AI workflow that handles inbound customer conversations for Bloom Aesthetics Clinic across four stages: FAQ answering, lead qualification, escalation detection, and conversation summary.

Built with the OpenAI ChatGPT API, FastAPI, and a minimal HTML/CSS frontend.

---

## Structure

```
closira/
├── backend/
│   ├── agent.py          # Core agent logic, system prompt, OpenAI API call
│   ├── server.py         # FastAPI HTTP server
│   ├── cli.py            # CLI runner for terminal testing
│   ├── sop.json          # SOP data source
│   └── requirements.txt
├── frontend/
│   └── index.html        # Chat UI (no build step required)
├── test_transcripts/
│   ├── 01_in_sop_question.md
│   ├── 02_out_of_scope.md
│   ├── 03_escalation_trigger.md
│   ├── 04_lead_qualification.md
│   └── 05_conversation_summary.md
├── prompt_design.md
└── README.md
```

---

## Setup

### 1. Install dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Set your OpenRouter API key

```bash
export OPENROUTER_API_KEY=your_key_here
```

### 3. Run the backend

```bash
uvicorn server:app --reload --port 8000
```

### 4. Open the frontend

Open `frontend/index.html` in your browser. No build step, no npm.

---

## CLI Mode (no frontend)

```bash
cd backend
python cli.py
```

---

## API

**POST** `/chat`

```json
{
  "session_id": "optional — omit to start a new session",
  "message": "What are your Botox prices?"
}
```

Response:

```json
{
  "session_id": "uuid",
  "stage": "FAQ_ANSWERING",
  "message": "Botox starts from £200...",
  "escalation": { "triggered": false, "reason": null },
  "collected": {},
  "timestamp": "2024-01-01T12:00:00"
}
```

**GET** `/session/{session_id}/log` — returns full event log for the session.

---

## Four Stages

| Stage | Behaviour |
|-------|-----------|
| `FAQ_ANSWERING` | Answers questions from SOP only. Never fabricates. |
| `LEAD_QUALIFICATION` | Asks 2–3 structured questions, stores responses. |
| `ESCALATED` | Triggered by complaint, anger, medical question, price negotiation, or out-of-scope. Logs reason. |
| `SUMMARY` | Produced at session end. Structured output for clinic staff. |

---

## Trade-offs and Limitations

- **In-memory sessions** — sessions do not persist across server restarts. A production system would use Redis or a database.
- **Escalation is LLM-driven** — sentiment detection is handled by GPT, not a separate classifier. Reliable for clear signals; may miss subtle passive aggression.
- **Single SOP file** — the SOP is loaded at startup. Changing it requires a server restart.
- **No auth** — this is a prototype. A production deployment would need session authentication and rate limiting.
- **Stage transitions are soft** — the model decides when to move from FAQ to lead qualification based on conversational cues. It generally advances after 1–2 questions but this is not rigidly enforced.
