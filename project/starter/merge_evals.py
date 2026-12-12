import re
from pathlib import Path

START = "<!-- EVAL_OUTPUTS_START -->"
END = "<!-- EVAL_OUTPUTS_END -->"
MEDIA = [
    ("text", "Text"),
    ("image", "Image"),
    ("audio", "Audio"),
    ("video", "Video"),
]
ANSI = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")


def clean(raw: str) -> str:
    """Remove ANSI codes and keep only the final state of \\r progress lines."""
    lines = [ANSI.sub("", ln.split("\r")[-1]).rstrip() for ln in raw.splitlines()]
    return "\n".join(lines).strip()


def merge_eval_outputs(md_path="RUN_EVIDENCE.md", evidence_dir="evidence", start_num=6):
    md_path, evidence_dir = Path(md_path), Path(evidence_dir)
    parts = []
    for i, (media, label) in enumerate(MEDIA, start=start_num):
        f = evidence_dir / f"eval_{media}_output.txt"
        parts.append(f"## {i}. {label} moderation eval output\n")
        parts.append(f"Command: `uv run evals/{media}/test_cases.py`\n")
        if f.exists():
            parts.append("```text\n" + clean(f.read_text(encoding="utf-8", errors="replace")) + "\n```\n")
        else:
            print(f"warning: {f} not found")
            parts.append(f"*Output file `{f.as_posix()}` not found.*\n")
    block = f"{START}\n\n" + "\n".join(parts) + f"\n{END}\n"

    md = md_path.read_text(encoding="utf-8")
    if START in md and END in md:  # re-run: replace the old block
        pre, rest = md.split(START, 1)
        post = rest.split(END, 1)[1]
        md = pre.rstrip() + "\n\n" + block + post.lstrip("\n")
    else:                          # first run: append
        md = md.rstrip() + "\n\n" + block
    md_path.write_text(md, encoding="utf-8")
    print(f"Updated {md_path}")


if __name__ == "__main__":
    merge_eval_outputs()