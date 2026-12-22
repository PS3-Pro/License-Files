"""Publish a deterministic availability-only index (filenames, no file bytes)."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "files"
OUT = ROOT / ".github" / "rap-index.txt"
CONTENT_ID = re.compile(r"[A-Za-z0-9_-]{36}")

def main():
    ids = sorted({
        path.stem for path in SOURCE.iterdir()
        if path.is_file() and path.suffix == ".rap" and CONTENT_ID.fullmatch(path.stem)
    })
    if not ids:
        raise RuntimeError("No valid RAP filenames found; refusing to replace index")
    text = "# PSN RAP index v1\n" + "\n".join(ids) + "\n"
    if not OUT.exists() or OUT.read_bytes() != text.encode("utf-8"):
        tmp = OUT.with_suffix(".tmp")
        tmp.write_bytes(text.encode("utf-8"))
        tmp.replace(OUT)
    print(f"Availability index: {len(ids)} unique entries ({len(text.encode('utf-8'))} bytes)")

if __name__ == "__main__":
    main()
