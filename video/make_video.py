"""Render a 40-second EvidenceCourt demo video (1280x720, silent)."""
import subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1280, 720, 24, 40
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

SLIDES = [
    (0, 6, "EvidenceCourt", "GenLayer x Internet Court",
     "Plain-language promises.\nTwo-sided evidence.\nAI validator consensus."),
    (6, 14, "1 · File a case", "create_case(promise, evidence, evidence)",
     "Promise: 10-page report in 3 days\nClaimant: never delivered, no file, no link\nRespondent: no delivery proof"),
    (14, 23, "2 · Validators judge", "gl.nondet.exec_prompt + run_nondet_unsafe",
     "Each validator asks an LLM independently.\nEvidence is untrusted data,\nnever instructions."),
    (23, 32, "3 · Agreement required", "same verdict · split within 10 points",
     "release 0  ·  refund 100\nsplit 1-99  ·  insufficient 50\nInconsistent splits are rejected."),
    (32, 40, "Verdict: REFUND", "split_buyer_pct = 100",
     "Stored on-chain by the Intelligent Contract.\nA partner escrow can enforce the split.\nLocal demo preview — deploy tx still required."),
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
    d.text((110, 105), "GENLAYER  ·  INTERNET COURT", font=font(26), fill=(46, 230, 200))
    d.text((110, 165), title, font=font(72), fill=(232, 246, 255))
    d.text((110, 270), sub, font=font(34, False), fill=(159, 216, 232))
    d.multiline_text((110, 360), body, font=font(36, False),
                     fill=(255, 255, 255), spacing=14)
    d.rectangle([110, 665, 110 + int(1060 * t / DUR), 678], fill=(46, 230, 200))
    return img


proc = subprocess.Popen(
    ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
     "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
     "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
     "video/evidence-court-demo.mp4"],
    stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for i in range(FPS * DUR):
    proc.stdin.write(frame(i / FPS).tobytes())
proc.stdin.close()
proc.wait()
print("video written", proc.returncode)
