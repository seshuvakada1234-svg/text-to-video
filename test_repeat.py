"""Offline integration test after initial setup. No user footage required."""
from pathlib import Path
import argparse
import hashlib
import subprocess
import sys
import tempfile
import json
import shutil


def check(home):
    runner = Path(__file__).with_name("create_video.py")
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        script = root/"sample.txt"
        script.write_text("The payment reached the bank. The fee was $2. Four people agreed.",encoding="utf8")
        first, second = root/"first", root/"second"
        for dest in (first,second):
            subprocess.run([sys.executable, runner, script, "--offline","--home",home,"--out",dest],check=True)
        hashes = json.loads((first/"checksums.json").read_text())
        if hashes != json.loads((second/"checksums.json").read_text()):
            raise ValueError("Fresh runs differ")
        copy = root/"copy.mp4"
        subprocess.run([sys.executable,runner,"--replay",first,"--out",copy],check=True)
        if hashlib.sha256(copy.read_bytes()).hexdigest() != hashes["movie.mp4"]:
            raise ValueError("Copy differs")
        if shutil.which("ffprobe"):
            streams = json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams",
                                                         "-of","json",copy]))["streams"]
            v,a = streams
            if (v["width"],v["height"],v["avg_frame_rate"],a["sample_rate"]) != (1920,1080,"30/1","48000"):
                raise ValueError("Stream mismatch")
            if abs(float(v["duration"])-float(a["duration"])) > .04:
                raise ValueError("Audio duration mismatch")
        (first/"captions.srt").write_text("changed")
        if subprocess.run([sys.executable,runner,"--verify",first],stderr=subprocess.DEVNULL).returncode == 0:
            raise ValueError("Expected changed captions to fail validation")
        print("Repeat, replay and tamper checks passed",hashes["movie.mp4"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--home",type=Path,default=Path.home()/".how-it-works")
    check(parser.parse_args().home)
