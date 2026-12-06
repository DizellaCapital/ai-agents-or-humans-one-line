#!/usr/bin/env python3
"""AI Agents or Humans: One Line — entry writer (stdlib only).

Writes a single line answering: by the end of 2027, who earns more,
AI agents or humans? The line picks the AI agents side: they work
168 hours a week for the cost of a power bill, so the payroll goes
to whoever owns the uptime.
"""

import os

ENTRY = (
    "AI agents clock 168 hours a week for the cost of a power bill "
    "\u2014 the payroll goes to whoever owns the uptime."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
