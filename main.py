"""Funniest "I'm Not a Robot" Proof Wins — round 2 entry.

The proof is one sentence: three very human mistakes, each one showing
empathy for a user-interface element a bot would never care about, then
the punchline — a bot would have passed in 0.3 seconds. The finished
line is assembled from its clauses and every property it must have is
recomputed from those clauses, never trusted from a literal.
"""

import os
import sys

# The three human mistakes, in the order they happened. Each one is a
# thing a person does to a CAPTCHA that only a person would do.
MISTAKE_CLAUSES = [
    "failed the CAPTCHA twice",
    "clicked the fire hydrant because it looked lonely",
    "asked the checkbox if it was having a bad day",
]

# The punchline: what a bot does instead, and how fast.
BOT_CLAUSE = "a bot would have passed in 0.3 seconds"


def join_clauses(clauses):
    """Join the mistake clauses with commas and an Oxford-style 'and'."""
    if len(clauses) < 2:
        return "".join(clauses)
    return ", ".join(clauses[:-1]) + ", and " + clauses[-1]


def build_line():
    """Assemble the proof line from its human mistakes and the bot contrast."""
    mistakes = join_clauses(MISTAKE_CLAUSES)
    return "I " + mistakes + ", while " + BOT_CLAUSE + "."


def expected_words():
    """Word count of the line, recomputed from its parts.

    "I" (1) + the mistake clauses + "and" (1) + "while" (1) + the bot
    clause. The commas carry no words.
    """
    total = 1  # "I"
    total += sum(len(clause.split()) for clause in MISTAKE_CLAUSES)
    total += 1  # "and" before the last mistake
    total += 1  # "while"
    total += len(BOT_CLAUSE.split())
    return total


def expected_commas():
    """Comma count of the line, recomputed from its parts.

    One comma between each pair of mistake clauses, plus one before
    "while": (n - 1) + 1 = n commas for n mistakes.
    """
    return len(MISTAKE_CLAUSES)


def verify_line(line):
    """Verify the required properties of the finished line."""
    problems = []
    if len(line.split()) != expected_words():
        problems.append(
            "word count is %d, expected %d"
            % (len(line.split()), expected_words())
        )
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if not line.endswith("."):
        problems.append("line does not end with a full stop")
    if line.count(".") != 2:
        problems.append("line is not a single sentence with one decimal")
    if line.count(",") != expected_commas():
        problems.append(
            "comma count is %d, expected %d"
            % (line.count(","), expected_commas())
        )
    if not line.startswith("I "):
        problems.append("line does not start with 'I '")
    for clause in MISTAKE_CLAUSES:
        if clause not in line:
            problems.append("line lost a mistake: " + clause)
    if BOT_CLAUSE not in line:
        problems.append("line lost the bot contrast")
    if "0.3" not in line:
        problems.append("line lost the bot's time")
    return problems


def main():
    line = build_line()
    problems = verify_line(line)
    if problems:
        for problem in problems:
            print("check failed: " + problem, file=sys.stderr)
        return 1
    print(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        with open(path, "r", encoding="utf-8") as handle:
            written = handle.read()
        if written != line + "\n":
            print("check failed: entry.txt read-back mismatch", file=sys.stderr)
            return 1
        if written.count("\n") != 1:
            print("check failed: entry.txt is not exactly one line", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
