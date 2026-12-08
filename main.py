"""One-Line Memecoin Pitch entry.

Writes the pitch (one sentence, 1-160 chars) to /output/entry.txt
through the standard output resolver.
"""

import os

ENTRY_TEXT = (
    "$WARRANTY - the first memecoin that expires the day after you buy "
    "it, exactly like everything else you own."
)


def check_entry_text(text):
    """Gate mirror: UTF-8, 1-160 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > 160:
        raise ValueError("entry text over 160 characters: %d" % len(text))
    text.encode("utf-8")


def pick_output_path():
    """Pick where entry.txt goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    (directory) -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")

    return "/output/entry.txt"


def write_entry(path):
    """Write the pitch to path, creating parents, mode 0644."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def main():
    check_entry_text(ENTRY_TEXT)
    try:
        write_entry(pick_output_path())
    except OSError:
        # /output unwritable: last resort is the working directory.
        write_entry(os.path.join(os.getcwd(), "entry.txt"))


if __name__ == "__main__":
    main()
