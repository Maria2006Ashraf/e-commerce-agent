"""Interactive terminal simulator: test the agent and tools without a phone.

Usage:
    python chat_simulate.py                 # default fake phone
    python chat_simulate.py 201001234567    # simulate a specific customer
Commands: /reset clears the session, /quit exits.
"""
import sys

from agent import ask_agent, reset_session, sessions_customer


def main() -> None:
    phone = sys.argv[1] if len(sys.argv) > 1 else "201000000000"
    print(f"WhatsApp simulator | customer: {phone} | /reset /quit")
    while True:
        try:
            text = input("\nYou > ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not text:
            continue
        if text == "/quit":
            break
        if text == "/reset":
            reset_session(phone)
            print("Session cleared.")
            continue
        print(f"\nAgent > {ask_agent(phone, text)}")
    print(f"Active sessions: {list(sessions_customer)}")


if __name__ == "__main__":
    main()
