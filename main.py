"""Lift, Don't Scrape: one-line entry for make.fun.

The program writes exactly one line - exactly three steps to save the top layer of a scorched rice pot - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 276 UTF-8 characters, inside the 1-280 gate.
"""
import os

LINE = '1) Off the heat: pot on a cold wet towel, lid on, 5 minutes — steam loosens the top layer, scorch stops. 2) Lift, never scrape: spoon only fluffy rice into a warm bowl, leaving browned grains behind. 3) Fluff with a fork; butter or a squeeze of lemon erases the smoky whisper.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
