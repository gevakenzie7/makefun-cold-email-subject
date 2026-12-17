"""The Cold-Email Subject Line Formula ($2/10, make.fun).

Recall (type 1 measured formula, playbook sections 39/40): slots a
judge can compare — named recipient, observed problem, named company,
a counted weekly cost — with the filled example following the formula
exactly and an avoid rule (no praise, no pitch) instead of soft
claims. Under 40 words total as the brief requires; zero humour for
a formula brief. Entry is 214 of the 280-character cap, 34 words.
"""
import os

ENTRY = (
    "Formula: [First name] — [observed problem] at [company], "
    "[number] [unit] a week? Example: Maya — checkout errors at "
    "Hartley Dental, 14 bookings a week? Fill only name, company, "
    "problem, number: no praise, no pitch."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
