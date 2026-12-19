"""Recover a movie and soundtrack from an offline archive without re-encoding."""
import argparse
import hashlib
import shutil
import tempfile
import zipfile
from pathlib import Path

MOVIE = "62805cbb4bc11dd4ffd1dc32fc065d8b6dfc95a9f45fd0c4607b5d2cc807074a"
AUDIO = "9ae712987529e335559542fa62e20c885ccc89d736ca61c291ce08d62985a230"


def checksum(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def recover(backup, folder):
    folder.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(backup) as z, tempfile.TemporaryDirectory(dir=folder) as tmp:
        if "Audio/trim.m4a" in z.namelist():
            movie = ["Drafts/Visa-92-shot.mp4"]
            audio = ["Audio/trim.m4a"]
        else:
            movie = [f"text-to-video/parts/visa.{i:03}" for i in range(6)]
            audio = ["text-to-video/archive/Audio/trim.m4a"]
        for target, pieces, expected, limit in [
            ("Visa-92-shot.mp4", movie, MOVIE, 171000000),
            ("Voice-A-mix.m4a", audio, AUDIO, 19000000),
        ]:
            path = folder / target
            if not path.exists():
                if sum(z.getinfo(n).file_size for n in pieces) > limit:
                    raise ValueError("Unexpected backup size")
                local = Path(tmp) / target
                with local.open("wb") as dst:
                    for piece in pieces:
                        with z.open(piece) as src:
                            shutil.copyfileobj(src, dst)
                if checksum(local) != expected:
                    raise ValueError(f"Backup mismatch for {target}")
                local.rename(path)
            if checksum(path) != expected:
                raise ValueError(f"Existing file differs. Choose another folder for {target}")
            print("Verified", path, expected)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("backup", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    recover(args.backup, args.output)
