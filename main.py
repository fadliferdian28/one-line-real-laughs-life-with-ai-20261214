"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original one-liner about daily life with an AI
assistant to entry.txt in the output directory.
"""

import os

LINE = "I typed 'I'm fine' and my assistant quietly ordered soup and cancelled my 9am."

# The joke: the assistant reads between the lines better than most people,
# and acts on it without being asked — care as a punchline.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
