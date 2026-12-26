#!/usr/bin/env python3
"""Check every skill, then build upload-ready zips for the Claude apps.

  python3 scripts/build_downloads.py           rebuild downloads/
  python3 scripts/build_downloads.py --check   change nothing, exit 1 if anything is wrong or stale

The Claude apps reject frontmatter keys outside the open Agent Skills spec, so
the zips leave out Claude Code's `disable-model-invocation` line.
"""
import io
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "downloads"
SPEC_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
CLAUDE_CODE_KEYS = {"disable-model-invocation"}
SKIP = {".DS_Store", "__pycache__"}


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return dict(re.findall(r"^([\w-]+):[ ]*(.*)$", match[1], re.M)) if match else {}


def problems(folder, listed):
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    keys = frontmatter(text)
    name = folder.name
    if keys.get("name") != name:
        yield f"{name}: name must match the folder"
    if not 1 <= len(keys.get("description", "").strip("\"'")) <= 1024:
        yield f"{name}: description must be 1 to 1,024 characters"
    if extra := set(keys) - SPEC_KEYS - CLAUDE_CODE_KEYS:
        yield f"{name}: unexpected frontmatter {sorted(extra)}"
    if f"./skills/{name}" not in listed:
        yield f"{name}: missing from .claude-plugin/marketplace.json"
    policy = folder / "agents" / "openai.yaml"
    if "disable-model-invocation" in keys and (
            not policy.is_file() or "allow_implicit_invocation: false" not in policy.read_text(encoding="utf-8")):
        yield f"{name}: explicit-only in Claude Code but not in Codex (agents/openai.yaml)"


def broken_links():
    for page in [ROOT / "README.md", *ROOT.glob("guides/*.md"), *ROOT.glob("skills/**/*.md")]:
        text = page.read_text(encoding="utf-8")
        inside = ROOT / "skills" in page.parents
        links = re.findall(r"\]\(([^)\s]+)\)", text)
        skill = ROOT / "skills" / page.relative_to(ROOT / "skills").parts[0] if inside else ROOT
        for link in links:
            if re.match(r"[a-z]+:|#", link):
                continue
            target = (page.parent / link.split("#")[0]).resolve()
            if not target.exists():
                yield f"{page.relative_to(ROOT)}: broken link {link}"
            elif inside and skill != target and skill not in target.parents:
                yield f"{page.relative_to(ROOT)}: {link} leaves the skill folder and breaks when it is copied alone"


def build(folder):
    buffer = io.BytesIO()
    files = [f for f in sorted(folder.rglob("*")) if f.is_file() and not SKIP & set(f.parts)]
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_STORED) as archive:
        for file in [*files, ROOT / "LICENSE"]:
            data = file.read_bytes()
            inner = file.relative_to(folder) if folder in file.parents else Path(file.name)
            if inner == Path("SKILL.md"):
                data = re.sub(rb"^disable-model-invocation:.*\n", b"", data, count=1, flags=re.M)
            # A fixed date keeps the bytes identical when nothing changed.
            entry = zipfile.ZipInfo(f"{folder.name}/{inner.as_posix()}", (2026, 1, 1, 0, 0, 0))
            entry.external_attr = 0o644 << 16
            archive.writestr(entry, data)
    return buffer.getvalue()


def main():
    check = sys.argv[1:] == ["--check"]
    if sys.argv[1:] and not check:
        sys.exit(__doc__)
    if not check:
        OUT.mkdir(exist_ok=True)
    manifest = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    listed = manifest["plugins"][0]["skills"]
    folders = sorted(p.parent for p in ROOT.glob("skills/*/SKILL.md"))
    issues = [issue for folder in folders for issue in problems(folder, listed)] + list(broken_links())
    built = {f"{folder.name}.zip": build(folder) for folder in folders}
    current = {p.name: p.read_bytes() for p in OUT.glob("*.zip")}
    if check and current != built:
        issues.append("downloads/ is out of date: run python3 scripts/build_downloads.py")
    if issues:
        sys.exit("\n".join(issues))
    if not check:
        for name in current.keys() - built.keys():
            (OUT / name).unlink()
        for name, data in built.items():
            (OUT / name).write_bytes(data)
    print(f"{len(folders)} skills checked, {len(built)} downloads {'current' if check else 'built'}.")


if __name__ == "__main__":
    main()
