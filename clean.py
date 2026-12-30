import math, re, textwrap
from pathlib import Path
import numpy as np

FONT = Path(__file__).resolve().parent / "fonts"
from PIL import Image, ImageDraw, ImageFont, ImageOps
from functools import lru_cache

R = []
S = 3840, 2160
D = "#040a18"
W = "#fff9ed"
G = "#ffbd42"
B = "#63c9ff"
A = "#246bdb"
M = "#66e4af"


@lru_cache(140)
def ft(s, k):
    return ImageFont.truetype(
        str(FONT / "DejaVu")
        + ["SansCondensed-Bold", "SansMono", "Serif-Italic", "Sans"][k]
        + ".ttf",
        s,
    )


@lru_cache(2000)
def size(t, s, k, w):
    f = ft(s, k)
    return min(s, int(s * w / max(1, f.getlength(t))))


def label(im, x, y, t, s, c=W, k=0, w=1650, anchor="lm"):
    f = ft(size(t, round(2 * s), k, w * 2), k)
    ImageDraw.Draw(im).text((round(2 * x), round(2 * y)), t, c, font=f, anchor=anchor)


def rect(im, x, y, w, h, c, r=0):
    ImageDraw.Draw(im).rounded_rectangle(
        (round(2 * x), round(2 * y), round(2 * (x + w)), round(2 * (y + h))),
        int(2 * r),
        fill=c,
    )


Y, X = np.mgrid[:270, :480]
F = np.exp(-((X - 319) ** 2 + (Y - 116) ** 2) / 32600)
bg = Image.fromarray(np.uint8([4, 10, 24] + F[:, :, None] * [9, 37, 69])).resize(S)


def ease(p):
    return 1 - (1 - min(1, max(0, p))) ** 3


red = "#ff656c"


def text(im, x, y, t, s, c=W, k=0, w=1650):
    label(im, x, y, t, s, c, k, w, "mm")


def line(im, pts, c, w=2):
    ImageDraw.Draw(im).line(
        [(int(x * 2), int(y * 2)) for x, y in pts],
        fill=c,
        width=int(w * 2),
        joint="curve",
    )


def skyline():
    rng = np.random.default_rng(24)
    im = bg.copy()
    for layer in range(3):
        x = -20
        while x < 2010:
            w = int(rng.integers(45, 134))
            y = int(rng.integers(475, 795)) + layer * 108
            if layer == 0 and 1240 < x < 1450:
                y = 340
            for n in range(3):
                rect(
                    im,
                    x + w * n * 0.12,
                    y - n * 23,
                    w * (1 - 0.24 * n),
                    1120 - y + n * 23,
                    ["#153660", "#0c203d", "#040d20"][layer],
                )
            line(im, [(x, y), (x, 1080)], "#315382", 2)
            if y < 490:
                line(im, [(x + w / 2, y - 45), (x + w / 2, y - 148)], B, 2)
            for a in range(x + 7, x + w - 6, 12):
                for b in range(y + 9, 1080, 18):
                    if rng.random() < 0.48:
                        rect(
                            im,
                            a,
                            b,
                            5,
                            8,
                            rng.choice(["#446798", "#244773", "#5984ad", "#efb965"]),
                        )
            x += w + 3
    return im


city = skyline()


def chart(im, x, y, w, h, p, seed=1, c=red):
    r = np.random.default_rng(seed)
    vals = np.cumsum(r.normal(0.78, 2, 81))
    vals = (vals - vals.min()) / (vals.max() - vals.min())
    for j in range(5):
        line(im, [(x, y + h * j / 4), (x + w, y + h * j / 4)], "#19385b", 1)
    a = 80 * min(1, p)
    pts = [(x + w * i / 80, y + h * v) for i, v in enumerate(vals[: int(a) + 1])]
    pts.append((x + w * a / 80, y + h * np.interp(a, np.arange(81), vals)))
    line(im, pts, c, 6)
    u, v = pts[-1]
    rect(im, u - 10, v - 10, 20, 20, W, 10)


