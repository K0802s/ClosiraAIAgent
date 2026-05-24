#!/usr/bin/env python3
import json
from agent import run_agent

def main():
    print("\n── Closira Agent CLI ──")
    print("Type 'quit' to end the session.\n")

    history = []
    collected = {}

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            print("Session ended.")
            break

        history.append({"role": "user", "content": user_input})

        try:
            result = run_agent(history)
        except Exception as e:
            print(f"[ERROR] {e}")
            break

        history.append({"role": "assistant", "content": json.dumps(result)})

        if result.get("collected"):
            collected.update(result["collected"])

        stage = result.get("stage", "")
        message = result.get("message", "")
        escalation = result.get("escalation", {})

        print(f"\nAria [{stage}]: {message}")

        if escalation.get("triggered"):
            print(f"\n⚠  ESCALATED — Reason: {escalation.get('reason')}")
            print("Handing off to a human agent. Session ended.")
            break

        if stage == "SUMMARY":
            print("\n── Session complete ──")
            break

        print()

if __name__ == "__main__":
    main()
