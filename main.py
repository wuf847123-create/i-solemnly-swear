"""I Solemnly Swear.

Entry for the make.fun bounty "Deny Everything: The Cat on the
Keyboard": a round orange-and-white kitten sits directly on a black
keyboard, one white paw raised solemnly beside its cheek like a
witness swearing an oath, pink pads to the viewer, while its other
paw stays planted on the keys and the monitor behind fills with
glowing gibberish ending in a long run of repeated letters. The
cat is still typing throughout its denial.

The program copies the bundled 1024x1024 entry.png to the output
directory, byte for byte, so repeated runs produce identical output.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main() -> None:
    data = SOURCE.read_bytes()
    # The gate: a whole PNG, at most 1 MiB, exactly 1024 by 1024.
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert len(data) <= 1024 * 1024, "entry.png is over 1 MiB"
    # IHDR follows the signature: length (4), type (4), then width and
    # height as big-endian 32-bit integers. Fail loudly here rather
    # than at grading if the picture is ever swapped for a wrong size.
    assert data[12:16] == b"IHDR", "entry.png has no IHDR chunk"
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    # Read the copy back: the grader must receive exactly the picture
    # that passed the gate above, never a truncated or swapped file.
    written = target.read_bytes()
    assert written == data, "copied entry.png differs from the source"
    print(f"Wrote {target} ({len(written)} bytes, verified identical)")


if __name__ == "__main__":
    main()
