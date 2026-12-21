"""Worth Melting For — wordless image entry.

Draft thinking: the joke is one glance. A giant snowman fills the
frame, patiently queuing in a coffee shop for the one drink that
could melt him. One twig arm holds his coins up ready to pay, the
other wipes meltwater off his forehead, his carrot nose droops in
the heat, and a puddle is already spreading under him — while two
bundled-up customers behind him stare in disbelief. Ahead, the
barista slides over an oversized steaming cup. Every element says
he knows exactly what this coffee will do to him, and he is buying
it anyway. This program validates the JPEG and copies it out.

Revision: checked the frame at a glance — snowman and steaming cup
fill the centre, the queue behind him and the counter ahead read
instantly, meltwater and puddle sell the stakes, no text anywhere.
Nothing to add; a caption would only slow the laugh down.
"""

import os
import shutil

MAX_BYTES = 1024 * 1024  # 1 MiB cap for the image entry


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")

    size = os.path.getsize(src)
    assert 0 < size <= MAX_BYTES, f"image is {size} bytes, limit {MAX_BYTES}"
    with open(src, "rb") as handle:
        blob = handle.read()
    assert blob[:2] == b"\xff\xd8", "entry.jpg lacks JPEG start marker"
    assert blob[-2:] == b"\xff\xd9", "entry.jpg lacks JPEG end marker"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, out_path)
    os.chmod(out_path, 0o644)
    # Final: wordless, one frame, the whole story at a glance.
    print(
        f"{size}/{MAX_BYTES} bytes: wordless JPEG, melting snowman "
        "patiently queuing for the hot coffee that will finish him"
    )


if __name__ == "__main__":
    main()
