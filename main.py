import os
import sys


def count_fields(line):
    # Empty line still has its one empty field, so start at one.
    # Each comma outside a quoted section adds one more field.
    count = 1
    in_quotes = False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == '"':
            if in_quotes and i + 1 < len(line) and line[i + 1] == '"':
                # Doubled quote inside a quoted section: one literal quote.
                i += 2
                continue
            in_quotes = not in_quotes
        elif ch == "," and not in_quotes:
            count += 1
        i += 1
    return count


def read_input():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    # Prefer the plain text input file; fall back to any file present.
    for name in ("input.txt", "input", "data.txt", "cases.txt"):
        path = os.path.join(input_dir, name)
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8", newline="") as f:
                return f.read()
    if os.path.isdir(input_dir):
        for name in sorted(os.listdir(input_dir)):
            path = os.path.join(input_dir, name)
            if os.path.isfile(path):
                with open(path, "r", encoding="utf-8", newline="") as f:
                    return f.read()
    if len(sys.argv) > 1 and os.path.isfile(sys.argv[1]):
        with open(sys.argv[1], "r", encoding="utf-8", newline="") as f:
            return f.read()
    if not sys.stdin.isatty():
        return sys.stdin.read()
    return ""


def main():
    text = read_input()
    # Normalise line endings, keep every line including empty ones.
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = text.split("\n")
    if lines and lines[-1] == "" and text.endswith("\n"):
        lines.pop()
    if text == "":
        lines = []
    results = [str(count_fields(line)) for line in lines]
    output = "\n".join(results)
    if output:
        output += "\n"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in ("output.txt", "entry.txt"):
        path = os.path.join(output_dir, name)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(output)
        os.chmod(path, 0o644)
    sys.stdout.write(output)


if __name__ == "__main__":
    main()