def facade(im, x, y, s):
    def box(a, b, w, h, c):
        rect(im, x + a * s, y + b * s, w * s, h * s, c)

    def poly(points, c):
        ImageDraw.Draw(im).polygon(
            [(int(2 * (x + s * a)), int(2 * (y + s * b))) for a, b in points], c
        )

    for j in range(3):
        box(
            40 - j * 20,
            466 + 18 * j,
            620 + j * 40,
            17,
            ["#7492b1", "#526d91", "#243f61"][j],
        )
    box(65, 170, 570, 295, "#08162b")
    for j in range(6):
        a = 76 + 100 * j
        for k in range(12):
            box(
                a + 4 * k,
                211,
                4.3,
                234,
                [
                    "#6686a7",
                    "#c0d4de",
                    "#fff9ed",
                    "#cddce3",
                    "#9db2cc",
                    "#7892ad",
                    "#546f94",
                    "#40597d",
                    "#34486a",
                    "#223555",
                    "#122849",
                    "#0c203e",
                ][k],
            )
        box(a - 7, 442, 62, 20, "#98b4cb")
        box(a - 8, 195, 64, 20, "#aac0d7")
    box(42, 134, 616, 61, "#476387")
    box(42, 133, 616, 5, G)
    text(im, x + 350 * s, y + 165 * s, "S T O C K   E X C H A N G E", 25 * s)
    poly([(20, 130), (350, 0), (680, 130)], "#ccdae6")
    poly([(60, 122), (350, 13), (640, 122)], "#234569")
    for j, h in enumerate([21, 39, 60, 44, 29]):
        box(289 + 26 * j, 100 - h, 15, h, G)


STYLES = (
    "skyline",
    "market",
    "phone",
    "exchange",
    "orders",
    "volume",
    "counter",
    "title",
)


def choose(t):
    t = t.lower()
    for style, words in [
        ("counter", r"[$£₹€]\s*\d|\d[\d.,]*%"),
        ("phone", r"phone|app\b|portfolio|savings"),
        ("orders", r"buyers|sellers|buy and sell"),
        ("volume", r"trading activity|volume"),
        ("market", r"crash|collapse|falling|decline"),
        ("exchange", r"bank|exchange|wall street"),
        ("skyline", r"city|new york|london"),
    ]:
        if re.search(words, t):
            return style
    return "title"


