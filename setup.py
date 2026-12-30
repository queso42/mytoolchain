import os
from pathlib import Path

config = Path(".config")
lines = config.read_text().splitlines()

keys = (
    "CT_PREFIX_DIR=",
    "CT_LOCAL_TARBALLS_DIR=",
    "CT_SAVE_TARBALLS=",
    "CT_LOCAL_PATCH_DIR=",
    "CT_PATCH_",
)

lines = [
    line for line in lines
    if not line.startswith(keys)
    and not line.startswith("# CT_PATCH_")
]

patch_dir = Path(os.environ["GITHUB_WORKSPACE"]) / "patches"

if not patch_dir.is_dir():
    raise SystemExit(f"Patch directory missing: {patch_dir}")

lines.extend([
    f'CT_PREFIX_DIR="{os.environ["CT_PREFIX"]}"',
    'CT_LOCAL_TARBALLS_DIR="${HOME}/src"',
    'CT_SAVE_TARBALLS=y',
    f'CT_LOCAL_PATCH_DIR="{patch_dir}"',
    'CT_PATCH_BUNDLED_LOCAL=y',
])

config.write_text("\n".join(lines) + "\n")
