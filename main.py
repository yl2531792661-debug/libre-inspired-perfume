"""Libre-inspired kitchen perfume for a make.fun bounty.

Lavender and orange blossom over musk and vanilla, weighed in grams.
Revised: every note in grams, patch-test note kept last.
"""
import os

ENTRY = """Libre-Inspired Kitchen Perfume (30 g bottle, original interpretation)
Top: mandarin oil 1.2 g, blackcurrant bud absolute 0.3 g, petitgrain oil 0.6 g.
Heart: lavender oil 2.4 g, orange blossom absolute 1.2 g, jasmine absolute 0.9 g.
Base: ambrette musk 1.5 g, vanilla absolute 0.9 g, cedarwood oil 1.2 g, ambroxan 0.6 g.
Perfumer's alcohol 19.2 g.
1. Weigh the base into a clean glass bottle, then the heart, then the top notes.
2. Add the alcohol, cap, and roll gently for one minute; do not shake hard.
3. Macerate 14 days in a dark cupboard, rolling once a day; rest 2 more days before wearing.
4. Patch-test one drop on the inner elbow and wait 24 hours before first use; stop if it irritates."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 800
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
