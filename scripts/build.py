"""Rebuild everything generated from skills/. Run after editing a skill:

    python scripts/build.py          write the files
    python scripts/build.py --check  fail if any are out of date
"""
import io
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ["hook", "phraze", "roast"]
STYLES_LINK = "Read [styles.md](styles.md) first.\n\n"

PROMPT_INTRO = """\
# Copy-paste version

No install needed. Copy the block below into a new chat with any AI assistant, then type a command:

- `hook: why most people quit the gym`
- `phraze: rain poetic`
- `roast: Hey guys, welcome back to my channel`

Results depend on the AI you use. This was written for and tested with Claude.

"""

PROMPT_HEAD = """\
You have three commands. Follow the matching section below exactly.

- "hook: <topic or script> [short|long] [style]"
- "phraze: <word> [style]"
- "roast: <a hook, title, or tagline>"

Reply to this message with only: "Ready. Try hook:, phraze:, or roast:"

"""


def read(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def split(text):
    """Return (frontmatter, body)."""
    _, front, body = text.split("---\n", 2)
    return front, body.lstrip("\n")


def app_skill(name):
    """SKILL.md with only the fields the Claude app documents."""
    front, body = split(read(ROOT / "skills" / name / "SKILL.md"))
    text = re.search(r"^description: >\n((?:  .*\n)+)", front, re.M).group(1)
    description = " ".join(text.split())
    assert len(description) <= 1024 and "<" not in description, name
    return f"---\nname: {name}\ndescription: >\n  {description}\n---\n\n{body}"


def make_zip(files):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as z:
        for path, text in files.items():
            # Fixed date and system, no compression: same input, same bytes on any computer.
            info = zipfile.ZipInfo(path, (2026, 1, 1, 0, 0, 0))
            info.create_system = 0
            z.writestr(info, text.encode())
    return data.getvalue()


def outputs():
    styles = read(ROOT / "skills/phraze/styles.md")
    out = {"skills/hook/styles.md": styles.encode()}
    sections = [styles]
    for name in SKILLS:
        files = {f"{name}/SKILL.md": app_skill(name)}
        body = split(read(ROOT / "skills" / name / "SKILL.md"))[1]
        if STYLES_LINK in body:
            files[f"{name}/styles.md"] = styles
            body = body.replace(STYLES_LINK, "Use the styles listed above.\n\n")
        assert "](" not in body, f"{name}: link would break in the copy-paste version"
        out[f"downloads/{name}.zip"] = make_zip(files)
        sections.append(body)
    prompt = PROMPT_HEAD + "\n".join(sections)
    assert "```" not in prompt
    out["COPY-PASTE.md"] = f"{PROMPT_INTRO}```text\n{prompt}```\n".encode()
    return out


def main():
    if sys.argv[1:] not in ([], ["--check"]):
        sys.exit(__doc__)
    check = sys.argv[1:] == ["--check"]
    stale = []
    for name, data in outputs().items():
        path = ROOT / name
        current = path.read_bytes() if path.exists() else b""
        if not name.endswith(".zip"):
            current = current.replace(b"\r\n", b"\n")
        if current == data:
            continue
        stale.append(name)
        if not check:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)
    print(("Out of date: " if check else "Wrote: ") + (", ".join(stale) or "nothing"))
    sys.exit(bool(check and stale))


if __name__ == "__main__":
    main()
