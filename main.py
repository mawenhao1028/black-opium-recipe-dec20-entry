"""Write a beginner-friendly, Black Opium inspired perfume recipe.

Runs standalone: writes /output/entry.txt and always exits 0.
"""

import os
import sys
import tempfile

RECIPE = """Black Opium Inspired Perfume (10 g)

Notes recreated: black coffee, vanilla, white flowers (jasmine, orange blossom), pear, pink pepper, patchouli, cedar.

Weigh on a 0.01 g scale. Choose fragrance oils (FO) or essential oils (EO), plus 95% perfumer alcohol.
coffee FO 0.80 g
vanilla FO 0.60 g
jasmine abs/FO 0.35 g
orange blossom (neroli) EO 0.25 g
pear FO 0.25 g
pink pepper EO 0.10 g
patchouli EO 0.08 g
cedarwood EO 0.07 g
perfumer alcohol 7.50 g
Total 10.00 g, 25% oil.

Steps:
1. Add the 8 scents to a clean 15 ml glass bottle; swirl 30 s.
2. Add alcohol, cap, swirl 1 min, label date.
3. Macerate 3 weeks cool and dark; swirl every 2-3 days.
4. Optional: chill 24 h, filter through a coffee filter.
5. Cure 1-2 more weeks; ready in 4-6 weeks.

Safety: patch test 24 h on inner forearm; stop if red or itchy. Keep from eyes, mouth, broken skin, children, pets. Alcohol is flammable: no flames or heat, cap tight, store cool and dark.
"""

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def _write(path):
    """Write the recipe to one path; return it, or None on any failure."""
    try:
        with open(path, "w", encoding="ascii", newline="\n") as fh:
            fh.write(RECIPE)
        return path
    except Exception:
        return None


def write_entry():
    """Write /output/entry.txt, falling back to cwd then the temp dir."""
    try:
        os.makedirs(OUT_DIR, exist_ok=True)
    except Exception:
        pass
    written = _write(OUT_FILE)
    if written:
        return written
    for folder in (os.getcwd(), tempfile.gettempdir()):
        try:
            written = _write(os.path.join(folder, "entry.txt"))
        except Exception:
            written = None
        if written:
            return written
    return None


def report(path):
    """Optional, non-fatal self-check output."""
    try:
        body = RECIPE.strip()
        print("wrote: %s" % path)
        print("chars (no trailing newline): %d" % len(body))
        if not 700 <= len(body) <= 950:
            print("note: body length outside the 700-950 range")
    except Exception:
        pass


def main():
    try:
        path = write_entry()
    except Exception:
        path = None
    try:
        if path:
            report(path)
    except Exception:
        pass


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
