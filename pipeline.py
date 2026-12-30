"""Synthesize, time, mix, animate, encode and validate."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from types import SimpleNamespace
import json
import subprocess as sp
import tempfile
import imageio_ffmpeg as io
import soundfile as sf
from PIL import Image, ImageOps
from voice import generate
from clean import choose, draw, STYLES, S

W, H = S
from score import mix
from film import stamp

FF = [io.get_ffmpeg_exe(), "-nostdin", "-loglevel", "error", "-xerror", "-n"]
ENC = ["-threads", "1", "-fflags", "+bitexact", "-flags:a", "+bitexact"]


def plan(takes, shots):
    log = (takes / "voice.log").read_text(encoding="utf8").splitlines()
    cursor, rows = 0, []
    for idx, line in enumerate(log, 1):
        i, j, _, s = line.split(" ", 3)
        key = f"{int(i)}_{int(j)}"
        clip = []
        if shots:
            clip = [
                f
                for f in shots.glob(key + ".*")
                if f.suffix.lower() in {".mp4", ".mov", ".jpg", ".jpeg", ".png"}
            ]
        if len(clip) > 1:
            raise ValueError(f"Ambiguous visual for {key}")
        info = sf.info(takes / (key + ".flac"))
        if info.samplerate != 44100 or info.channels != 1:
            raise ValueError("Expected 44.1 kHz mono speech")
        speech = (info.frames + 1469) // 1470
        lead = 29 if idx == 1 else 4
        frames = lead + speech + (24 if idx == len(log) else 8)
        rows.append(
            dict(
                index=idx,
                key=key,
                text=s,
                start=cursor,
                lead=lead,
                speech=speech,
                frames=frames,
                shot=clip[0].name if clip else None,
                style="footage" if clip else choose(s),
            )
        )
        cursor += frames
    if shots and (shots / "board.json").exists():
        board = json.loads((shots / "board.json").read_text(encoding="utf8"))
        by_key = {r["key"]: r for r in rows}
        if not isinstance(board, dict):
            raise ValueError("Expected a storyboard object")
        for k, direction in board.items():
            if k not in by_key or by_key[k]["shot"]:
                raise ValueError(f"Unknown or duplicate visual for {k}")
            if not isinstance(direction, dict) or set(direction) - {
                "style",
                "headline",
                "subtitle",
                "screen",
                "panel",
            }:
                raise ValueError(f"Invalid direction for {k}")
            if direction.get("style") not in (*STYLES, "wall"):
                raise ValueError(f"Invalid style for {k}")
            if direction["style"] == "wall" and direction.get("panel") not in range(14):
                raise ValueError("Choose a Wall Street panel from 0 to 13")
            by_key[k].update(direction)
    return rows


def visuals(row, shots):
    name = row["shot"]
    photo = decoder = None
    if name and name.lower().endswith((".mp4", ".mov")):
        decoder = io.read_frames(
            str(shots / name),
            input_params=["-stream_loop", "-1"],
            output_params=[
                "-vf",
                f"fps=30,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1",
            ],
        )
        next(decoder)
    elif name:
        with Image.open(shots / name) as img:
            photo = ImageOps.fit(img.convert("RGB"), (W, H))
    try:
        for f in range(row["frames"]):
            if decoder:
                photo = Image.frombytes("RGB", (W, H), next(decoder))
            yield draw(row, f, photo)
    finally:
        if decoder:
            decoder.close()


def render(script, model, out, shots=None):
    takes = out / "takes"
    generate(script, model, takes)
    rows = plan(takes, shots)
    (out / "timeline.json").write_text(
        json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf8"
    )
    cues, timing = [], []
    for r in rows:
        a = r["start"]
        b = a + r["lead"]
        z = b + r["speech"]
        cues.append(f'{r["index"]}\n{stamp(b)} --> {stamp(z)}\n{r["text"]}\n\n')
        i, j = map(int, r["key"].split("_"))
        timing.append((i, j, 1, r["text"], a, b, z, a + r["frames"]))
    (out / "captions.srt").write_text("".join(cues), encoding="utf8")
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        raw = Path(tmp) / "mix.raw"
        with raw.open("wb") as stream:
            group = []
            for item in timing:
                group.append(item)
                if item[-1] - group[0][4] >= 1800 or item is timing[-1]:
                    mix(1, group, SimpleNamespace(stdin=stream), takes)
                    group = []
        sp.run(
            FF
            + [
                "-f",
                "f32le",
                "-ar",
                "44100",
                "-ac",
                "2",
                "-i",
                raw,
                "-af",
                f"highpass=f=52,loudnorm=I=-14:TP=-1.6:LRA=8,aresample=48000,apad,atrim=end_sample={timing[-1][-1]*1600},asetpts=N/SR/TB",
                "-ar",
                "48000",
                "-c:a",
                "aac",
                "-b:a",
                "160k",
                *ENC,
                out / "mix.m4a",
            ],
            check=True,
        )
    movie = out / "movie.mp4"
    cmd = FF + [
        "-f",
        "rawvideo",
        "-s",
        "3840x2160",
        "-pix_fmt",
        "rgb24",
        "-r",
        "30",
        "-i",
        "-",
        "-i",
        out / "mix.m4a",
        "-map",
        "0:v",
        "-map",
        "1:a",
        "-c:a",
        "copy",
        "-c:v",
        "libx264",
        "-threads",
        "4",
        "-preset",
        "superfast",
        "-crf",
        "20",
        "-pix_fmt",
        "yuv420p",
        "-map_metadata",
        "-1",
        "-fflags",
        "+bitexact",
        "-flags:v",
        "+bitexact",
        "-movflags",
        "+faststart",
        movie,
    ]
    with sp.Popen(cmd, stdin=sp.PIPE) as proc:
        try:
            for r in rows:
                print("Scene", r["index"], r["style"], flush=True)
                for image in visuals(r, shots):
                    proc.stdin.write(image.tobytes())
        finally:
            proc.stdin.close()
        if proc.wait():
            raise RuntimeError("Encoding failed")
    check = sp.check_output(
        FF
        + [
            "-i",
            movie,
            "-map",
            "0:v",
            "-map",
            "0:a",
            "-progress",
            "pipe:1",
            "-f",
            "null",
            "-",
        ]
    )
    count = [int(x[6:]) for x in check.splitlines() if x.startswith(b"frame=")][-1]
    if count != timing[-1][-1]:
        raise ValueError("Decoded frame count differs")
    print(count, "frames decoded")


if __name__ == "__main__":
    render(*map(Path, sys.argv[1:]))
