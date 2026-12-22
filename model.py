"""Fetch only the files recorded for the approved voice."""
import hashlib
import os
import shutil
import tempfile
import urllib.request
from pathlib import Path

REV = "3cadd1ee6394adea1bd021217a0e650ede09a323"
ROOT = "https://huggingface.co/Supertone/supertonic-3/resolve/"
MANIFEST = Path(__file__).with_name("Model-hashes.txt")


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def ensure(folder, offline=False):
    for line in MANIFEST.read_text().splitlines():
        expected, name = line.split("  ", 1)
        path = folder / name
        if path.exists():
            if digest(path) != expected:
                raise ValueError(f"Wrong model file {path}. Use a new model directory.")
            continue
        if offline:
            raise FileNotFoundError(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        print("Downloading", name, flush=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
            candidate = Path(tmp) / "download"
            for revision in (REV, "main"):
                try:
                    with urllib.request.urlopen(ROOT+revision+"/"+name, timeout=120) as src:
                        with candidate.open("wb") as dst:
                            shutil.copyfileobj(src, dst)
                    if digest(candidate) != expected:
                        raise ValueError("Model checksum mismatch for " + name)
                    os.replace(candidate, path)
                    break
                except OSError:
                    if revision == "main":
                        raise


if __name__ == "__main__":
    ensure(Path("../model"))
