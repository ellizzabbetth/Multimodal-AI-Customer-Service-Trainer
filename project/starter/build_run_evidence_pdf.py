"""Build RUN_EVIDENCE.pdf from RUN_EVIDENCE.md and the images in evidence/.

Run from the repo root:
    uv run --with reportlab --with pillow python build_run_evidence_pdf.py
"""
import re
from pathlib import Path

from PIL import Image as PILImage
from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Image, PageBreak, Paragraph, Preformatted,
                                SimpleDocTemplate, Spacer)

ROOT = Path(__file__).parent
SRC, OUT = ROOT / "RUN_EVIDENCE.md", ROOT / "RUN_EVIDENCE.pdf"
PAGE = landscape(letter)
W, H = PAGE
MARGIN = 0.5 * inch
USABLE_W = W - 2 * MARGIN
MAX_IMG_H = H - 3.0 * inch

# Monospace font with box-drawing glyphs; fall back to ASCII borders if missing.
MONO, HAS_BOX = "Courier", False
for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
          "/usr/share/fonts/dejavu/DejaVuSansMono.ttf",
          "/usr/share/fonts/TTF/DejaVuSansMono.ttf",
          "C:/Windows/Fonts/consola.ttf"):
    if Path(p).exists():
        pdfmetrics.registerFont(TTFont("Mono", p))
        MONO, HAS_BOX = "Mono", True
        break

ASCII = {c: "+" for c in "┏┓┗┛┌┐└┘┡┩├┤┳┻┬┴┼╇╈╃╄╅╆╀╁╂"}
ASCII.update({"━": "-", "─": "-", "═": "=", "┃": "|", "│": "|", "✔": "v", "✗": "x", "■": "#"})


def mono_safe(line: str) -> str:
    line = line.replace("\t", "    ")
    return line if HAS_BOX else "".join(ASCII.get(c, c) for c in line)


def inline(t: str) -> str:
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    return re.sub(r"`([^`]+)`", rf'<font face="{MONO}">\1</font>', t)


ss = getSampleStyleSheet()
body = ss["BodyText"]


def code_block(lines):
    lines = [mono_safe(l) for l in lines]
    longest = max((len(l) for l in lines), default=1)
    size = max(4.0, min(8.5, USABLE_W / (longest * 0.602)))
    style = ParagraphStyle("code", fontName=MONO, fontSize=size, leading=size * 1.2)
    return Preformatted("\n".join(lines), style)


story, seen_h2, in_code, buf = [], False, False, []
for raw in SRC.read_text(encoding="utf-8").splitlines():
    line = raw.rstrip()
    if line.lstrip().startswith("```"):
        if in_code:
            story.append(code_block(buf)); buf = []
        in_code = not in_code
        continue
    if in_code:
        buf.append(line); continue
    if line.lstrip().startswith("<!--"):
        continue
    if line.startswith("# "):
        story.append(Paragraph(inline(line[2:]), ss["Title"]))
    elif line.startswith("## "):
        if seen_h2:
            story.append(PageBreak())
        seen_h2 = True
        story.append(Paragraph(inline(line[3:]), ss["Heading1"]))
    elif (m := re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line)):
        p = ROOT / m.group(2)
        if p.exists():
            w, h = PILImage.open(p).size
            s = min(USABLE_W / w, MAX_IMG_H / h)
            story.append(Spacer(1, 6))
            story.append(Image(str(p), width=w * s, height=h * s))
        else:
            story.append(Paragraph(f"<i>Missing image: {m.group(2)}</i>", body))
    elif line.strip():
        story.append(Paragraph(inline(line), body))
        story.append(Spacer(1, 4))

SimpleDocTemplate(str(OUT), pagesize=PAGE, leftMargin=MARGIN, rightMargin=MARGIN,
                  topMargin=MARGIN, bottomMargin=MARGIN,
                  title="OmniTrainer Run Evidence").build(story)
print("Wrote", OUT, "| box-drawing font:", HAS_BOX)
