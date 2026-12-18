# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow", "uharfbuzz", "freetype-py"]
# ///
"""Usage: uv run render.py <cover script> <banner.png> [<instagram.png>]

Runs a cover script with `pixelart` importable: the script defines main(out, ig_out=None).
"""
import sys

sys.dont_write_bytecode = True

import importlib.util  # noqa: E402
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))


def load(path):
    spec = importlib.util.spec_from_file_location("cover", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__.splitlines()[0])
    load(sys.argv[1]).main(*sys.argv[2:4])
