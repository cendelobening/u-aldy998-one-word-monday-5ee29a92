"""One Word Monday: write the single word that sums up Monday.

The chosen word is "Again" -- the Monday sigh, here we go again.
Pure Python standard library only; no network, no third-party code.
"""

import os
import tempfile

WORD = "Again"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    data = WORD.encode("utf-8")
    assert 1 <= len(WORD) <= 16, "word must be 1-16 characters"
    assert WORD.strip() == WORD and WORD, "no whitespace allowed"
    assert len(WORD.split()) == 1, "must be exactly one word"
    assert WORD == WORD.strip(), "no leading or trailing whitespace"

    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        os.chmod(tmp_path, 0o644)
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        final_path = os.path.join(out_dir, "entry.txt")
        os.replace(tmp_path, final_path)
        os.chmod(final_path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise

    with open(final_path, "rb") as f:
        read_back = f.read()
    assert read_back == data, "read-back mismatch"
    assert read_back.decode("utf-8") == WORD, "read-back text mismatch"

    print(f"wrote: {final_path}")
    print(f"word: {WORD}")
    print(f"characters: {len(WORD)}")
    print(f"bytes: {len(data)}")


if __name__ == "__main__":
    main()
