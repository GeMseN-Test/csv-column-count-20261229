import os


def count_fields(line):
    # Fast path: no quote means every comma separates a field.
    if 34 not in line:
        return line.count(44) + 1
    count = 1
    in_quotes = False
    i = 0
    n = len(line)
    while i < n:
        ch = line[i]
        if ch == 34:
            if in_quotes and i + 1 < n and line[i + 1] == 34:
                i += 2
                continue
            in_quotes = not in_quotes
        elif ch == 44 and not in_quotes:
            count += 1
        i += 1
    return count


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(input_dir))
    in_name = next((x for x in names if x.endswith(".in")), names[0])
    with open(os.path.join(input_dir, in_name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"" and data.endswith(b"\n"):
        lines.pop()
    if data == b"":
        lines = []
    out = b"".join(b"%d\n" % count_fields(line) for line in lines)
    os.makedirs(output_dir, exist_ok=True)
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else "output.out"
    path = os.path.join(output_dir, out_name)
    with open(path, "wb") as f:
        f.write(out)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
