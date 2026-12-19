"""Assemble one local clip or image per spoken sentence into a review cut."""
import argparse
import json
import subprocess as sp
import tempfile
from pathlib import Path
import soundfile as sf


def stamp(frame):
    s, ms = divmod(round(frame * 1000 / 30), 1000)
    return f"{s//3600:02}:{s//60%60:02}:{s%60:02},{ms:03}"


def build(takes, shots, dest):
    rows = []
    for line in (takes / "voice.log").read_text(encoding="utf8").splitlines():
        i, j, _, text = line.split(" ", 3)
        key = f"{int(i)}_{int(j)}"
        audio = takes / (key + ".flac")
        info = sf.info(audio)
        if info.channels != 1 or info.samplerate != 44100:
            raise ValueError(f"Expected mono 44100 Hz at {audio}")
        files = [p for p in shots.glob(key + ".*") if p.suffix.lower() in
                 {".mp4", ".mov", ".png", ".jpg", ".jpeg"}]
        if len(files) != 1:
            raise ValueError(f"Provide exactly one local visual for {key}")
        rows.append((audio, files[0], text, (info.frames + 1469)//1470))
    if not rows:
        raise ValueError("No narration")
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() or dest.with_suffix(".srt").exists() or dest.suffix.lower() != ".mp4":
        raise ValueError("Choose an unused MP4 and SRT name")
    ff = ["ffmpeg", "-nostdin", "-v", "error", "-n"]
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        folder = Path(tmp)
        cues, start = [], 0
        with sf.SoundFile(folder/"speech.wav", "w", 44100, 1) as wav:
            for idx, (audio, clip, text, duration) in enumerate(rows, 1):
                lead = 29 if idx == 1 else 4
                frames = lead + duration + (24 if idx == len(rows) else 8)
                wav.write([0.0] * (lead * 1470))
                samples, _ = sf.read(audio)
                wav.write(samples)
                wav.write([0.0] * ((frames-lead)*1470-len(samples)))
                cues.append(f"{idx}\n{stamp(start+lead)} --> {stamp(start+lead+duration)}\n{text}\n\n")
                start += frames
                loop = (["-stream_loop", "-1"] if clip.suffix.lower() in {".mp4", ".mov"}
                        else ["-loop", "1", "-framerate", "30"])
                sp.run(ff + loop + ["-i", str(clip.resolve()), "-an", "-vf",
                    "fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1",
                    "-frames:v", str(frames), "-c:v", "libx264", "-crf", "18", "-preset",
                    "veryfast", "-pix_fmt", "yuv420p", str(folder/f"{idx}.mp4")], check=True)
        (folder/"list.txt").write_text("".join(f"file '{i}.mp4'\n" for i in range(1,len(rows)+1)))
        sp.run(ff + ["-f","concat","-safe","1","-i","list.txt","-i","speech.wav",
            "-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-ar","48000",
            "-ac","2","-af","highpass=f=52,loudnorm=I=-14:TP=-1.6:LRA=8",
            "-movflags","+faststart","review.mp4"],cwd=folder,check=True)
        movie = folder/"review.mp4"
        streams = json.loads(sp.check_output(["ffprobe","-v","error","-show_streams",
                                              "-of","json",str(movie)]))["streams"]
        v, a = streams
        if int(v["nb_frames"]) != start or abs(float(a["duration"])-start/30) > .08:
            raise ValueError("Frame count or audio duration mismatch")
        sp.run(["ffmpeg","-v","error","-xerror","-i",str(movie),"-f","null","-"],check=True)
        movie.rename(dest)
        dest.with_suffix(".srt").write_text("".join(cues),encoding="utf8")
        print(start, "frames verified")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("takes","shots","destination"):
        parser.add_argument(key, type=Path)
    args = parser.parse_args()
    build(args.takes,args.shots,args.destination)
