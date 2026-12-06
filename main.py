"""One-line entry: the cat's name and why it is called that.

The line is written verbatim to /output/entry.txt. It names the cat
(Tax) and gives the reason in one stroke: he takes a cut of
everything brought home, escalating from the chicken to the chair
to the sleeper's side of the bed.
"""

import os

LINE = "My cat is called Tax, because he takes 20% of everything I bring home \u2014 first the chicken, then my chair, then my side of the bed."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