def draw(row, f, photo=None):
    p = f / row["frames"]
    j = row["style"]
    t = row.get("headline", row["text"])
    sub = row.get("subtitle", "")
    x = 118 + 76 * (1 - ease(3 * p))
    d = 24 * (1 - p)
    if j == "wall":
        return wall_frame(row["panel"], p)
    im = bg.copy()

    def words(cx, cy, width, chars):
        lines = textwrap.wrap(t, chars)
        h = min(110, 570 / (len(lines) + 1))
        for i, l in enumerate(lines):
            text(
                im,
                cx,
                cy + (i - (len(lines) - 1) / 2) * h,
                l,
                h * 0.85,
                G if i == 0 else W,
                0,
                width,
            )
        if sub:
            text(im, cx, cy + (len(lines) + 1) * h / 2, sub, 40, B, 3, width)

    if photo is not None:
        im = photo.copy()
    elif j == "exchange":
        facade(im, 1005 + d, 271 - d, 0.98 + 0.06 * p)
        words(x + 400, 510, 810, 21)
    elif j == "phone":
        words(x + 400, 510, 810, 21)
        a = 1120 + d
        rect(im, a, 123, 484, 845, "#7990ac", 69)
        rect(im, a + 8, 131, 468, 829, D, 63)
        rect(im, a + 175, 151, 134, 26, "#233954", 13)
        text(im, a + 242, 301, row.get("screen", "Account"), 49, W, 0, 400)
        for i in range(4):
            rect(im, a + 42, 410 + 106 * i, 401, 73, "#102544", 16)
            rect(
                im,
                a + 63,
                439 + 106 * i,
                310 * ease(3 * p - i * 0.48),
                12,
                [A, B, G, M][i],
                4,
            )
    elif j in ("skyline", "market", "orders", "volume"):
        if j == "skyline":
            im.paste(city, (round(-35 * p), round(34 * (1 - p))))
        text(im, 960, 256 + d, t, 92, G)
        if sub:
            text(im, 960, 370, sub, 40, B, 3)
        if j == "market":
            chart(im, 106, 455, 1690, 415, p)
        if j == "orders":
            for i, name in enumerate(["BUY", "SELL"]):
                col = [M, red][i]
                a = [320, 1600][i]
                rect(im, a - 173, 548, 346, 164, col, 29)
                text(im, a, 630, name, 65, D)
                line(im, [(a + (1 - 2 * i) * 175, 630), (960, 630)], "#416289", 4)
                for k in range(3):
                    u = (p * 2 + k / 3) % 1
                    rect(im, a + (1 - 2 * i) * (172 + 274 * u), 622, 29, 16, col, 7)
            rect(im, 760, 521, 400, 218, A, 30)
            text(im, 960, 630, "Exchange", 58)
        if j == "volume":
            for i in range(55):
                h = (
                    (45 + 358 * (i / 54) ** 3)
                    * (0.56 + 0.5 * math.sin(i * 8) ** 2)
                    * ease(p * 2 - i / 55)
                )
                rect(im, 120 + i * 31, 904 - h, 19, h, red if i > 36 else A, 4)
        if j in ("market", "volume"):
            text(im, 960, 973, "Illustrative scenario", 31, B, 3)
    elif j == "counter":
        match = re.search(
            r"[$£₹€]\s*[\d,]+(?:\.\d+)?(?: (?:billion|million|trillion|crore))?|\d[\d.,]*%",
            t,
        )
        if not match:
            raise ValueError("Counter needs a literal currency or percentage")
        text(im, 960, 470, match.group(), 178 + d, G)
        text(im, 960, 689, sub or t, 58)
    else:
        words(960, 518 + d, 1610, 35)
    rect(im, 66, 65, 8, 37, G)
    label(im, 94, 84, "HOW IT WORKS", 28)
    return im


