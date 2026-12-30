"""Offline visual regression test. Run with the pinned render environment."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

import soundfile as sf

from pipeline import plan
from clean import draw, STYLES


class CleanEdition(unittest.TestCase):
    def test_reference_panels(self):
        digest = hashlib.sha256()
        for panel in range(14):
            image = draw(dict(text="", style="wall", panel=panel, frames=100), 81)
            self.assertEqual(image.size, (3840, 2160))
            digest.update(image.tobytes())
        self.assertEqual(digest.hexdigest(), "9474722ecb8a1e66b3119b16674fcea2d0dbfcc9fceb9cf8d933ba4751c7bb5c")

    def test_board(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            shots = base / "shots"
            shots.mkdir()
            (base / "voice.log").write_text("1 0 1.0 A $2 example.\n")
            sf.write(base / "1_0.flac", [0.] * 44100, 44100)
            board = shots / "board.json"
            for style in STYLES:
                board.write_text(json.dumps({"1_0": {"style":style}}))
                row, = plan(base, shots)
                self.assertEqual(row["style"], style)
                self.assertEqual(row["speech"], 30)
                self.assertEqual(draw(row, 20).size, (3840, 2160))
            board.write_text('{"1_0":{"style":"wall","panel":14}}')
            with self.assertRaises(ValueError):
                plan(base, shots)


if __name__ == "__main__":
    unittest.main()
