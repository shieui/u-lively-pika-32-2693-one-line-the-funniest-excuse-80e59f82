"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "Can't come in: my toddler flushed my car keys, locked us in the "
    "bathroom, and is negotiating our release for unlimited screen "
    "time and snacks."
)


def write_atomically(path, text):
    """Write via a sibling temp file so entry.txt is never half-written."""
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(text)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


MAX_CHARS = 160


def check_line(line):
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")


def main():
    check_line(LINE)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_atomically(path, LINE + "\n")
    with open(path, encoding="utf-8") as fh:
        if fh.read() != LINE + "\n":
            raise RuntimeError("entry.txt read-back does not match the line")


if __name__ == "__main__":
    main()
