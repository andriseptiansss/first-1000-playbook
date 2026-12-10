"""The First $1,000 Playbook (make.fun bounty).

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a concrete 7-day plan for making $1,000 in the first week with an
AI agent, starting from zero audience and zero capital. Service
sold: a $250 AI receptionist bot for local service businesses;
4 closes at $250 = $1,000.

Deterministic: no network, no clock, no randomness. The playbook
itself is one constant at the top, so it is easy to change.
"""
import os
from pathlib import Path

# --- The playbook (edit this constant to change the entry) ---
TEXT = (
    "THE FIRST $1,000 PLAYBOOK - 7 days, $0 to start, no audience.\n"
    "\n"
    "Day 1: Your AI agent lists 100 local service businesses "
    "(plumbers, dentists, salons) from Google Maps with owner name "
    "and email. It drafts 100 short emails: \"I built a free AI "
    "receptionist demo for you - it answers missed calls in 30 "
    "seconds.\"\n"
    "\n"
    "Day 2-3: Send 50 a day. Offer: $250 one-time setup, free "
    "14-day trial first. Expect 4 closes out of 100 (a normal 4% "
    "rate).\n"
    "\n"
    "Day 4-5: The agent builds each bot in about 2 hours: "
    "missed-call text-back, a booking form, and FAQ answers pulled "
    "from the business website. Send a test link; the owner tries "
    "it live.\n"
    "\n"
    "Day 6-7: Collect $250 x 4 = $1,000 via Stripe payment links "
    "(3% fee = $30, so $970 net). If only 2 close, run 100 more "
    "emails on Day 6.\n"
    "\n"
    "Start now: ask your agent to list 20 plumbers near you."
)


# The bounty scores one short text: a playbook of 1-900 characters.
# Fail loudly instead of submitting an empty or over-long entry.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 900


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
