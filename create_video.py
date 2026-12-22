"""Run the pinned local pipeline or replay a previously frozen render."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import venv
from model import ensure, digest

HERE = Path(__file__).resolve().parent


def environment(home, offline):
    if sys.version_info[:2] != (3, 12):
        raise SystemExit("Use Python 3.12 or the Docker image.")
    lock = HERE / "requirements.txt"
    folder = home / ("env-" + digest(lock)[:16])
    python = folder / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    marker = folder / "ready"
    if not (python.exists() and marker.exists()):
        if offline:
            raise SystemExit("Run online once to install the locked environment.")
        venv.create(folder, with_pip=True)
        subprocess.run([python, "-m", "pip", "install", "--disable-pip-version-check",
                        "--no-cache-dir", "--require-hashes", "--only-binary=:all:",
                        "-r", lock], check=True)
        subprocess.run([python, "-m", "pip", "check"], check=True)
        marker.touch()
    return python


def verify(folder):
    files = json.loads((folder / "checksums.json").read_text())
    if not {"movie.mp4", "mix.m4a", "captions.srt", "timeline.json"} <= files.keys():
        raise ValueError("Incomplete render manifest")
    for name, expected in files.items():
        path = (folder / name).resolve()
        if not path.is_relative_to(folder.resolve()) or digest(path) != expected:
            raise ValueError(f"Checksum mismatch: {name}")
    print("Verified", len(files), "files", flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("script", nargs="?", type=Path)
    p.add_argument("--home", type=Path, default=Path.home()/".how-it-works")
    p.add_argument("--model", type=Path)
    p.add_argument("--out", type=Path)
    p.add_argument("--shots", type=Path)
    p.add_argument("--offline", action="store_true")
    p.add_argument("--setup", action="store_true")
    p.add_argument("--replay", type=Path)
    p.add_argument("--verify", type=Path)
    a = p.parse_args()
    if a.verify:
        verify(a.verify)
        return
    if a.replay:
        verify(a.replay)
        dest = a.out or Path("replay.mp4")
        with dest.open("xb") as f, (a.replay/"movie.mp4").open("rb") as src:
            shutil.copyfileobj(src, f)
        if digest(dest) != digest(a.replay/"movie.mp4"):
            raise ValueError("Replay copy failed")
        print(dest)
        return
    if not a.setup and not (a.script and a.script.is_file()):
        p.error("Provide a UTF-8 narration script.")
    if a.shots and not a.shots.is_dir():
        p.error("Missing shots folder")
    model = a.model or a.home/"model"
    if not a.setup:
        dest = a.out or a.script.with_suffix(".render")
        if dest.exists():
            p.error("Output exists. Use --replay or choose a new --out folder.")
    python = environment(a.home, a.offline)
    ensure(model, a.offline)
    if a.setup:
        print("Ready")
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        result = Path(tmp)/"render"
        subprocess.run([python, "-I", HERE/"pipeline.py", a.script.resolve(), model.resolve(),
                        result.resolve(), *([a.shots.resolve()] if a.shots else [])], check=True)
        hashes = {f.relative_to(result).as_posix(): digest(f) for f in sorted(result.rglob("*")) if f.is_file()}
        (result/"checksums.json").write_text(json.dumps(hashes, indent=2))
        verify(result)
        result.rename(dest)
    print(dest/"movie.mp4")


if __name__ == "__main__":
    main()