def wall_frame(j, p):
    im = bg.copy()
    q = ease(3 * p)
    x = 118 + 76 * (1 - q)
    d = 24 * (1 - p)
    if j in [0, 3, 13]:
        im.paste(city, (round(-35 * p), round(34 * (1 - p))))
        if j == 0:
            text(im, 960, 177, "NEW YORK    /    WHAT IF?", 33, B, 1)
            text(
                im,
                960,
                316,
                "Tomorrow morning" if p < 0.48 else "Market crash",
                115 + d,
                W if p < 0.48 else red,
            )
            if p > 0.44:
                chart(im, 106, 444, 1690, 470, (p - 0.44) / 0.56)
        elif j == 3:
            rect(im, 315, 210 + d, 1290, 262, "#113943", 21)
            rect(im, 328, 223 + d, 1264, 236, "#f1e9cf", 14)
            rect(im, 335, 230 + d, 1250, 222, "#114644", 10)
            text(im, 960, 341 + d, "WALL STREET", 145)
            text(im, 960, 890, "Who earns when markets fall?", 64, G)
        else:
            text(im, 960, 165, "S T O C K   E X C H A N G E S", 34, B, 1)
            text(im, 960, 312, "THE WALL STREET EMPIRE", 111 + 5 * p, W)
            rect(im, 960 - 410 * q, 419, 820 * q, 6, G)
    elif j == 1:
        for i, (name, sym) in enumerate([("Apple", "AAPL"), ("Nvidia", "NVDA")]):
            a = 104 + i * 893
            rect(im, a, 245, 817, 575, "#102544", 33)
            label(im, a + 56, 340, name, 74)
            label(im, a + 585, 340, sym, 41, B, 1)
            chart(
                im,
                a + 63,
                465,
                675,
                265,
                min(1, p * 1.63) if not i else max(0, (p - 0.56) / 0.44),
                4 + i,
            )
        text(im, 960, 912, "Illustrative market scenario", 37, B, 3)
    elif j == 2:
        label(im, x, 401, "RETIREMENT ACCOUNT", 34, B, 1)
        label(im, x, 530, "Savings fall", 104, G)
        label(im, x, 651, "as shares lose value", 46)
        a = 1120 + d
        rect(im, a, 123, 484, 845, "#7990ac", 69)
        rect(im, a + 8, 131, 468, 829, D, 63)
        rect(im, a + 175, 151, 134, 26, "#233954", 13)
        label(im, a + 48, 277, "Portfolio", 51)
        label(im, a + 48, 359, "Market value", 32, B, 3)
        chart(im, a + 51, 455, 381, 300, p, 7)
    elif j in (4, 5, 6):
        if j == 4:
            text(im, 960, 222, "Two sides of a trade", 83)
            for i, t in enumerate(["BUY", "SELL"]):
                col = [M, red][i]
                a = [320, 1600][i]
                rect(im, a - 173, 448, 346, 164, col, 29)
                text(im, a, 530, t, 65, D)
                line(im, [(a + (1 - 2 * i) * 175, 530), (960, 530)], "#416289", 4)
                for k in range(3):
                    u = (p * 2 + k / 3) % 1
                    rect(im, a + (1 - 2 * i) * (172 + 274 * u), 522, 29, 16, col, 7)
            rect(im, 760, 421, 400, 218, A, 30)
            text(im, 960, 530, "Exchange", 58)
            text(im, 960, 816, "Trading fees", 63, G)
        elif j == 5:
            label(im, x, 265, "Trading activity", 89)
            label(im, x, 381, "Panic selling", 46, red)
            for i in range(55):
                h = (
                    (45 + 358 * (i / 54) ** 3)
                    * (0.56 + 0.5 * math.sin(i * 8) ** 2)
                    * ease(p * 2 - i / 55)
                )
                rect(im, 120 + i * 31, 904 - h, 19, h, red if i > 36 else A, 4)
        else:
            text(im, 960, 285, "More trades can mean", 70)
            text(im, 960, 523, "More fee revenue", 128 + d, G)
            text(im, 960, 742, "Pricing and rebates affect the total", 46, B, 3)
    elif j in [7, 8]:
        if j == 7:
            text(im, 960, 240, "Does the exchange need to predict…", 64)
            text(
                im,
                960,
                523,
                "The next Amazon?" if p < 0.5 else "The next recession?",
                128,
                G,
            )
            rect(im, 960 - 640 * p, 703, 1280 * p, 5, B)
        else:
            label(im, x, 390, "TOMORROW", 37, B, 1)
            label(im, x, 533, "Up or down?", 100)
            label(im, x, 657, "Trading can continue", 48, G)
            for sign, c in [(1, red), (-1, M)]:
                pts = [
                    (991 + i * 8, 540 + sign * (i * 2.8 + 26 * math.sin(i * 0.27)))
                    for i in range(2 + int(95 * p))
                ]
                line(im, pts, c, 7)
    elif j in (9, 10):
        facade(im, 1005 + d, 271 - d, 0.98 + 0.06 * p)
        label(
            im,
            x,
            347,
            "THE BUSINESS" if j == 9 else "NYSE    /    PARENT COMPANY",
            33,
            B,
            1,
        )
        label(
            im,
            x,
            495,
            "The marketplace" if j == 9 else "ICE",
            107 if j == 9 else 170,
            G,
            0,
            839,
        )
        label(
            im,
            x,
            656,
            "Where buyers meet sellers" if j == 9 else "Intercontinental Exchange",
            48,
            W,
        )
    elif j in (11, 12):
        text(
            im,
            960,
            242,
            ("ICE" if j == 11 else "Nasdaq") + "    /    FY 2025",
            51,
            B,
            1,
        )
        text(
            im, 960, 502, ("$9.93 billion" if j == 11 else "$5.25 billion"), 178 + d, G
        )
        text(im, 960, 707, "Group net revenue", 66)
        text(im, 960, 810, "After transaction-based expenses", 39, B, 3)
    rect(im, 66, 65, 8, 37, G)
    label(im, 94, 84, "HOW IT WORKS", 28)
    return im
