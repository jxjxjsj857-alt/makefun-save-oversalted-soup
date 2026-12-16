"""Write the oversalted-soup rescue plan: at most 120 words, 780 characters."""

import os

PLAN = """1. Ladle out one-third of the broth (about 750 ml from a 2.25 L pot); set it aside, do not discard.
2. Add 750 ml hot water plus 400 g unsalted chopped tomatoes; stir well.
3. Add 300 g peeled potato chunks and 200 g frozen peas; simmer 12 minutes until the potato is tender.
4. Taste. Still sharp? Stir in 1 tsp sugar and 2 tsp lemon juice; simmer 2 minutes.
5. Rest 2 minutes, taste once more, then serve over unsalted rice or with plain bread; freeze the reserved broth for a future unsalted stew.
Why it works: dilution lowers the salt concentration, while acid and slight sweetness rebalance how salty it tastes."""


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 780 characters;
    # the brief also caps the plan at 120 words.
    if not 1 <= len(PLAN) <= 780:
        raise ValueError(f"plan is {len(PLAN)} characters, gate is 1-780")
    if len(PLAN.split()) > 120:
        raise ValueError(f"plan is {len(PLAN.split())} words, cap is 120")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PLAN)


if __name__ == "__main__":
    main()
