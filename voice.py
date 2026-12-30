"""Local English Supertonic 3 M1 speech synthesis with checked model files."""

import argparse
import hashlib
import re
from pathlib import Path

import numpy as np
import soundfile as sf
from supertonic import TTS

WORDS = {
    "Nvidia": "Envidia",
    "Nasdaq": "Naz dack",
    "2025": "twenty twenty five",
    "1958": "nineteen fifty eight",
    "1968": "nineteen sixty eight",
    "1970": "nineteen seventy",
    "1976": "nineteen seventy six",
    "2008": "two thousand eight",
    "Paytm": "Pay T M",
    "QR": "Q R",
    "UPI": "U P I",
    "VisaNet": "Visa Net",
    "RuPay": "Roo Pay",
    "BankAmericard": "Bank Americard",
}


def generate(script, model, out):
    for line in Path(__file__).with_name("Model-hashes.txt").read_text().splitlines():
        expected, name = line.split("  ", 1)
        with (model / name).open("rb") as f:
            if hashlib.file_digest(f, "sha256").hexdigest() != expected:
                raise ValueError(f"Wrong model file: {name}")
    paragraphs = script.read_text(encoding="utf-8-sig").strip().splitlines()
    if not paragraphs:
        raise ValueError("Empty script")
    tts = TTS(
        model_dir=str(model),
        auto_download=False,
        intra_op_num_threads=2,
        inter_op_num_threads=1,
    )
    style = tts.get_voice_style("M1")
    sr = tts.sample_rate
    np.random.seed(48)
    out.mkdir(parents=True, exist_ok=False)
    with (out / "voice.log").open("w", encoding="utf8") as log:
        for i, paragraph in enumerate(paragraphs, 1):
            if not paragraph.strip():
                continue
            for j, original in enumerate(re.split(r"(?<=[.!?]) +", paragraph.strip())):
                spoken = original.strip("“”")
                for key, value in WORDS.items():
                    spoken = spoken.replace(key, value)
                x, _ = tts.synthesize(
                    spoken,
                    style,
                    total_steps=10,
                    speed=1.03,
                    lang="en",
                    silence_duration=0.21,
                )
                x = x.flatten()
                idx = np.flatnonzero(abs(x) > 0.004)
                if not len(idx):
                    raise ValueError(f"Silent take {i}_{j}")
                x = x[max(0, idx[0] - int(0.055 * sr)) : idx[-1] + int(0.11 * sr)]
                path = out / f"{i}_{j}.flac"
                sf.write(path, x, sr)
                print(
                    i,
                    j,
                    round(sf.info(path).duration, 3),
                    original,
                    file=log,
                    flush=True,
                )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("script", "model", "output"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    generate(args.script, args.model, args.output)
