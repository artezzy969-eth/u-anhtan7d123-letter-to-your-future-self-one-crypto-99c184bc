"""Write one letter to the writer's future self to /output/entry.txt.

Stdlib only. The output directory is taken from the MAKEFUN_OUTPUT_DIR
environment variable when set, otherwise /output. The file is written
atomically (temp file + os.replace) and chmodded 0644.
"""

import os
import tempfile

LETTER = (
    "Dear Future Me,\n"
    "\n"
    "Remember the morning you bought that coin at the top because the "
    "chart was green and the group chat was cheering? You watched it "
    "halve by lunch, refreshing the price like the number owed you an "
    "apology. It didn't. It just was.\n"
    "\n"
    "Now, before you buy anything, you write one sentence on a sticky "
    "note: why this, why now. If you cannot write it, you do not buy.\n"
    "\n"
    "Be patient with yourself. Learning is allowed to be slow.\n"
    "\n"
    "Love,\n"
    "Me\n"
)


def main():
    data = LETTER.encode("utf-8")
    # Gate: the entry must be 1-500 UTF-8 chars and not only whitespace.
    text = LETTER
    if not (1 <= len(text) <= 500) or not text.strip():
        raise ValueError("letter must be 1-500 chars, not only whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
