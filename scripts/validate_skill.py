#!/usr/bin/env python3
"""Small, dependency-free quality gate for the Humanizer repository."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON = ROOT / "packages" / "humanizer"
FLAT = ROOT / "packages" / "humanizer-flat"
REQUIRED = [
    ROOT / "README.md",
    ROOT / "manifest.json",
    CANON / "SKILL.md",
    CANON / "references" / "interaction-contract.md",
    CANON / "references" / "quality-rubric.md",
    CANON / "references" / "universal-interaction.md",
    ROOT / "evals" / "cases.md",
    ROOT / "evals" / "codex-global-agents-smoke-2026-12-30.md",
]


def fail(msg: str) -> None:
    print(f"FAIL: {msg}")
    raise SystemExit(1)


def read(path: Path) -> str:
    if not path.is_file():
        fail(f"missing {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        fail("SKILL.md frontmatter is not closed")
    block = text[4:end]
    name = re.search(r"^name:\s*(\S+)\s*$", block, re.M)
    desc = re.search(r"^description:\s*(.+)$", block, re.M)
    if not name or name.group(1) != "humanizer":
        fail("frontmatter name must be humanizer")
    if not desc or len(desc.group(1).strip()) < 80:
        fail("frontmatter description is too short for discovery")
    return block, text[end + 5 :]


def main() -> None:
    for path in REQUIRED:
        read(path)
    canonical = read(CANON / "SKILL.md")
    flat = read(FLAT / "SKILL.md")
    frontmatter(canonical)
    frontmatter(flat)
    if canonical != flat:
        fail("canonical and flat SKILL.md differ")
    for rel in [
        "references/interaction-contract.md",
        "references/memory-backends.md",
        "references/quality-rubric.md",
        "references/style-adaptation.md",
        "references/obsidian-memory.md",
        "references/zh-academic.md",
        "references/en-academic.md",
        "references/universal-interaction.md",
    ]:
        if read(CANON / rel) != read(FLAT / rel):
            fail(f"canonical and flat {rel} differ")
    manifest = json.loads(read(ROOT / "manifest.json"))
    if manifest.get("canonical") != "packages/humanizer/SKILL.md":
        fail("manifest canonical path is wrong")
    if manifest.get("version") != "0.4.1":
        fail("manifest version must be 0.4.1")
    if "live_platform_tests" not in manifest:
        fail("manifest must state live_platform_tests")
    skill = canonical.lower()
    for needle in ["authorization", "evidence levels", "memory", "prompt-injection", "do not fabricate"]:
        if needle not in skill:
            fail(f"SKILL.md missing required policy: {needle}")
    for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", canonical):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        if not (CANON / target).resolve().is_file():
            fail(f"broken relative link in SKILL.md: {target}")
    # Guard against accidentally committing obvious credentials.
    for path in ROOT.rglob("*"):
        if path.is_file() and ".git" not in path.parts and path.suffix not in {".pyc"}:
            text = path.read_text(encoding="utf-8", errors="ignore")
            if re.search(r"(?i)(sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|BEGIN (RSA|OPENSSH) PRIVATE KEY)", text):
                fail(f"possible credential pattern in {path.relative_to(ROOT)}")
    print("PASS: Humanizer static quality gate")


if __name__ == "__main__":
    main()
