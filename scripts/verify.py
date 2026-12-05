#!/usr/bin/env python3
"""Deterministic verification gates for agent-operating-playbook.

Uses Python 3 standard library only.
Gates:
  1. Required blueprint files exist and are non-empty.
  2. templates/AGENTS.md budget gate (lines, core section lines, bytes, estimated tokens).
  3. Tool-neutrality gate on core templates, principles, and skills markdown.
  4. Markdown relative link integrity across the repository.
  5. Public-repo safety scan (local user paths, API keys/tokens/private keys, personal emails).
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "README.md",
    "CHANGELOG.md",
    "LICENSE",
    "templates/AGENTS.md",
    "templates/task-contract.md",
    "docs/principles.md",
    "docs/placement-model.md",
    "docs/evolution-loop.md",
    "docs/decisions/README.md",
    "docs/decisions/0001-keep-agents-md-minimal.md",
    "docs/decisions/0002-tool-neutrality-and-adapters.md",
    "docs/decisions/0003-validated-scaling-and-frontier-calibration.md",
    "docs/decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md",
    "docs/sources/2026-12-howborisusesclaudecode.md",
    "docs/sources/2026-12-addyosmani-ambition-bottleneck.md",
    "docs/sources/2026-12-karpathy-autoresearch.md",
    "skills/README.md",
    "skills/validated-scaling-audit/SKILL.md",
    "skills/autonomous-experiment-loop/SKILL.md",
    "scripts/verify.py",
    ".github/workflows/verify.yml",
]

# Gate 2: templates/AGENTS.md budget caps
MAX_TOTAL_LINES = 120
MAX_CORE_LINES = 80
MAX_UTF8_BYTES = 24_576
MAX_EST_TOKENS = 2_000

# Gate 3: Tool-neutrality allowlist (checks core templates, principles, and all markdown files under skills/;
# docs/sources/ and docs/decisions/ are explicitly excluded for factual provenance).
NEUTRALITY_TARGET_FILES = [
    "templates/AGENTS.md",
    "templates/task-contract.md",
    "docs/principles.md",
]

NEUTRALITY_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "vendor/model/person/source term",
        re.compile(
            r"\b(?:claude|codex|opus|fable|sonnet|gemini|anthropic|boris|cherny|addy|osmani|addyosmani|karpathy|autoresearch|nanochat)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "vendor-specific filename",
        re.compile(r"claude\.md", re.IGNORECASE),
    ),
    (
        "vendor CLI slash command",
        re.compile(
            r"(?<![A-Za-z0-9_.-])/(?:rewind|compact|goal|loop|schedule|checkup|doctor)(?![A-Za-z0-9_-])",
            re.IGNORECASE,
        ),
    ),
    (
        "vendor CLI keybinding",
        re.compile(r"shift\s*\+\s*tab", re.IGNORECASE),
    ),
]

# Gate 5: Sensitive info & local path patterns.
# Constructed via string concatenation to avoid self-false-positives while still scanning this file.
SENSITIVE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("local macOS path", re.compile(r"/" + "Users/")),
    ("local Linux home path", re.compile(r"/" + "home/")),
    ("local Windows user path", re.compile(r"[A-Za-z]:\\" + "Users" + r"\\")),
    (
        "GitHub token",
        re.compile(r"(?<![A-Za-z0-9_])(?:" + "gh" + r"[pousr]_|" + "github_" + r"pat_)[A-Za-z0-9_]*"),
    ),
    (
        "secret API key (sk-*)",
        re.compile(r"(?<![A-Za-z0-9])" + "sk" + r"-(?:proj-|ant-|live-|test-)?[A-Za-z0-9_-]{8,}"),
    ),
    (
        "AWS access key ID",
        re.compile(r"(?<![A-Za-z0-9])" + "AK" + r"IA[0-9A-Z]{8,}"),
    ),
    (
        "Google API key",
        re.compile(r"(?<![A-Za-z0-9])" + "AI" + r"za[0-9A-Za-z_-]{20,}"),
    ),
    (
        "Slack token",
        re.compile(r"(?<![A-Za-z0-9])" + "xox" + r"[baprs]-[A-Za-z0-9-]+"),
    ),
    (
        "private key header",
        re.compile("BEGIN " + r"(?:[A-Z0-9 ]+ )?" + "PRIVATE KEY"),
    ),
    (
        "email address",
        re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    ),
]

SKIP_DIRS = {".git", "__pycache__", ".venv", "node_modules"}
EXTERNAL_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:", "javascript:")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def is_hangul(ch: str) -> bool:
    code = ord(ch)
    return (
        0xAC00 <= code <= 0xD7A3
        or 0x1100 <= code <= 0x11FF
        or 0x3130 <= code <= 0x318F
        or 0xA960 <= code <= 0xA97F
        or 0xD7B0 <= code <= 0xD7FF
    )


def iter_repo_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for filename in sorted(filenames):
            files.append(Path(dirpath) / filename)
    return files


def check_required_files(root: Path) -> tuple[bool, str, list[str]]:
    errors: list[str] = []
    for rel in REQUIRED_FILES:
        path = root / rel
        if not path.is_file():
            errors.append(f"missing required file: {rel}")
        elif path.stat().st_size == 0:
            errors.append(f"required file is empty: {rel}")
    detail = f"{len(REQUIRED_FILES) - len(errors)}/{len(REQUIRED_FILES)} files present"
    return (len(errors) == 0, detail, errors)


def check_agents_budget(root: Path) -> tuple[bool, str, list[str]]:
    rel = "templates/AGENTS.md"
    path = root / rel
    if not path.is_file():
        return (False, "missing templates/AGENTS.md", [f"missing {rel}"])

    raw_bytes = path.read_bytes()
    text = raw_bytes.decode("utf-8")
    lines = text.splitlines()
    total_lines = len(lines)
    utf8_bytes = len(raw_bytes)

    core_idx = next((i for i, line in enumerate(lines) if line.startswith("## 1.")), None)
    core_lines = len(lines[core_idx:]) if core_idx is not None else -1

    hangul_count = sum(1 for ch in text if is_hangul(ch))
    other_count = len(text) - hangul_count
    est_tokens = hangul_count * 0.75 + other_count * 0.3

    errors: list[str] = []
    if total_lines > MAX_TOTAL_LINES:
        errors.append(f"{rel}: total lines {total_lines} exceeds limit {MAX_TOTAL_LINES}")
    if core_idx is None:
        errors.append(f"{rel}: missing core section heading starting with '## 1.'")
    elif core_lines > MAX_CORE_LINES:
        errors.append(f"{rel}: core section lines {core_lines} exceeds limit {MAX_CORE_LINES}")
    if utf8_bytes >= MAX_UTF8_BYTES:
        errors.append(f"{rel}: UTF-8 size {utf8_bytes} bytes must be < {MAX_UTF8_BYTES}")
    if est_tokens >= MAX_EST_TOKENS:
        errors.append(f"{rel}: estimated tokens {est_tokens:.1f} must be < {MAX_EST_TOKENS}")

    detail = (
        f"lines={total_lines}/{MAX_TOTAL_LINES}, "
        f"core_lines={core_lines}/{MAX_CORE_LINES}, "
        f"bytes={utf8_bytes}/{MAX_UTF8_BYTES}, "
        f"est_tokens={est_tokens:.1f}/{MAX_EST_TOKENS}"
    )
    return (len(errors) == 0, detail, errors)


def check_tool_neutrality(root: Path) -> tuple[bool, str, list[str]]:
    errors: list[str] = []
    skill_md_files = sorted(
        p.relative_to(root).as_posix()
        for p in iter_repo_files(root)
        if p.suffix.lower() == ".md" and p.relative_to(root).parts[:1] == ("skills",)
    )
    targets = list(NEUTRALITY_TARGET_FILES) + [
        rel for rel in skill_md_files if rel not in NEUTRALITY_TARGET_FILES
    ]
    for rel in targets:
        path = root / rel
        if not path.is_file():
            errors.append(f"missing neutrality target: {rel}")
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        for lineno, line in enumerate(lines, start=1):
            for label, pattern in NEUTRALITY_PATTERNS:
                for match in pattern.finditer(line):
                    errors.append(f"{rel}:{lineno}: disallowed {label} '{match.group(0)}'")
    detail = f"checked {len(targets)} core/skill files, {len(errors)} violation(s)"
    return (len(errors) == 0, detail, errors)


def strip_fenced_code_blocks(lines: list[str]) -> list[str]:
    cleaned: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in lines:
        match = FENCE_RE.match(line)
        if not in_fence:
            if match:
                marker = match.group(1)
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                cleaned.append("")
            else:
                cleaned.append(line)
        else:
            stripped = line.lstrip()
            if (
                stripped.startswith(fence_char * fence_len)
                and stripped.strip(fence_char).strip() == ""
            ):
                in_fence = False
                fence_char = ""
                fence_len = 0
            cleaned.append("")
    return cleaned


def normalize_link_target(raw_target: str) -> str:
    target = raw_target.strip()
    if target.startswith("<") and ">" in target:
        target = target[1 : target.index(">")].strip()
    else:
        # Remove optional markdown link title (e.g. path/to/file.md "title")
        parts = target.split()
        target = parts[0] if parts else ""
    return target


def check_markdown_links(root: Path) -> tuple[bool, str, list[str]]:
    errors: list[str] = []
    md_files = [p for p in iter_repo_files(root) if p.suffix.lower() == ".md"]
    checked_links = 0
    resolved_root = root.resolve()

    for md_path in md_files:
        rel_md = md_path.relative_to(root).as_posix()
        raw_lines = md_path.read_text(encoding="utf-8").splitlines()
        lines = strip_fenced_code_blocks(raw_lines)

        for lineno, line in enumerate(lines, start=1):
            if not line:
                continue
            unmasked = INLINE_CODE_RE.sub("", line)
            for match in MD_LINK_RE.finditer(unmasked):
                target = normalize_link_target(match.group(1))
                if not target or target.startswith("#"):
                    continue
                if target.lower().startswith(EXTERNAL_SCHEMES):
                    continue

                path_part = target.split("#", 1)[0].split("?", 1)[0]
                if not path_part:
                    continue
                path_part = unquote(path_part)
                checked_links += 1

                if path_part.startswith("/"):
                    errors.append(
                        f"{rel_md}:{lineno}: absolute markdown link disallowed '{target}'"
                    )
                    continue

                resolved_target = (md_path.parent / path_part).resolve()
                try:
                    resolved_target.relative_to(resolved_root)
                except ValueError:
                    errors.append(
                        f"{rel_md}:{lineno}: relative link escapes repository '{target}'"
                    )
                    continue

                if not resolved_target.exists():
                    errors.append(f"{rel_md}:{lineno}: broken relative link '{target}'")

    detail = f"scanned {len(md_files)} markdown files, {checked_links} relative link(s), {len(errors)} broken"
    return (len(errors) == 0, detail, errors)


def check_sensitive_and_local_paths(root: Path) -> tuple[bool, str, list[str]]:
    errors: list[str] = []
    files = iter_repo_files(root)
    scanned = 0

    for path in files:
        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        scanned += 1
        for lineno, line in enumerate(text.splitlines(), start=1):
            for label, pattern in SENSITIVE_PATTERNS:
                for match in pattern.finditer(line):
                    snippet = match.group(0)
                    redacted = snippet[:6] + "..." if len(snippet) > 10 else snippet
                    errors.append(f"{rel}:{lineno}: detected {label} ('{redacted}')")

    detail = f"scanned {scanned} text files, {len(errors)} finding(s)"
    return (len(errors) == 0, detail, errors)


def main() -> int:
    gates = [
        ("1. Required Files", check_required_files),
        ("2. AGENTS.md Budget", check_agents_budget),
        ("3. Tool Neutrality", check_tool_neutrality),
        ("4. Markdown Relative Links", check_markdown_links),
        ("5. Sensitive & Local Path Scan", check_sensitive_and_local_paths),
    ]

    all_passed = True
    print(f"Running verification gates in: {REPO_ROOT.name}")
    print("-" * 64)
    for name, fn in gates:
        ok, detail, errors = fn(REPO_ROOT)
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name}: {detail}")
        if not ok:
            all_passed = False
            for err in errors:
                print(f"       - {err}")
    print("-" * 64)

    if all_passed:
        print("ALL GATES PASSED (5/5)")
        return 0

    print("VERIFICATION FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
