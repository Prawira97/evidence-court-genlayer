"""Render the 42-second partner demo video (1280x720, silent).

First frame already states the whole pitch: EvidenceCourt x Taskmarket,
GenLayer Internet Court Partner Demo, verdict in -> settlement out.
Text wordmarks only; no third-party logos are reproduced.
Run from partner-demo/: python3 video/make_video.py
Requires Pillow + ffmpeg.
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1280, 720, 24, 42
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
OUT = Path(__file__).resolve().parent / "partner-demo.mp4"

# (start, end, title, subtitle, body)
SLIDES = [
    (0, 6, "EvidenceCourt x Taskmarket",
     "GenLayer Internet Court Partner Demo",
     "AI jury verdict in.\nEscrow settlement instruction out.\nBy Prawira97"),
    (6, 14, "1 - Real partner task",
     "Taskmarket escrow, Internet Court evaluator",
     "TSK-6NW7KHXT - 1 OUSD on Tempo\nEvaluator 0x9675...9246\n79 submissions, awaiting settlement\n(snapshot 7 Dec 2026 21:54 WITA)"),
    (14, 22, "2 - GenLayer verdict",
     "EvidenceCourt on Studio Next (61997)",
     "Contract 0xA36E...0A75\nCase 1 adjudicated on-chain:\nverdict release, split_buyer_pct 0\nValidators must agree before storage"),
    (22, 30, "3 - Adapter settles the format",
     "settlement_instruction(task, verdict)",
     "worker_units = 1,000,000 (1 OUSD)\nrequester_refund_units = 0\nIdempotent key, wrong-evaluator guard\nNo funds move in this demo"),
    (30, 37, "Reproduce it",
     "python3 demo.py - python3 tests/test_adapter.py",
     "Recorded evidence in data/\nDry-run genlayer-taskmarket/v1 payload\nALL ADAPTER TESTS PASSED"),
    (37, 42, "Evidence in README",
     "GenLayer - Taskmarket - EvidenceCourt",
     "Contract explorer, tx hashes,\nTaskmarket evaluator page linked.\nPayout pending - not claimed."),
]


def font(size, bold=True):
    return ImageFont.truetype(FONT if bold else FONT_R, size)


def frame(t):
    img = Image.new("RGB", (W, H), (6, 18, 31))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 64):
        d.line([(x, 0), (x - 300, H)], fill=(10, 42, 63), width=2)
    slide = [s for s in SLIDES if s[0] <= t < s[1]][0]
    _, _, title, sub, body = slide
    d.rounded_rectangle([70, 60, 1210, 640], 28, outline=(23, 80, 107), width=3)
    d.text((110, 100), "GENLAYER  -  TASKMARKET  -  EVIDENCECOURT",
           font=font(26), fill=(46, 230, 200))
    size = 54 if len(title) > 24 else 72
    d.text((110, 160), title, font=font(size), fill=(232, 246, 255))
    d.text((110, 262), sub, font=font(34, False), fill=(159, 216, 232))
    d.multiline_text((110, 352), body, font=font(36, False),
                     fill=(255, 255, 255), spacing=14)
    d.rectangle([110, 665, 110 + int(1060 * t / DUR), 678],
                fill=(46, 230, 200))
    return img


def main():
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
         str(OUT)],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL)
    for i in range(FPS * DUR):
        proc.stdin.write(frame(i / FPS).tobytes())
    proc.stdin.close()
    proc.wait()
    print("video written", OUT, proc.returncode)


if __name__ == "__main__":
    main()
