#!/usr/bin/env python3
"""Deterministic verification gates for agent-operating-playbook (v1.0.0).

Uses Python 3 standard library only.
Gates:
  1. Required blueprint files exist and are non-empty.
  2. templates/AGENTS.md budget & structural heading gate (## 0. through ## 6.).
  3. ASCII-boundary tool/vendor/model/source/protocol neutrality gate on core docs & skills
     (including resolved-path blocking of direct docs/sources/ links).
  4. Markdown relative link & GFM #heading-anchor integrity across the repository.
  5. Public-repo safety scan (local user paths, API keys/tokens/private keys, personal emails).
  6. Skill schema, dual budget, orphan dir, resolved-link index & ADR status sync gate.
"""

from __future__ import annotations

import os
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "README.md",
    "CHANGELOG.md",
    "LICENSE",
    "templates/AGENTS.md",
    "templates/task-contract.md",
    "templates/capability-frontier.md",
    "docs/principles.md",
    "docs/placement-model.md",
    "docs/evolution-loop.md",
    "docs/decisions/README.md",
    "docs/decisions/0001-keep-agents-md-minimal.md",
    "docs/decisions/0002-tool-neutrality-and-adapters.md",
    "docs/decisions/0003-validated-scaling-and-frontier-calibration.md",
    "docs/decisions/0004-bounded-experiment-ratchet-and-immutable-eval.md",
    "docs/decisions/0005-v1-universal-ambition-architecture.md",
    "docs/decisions/0006-empirical-pilot-and-elasticity-governance.md",
    "docs/sources/2026-12-howborisusesclaudecode.md",
    "docs/sources/2026-12-addyosmani-ambition-bottleneck.md",
    "docs/sources/2026-12-karpathy-autoresearch.md",
    "docs/sources/2026-12-rieseberg-be-more-ambitious.md",
    "skills/README.md",
    "skills/validated-scaling-audit/SKILL.md",
    "skills/altitude-access-upgrade/SKILL.md",
    "skills/depth-inquiry-protocol/SKILL.md",
    "skills/range-verb-crew/SKILL.md",
    "skills/bounded-experiment-ratchet/SKILL.md",
    "skills/tailwind-frontier-audit/SKILL.md",
    "scripts/verify.py",
    ".github/workflows/verify.yml",
]

# Gate 2: templates/AGENTS.md budget & structure caps
MAX_TOTAL_LINES = 120
MAX_CORE_LINES = 80
MAX_UTF8_BYTES = 24_576
MAX_EST_TOKENS = 2_000
REQUIRED_AGENTS_HEADINGS = [f"## {i}." for i in range(7)]

# Gate 3: Tool/vendor/model/source/protocol neutrality (static docs + dynamic templates/*.md & skills/**/*.md;
# docs/sources/, docs/decisions/, CHANGELOG.md, README.md are excluded for factual provenance).
NEUTRALITY_STATIC_DOCS = [
    "docs/principles.md",
    "docs/placement-model.md",
    "docs/evolution-loop.md",
]

NEUTRALITY_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "vendor/model/person/source/protocol term",
        re.compile(
            r"(?<![A-Za-z0-9_])(?:"
            r"claude(?!\.md(?![A-Za-z0-9_]))|codex|opus|fable|sonnet|gemini|anthropic|openai|deepmind|"
            r"chatgpt|cursor|copilot|windsurf|devin|aider|llama|deepseek|"
            r"gpt-(?:3(?:\.5)?|4[a-z0-9.-]*|5[a-z0-9.-]*)|"
            r"boris|cherny|addy|osmani|addyosmani|karpathy|autoresearch|nanochat|"
            r"felix|rieseberg|slush|cowork|pavel|rabtsevich|dantzig|levent|alpöge|alpoge|"
            r"jacobian\s+conjecture|gsm8k|swe-bench|mcp|blender|unsplash"
            r")(?![A-Za-z0-9_])",
            re.IGNORECASE,
        ),
    ),
    (
        "vendor-specific filename",
        re.compile(r"(?<![A-Za-z0-9_])claude\.md(?![A-Za-z0-9_])", re.IGNORECASE),
    ),
    (
        "vendor CLI slash command",
        re.compile(
            r"(?:^|(?<=[\s(\[`'\"*]))/(?:rewind|compact|goal|loop|schedule|checkup|doctor)(?![A-Za-z0-9_-])",
            re.IGNORECASE,
        ),
    ),
    (
        "vendor CLI keybinding",
        re.compile(r"shift\s*\+\s*tab", re.IGNORECASE),
    ),
    (
        "direct docs/sources/ reference (route via ADR-NNNN)",
        re.compile(r"docs/sources/", re.IGNORECASE),
    ),
]

# Gate 5: Sensitive info & local path patterns (constructed via concatenation to avoid self-hits).
SENSITIVE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("local macOS path", re.compile(r"/" + "Users/", re.IGNORECASE)),
    ("local Linux home path", re.compile(r"/" + "home/", re.IGNORECASE)),
    ("local Windows user path", re.compile(r"[A-Za-z]:[\\/]" + "Users" + r"[\\/]", re.IGNORECASE)),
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

# Gate 6: Skill schema & dual budget caps
SKILL_MAX_LINES = 120
SKILL_MAX_BYTES = 16_384
SKILL_MAX_EST_TOKENS = 3_200
SKILL_REQUIRED_SECTIONS = [
    "## 1. 트리거 조건",
    "## 2. 최소 입력",
    "## 3. 핵심 단계",
    "## 4. 가드레일",
    "## 5. 종료 조건",
]

SKIP_DIRS = {".git", "__pycache__", ".venv", "node_modules"}
EXTERNAL_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:", "javascript:")
FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})(.*)$")
INLINE_CODE_RE = re.compile(r"(`+)(?!`)(?:(?!(?<!`)\1(?!`)).)*?\1")
MD_LINK_RE = re.compile(r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(([^)]+)\)")
ATX_HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$")
MD_INLINE_LINK_RE = re.compile(r"!?\[((?:[^\[\]]|\[[^\]]*\])*)\]\([^)]*\)")
HTML_TAG_RE = re.compile(r"<[^>]+>")
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
HR_RE = re.compile(r"^\s{0,3}(?:[-*_]\s*){3,}$")
ADR_FILE_RE = re.compile(r"^\d{4}-.*\.md$")
ADR_STATUS_RE = re.compile(r"^\s*-\s*\*\*상태\(Status\)\*\*\s*:\s*(.+?)\s*$")
TABLE_SEP_RE = re.compile(r"^[\s|:-]+$")


def is_hangul(ch: str) -> bool:
    code = ord(ch)
    return (
        0xAC00 <= code <= 0xD7A3
        or 0x1100 <= code <= 0x11FF
        or 0x3130 <= code <= 0x318F
        or 0xA960 <= code <= 0xA97F
        or 0xD7B0 <= code <= 0xD7FF
    )


def estimate_tokens(text: str) -> float:
    hangul_count = sum(1 for ch in text if is_hangul(ch))
    other_count = len(text) - hangul_count
    return hangul_count * 0.75 + other_count * 0.3


def iter_repo_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for filename in sorted(filenames):
            files.append(Path(dirpath) / filename)
    return files


def strip_fenced_code_blocks(lines: list[str]) -> list[str]:
    """Return lines with fenced code block lines replaced by empty strings.

    Honors CommonMark backtick info-string rule: a line starting with backticks whose
    remainder contains a backtick (e.g. ```inline```) is inline code, not a fence opening.
    """
    cleaned: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in lines:
        match = FENCE_RE.match(line)
        if not in_fence:
            if match:
                marker, rest = match.group(1), match.group(2)
                if marker[0] == "`" and "`" in rest:
                    cleaned.append(line)
                else:
                    in_fence = True
                    fence_char = marker[0]
                    fence_len = len(marker)
                    cleaned.append("")
            else:
                cleaned.append(line)
        else:
            stripped = line.lstrip()
            if (
                len(line) - len(stripped) <= 3
                and stripped.startswith(fence_char * fence_len)
                and stripped.strip(fence_char).strip() == ""
            ):
                in_fence = False
                fence_char = ""
                fence_len = 0
            cleaned.append("")
    return cleaned


def split_md_table_row(line: str) -> list[str]:
    """Split a markdown table row into trimmed cells, preserving escaped pipes and inline code."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith(r"\|"):
        s = s[:-1]

    cells: list[str] = []
    buf: list[str] = []
    in_code = False
    code_ticks = 0
    i = 0
    n = len(s)

    while i < n:
        ch = s[i]
        if ch == "\\" and not in_code and i + 1 < n and s[i + 1] == "|":
            buf.append("|")
            i += 2
            continue
        if ch == "`":
            j = i
            while j < n and s[j] == "`":
                j += 1
            run = j - i
            if not in_code:
                in_code = True
                code_ticks = run
            elif run == code_ticks:
                in_code = False
                code_ticks = 0
            buf.append(s[i:j])
            i = j
            continue
        if ch == "|" and not in_code:
            cells.append("".join(buf).strip())
            buf = []
            i += 1
            continue
        buf.append(ch)
        i += 1

    cells.append("".join(buf).strip())
    return cells


def normalize_link_target(raw_target: str) -> str:
    target = raw_target.strip()
    if target.startswith("<") and ">" in target:
        target = target[1 : target.index(">")].strip()
    else:
        parts = target.split()
        target = parts[0] if parts else ""
    return target


def gfm_slug(heading_text: str) -> str:
    """Generate a GitHub-Flavored Markdown heading slug (does not collapse consecutive hyphens)."""
    text = MD_INLINE_LINK_RE.sub(r"\1", heading_text)
    text = re.sub(r"(`+)(?!`)(.+?)(?<!`)\1(?!`)", r"\2", text)
    text = HTML_TAG_RE.sub("", text)
    text = text.replace("**", "").replace("~~", "")
    text = re.sub(r"(?<!\w)(?:__|_)(.+?)(?:__|_)(?!\w)", r"\1", text)
    text = text.strip().lower()

    out: list[str] = []
    for ch in text:
        if ch in (" ", "\t"):
            out.append("-")
        elif ch in ("-", "_"):
            out.append(ch)
        else:
            cat = unicodedata.category(ch)
            if cat and cat[0] in ("L", "M", "N"):
                out.append(ch)
    return "".join(out)


def extract_gfm_anchors(md_path: Path) -> set[str]:
    raw_lines = md_path.read_text(encoding="utf-8").splitlines()
    lines = strip_fenced_code_blocks(raw_lines)
    anchors: set[str] = set()
    counts: dict[str, int] = {}

    for line in lines:
        match = ATX_HEADING_RE.match(line)
        if not match:
            continue
        base = gfm_slug(match.group(2))
        if not base:
            continue
        seen = counts.get(base, 0)
        anchor = base if seen == 0 else f"{base}-{seen}"
        counts[base] = seen + 1
        anchors.add(anchor)
    return anchors


def extract_resolved_md_links(md_path: Path, root: Path) -> list[tuple[int, str, Path]]:
    """Return (lineno, raw_target, resolved_path) for valid relative markdown links in md_path."""
    resolved_root = root.resolve()
    raw_lines = md_path.read_text(encoding="utf-8").splitlines()
    lines = strip_fenced_code_blocks(raw_lines)
    resolved_links: list[tuple[int, str, Path]] = []

    for lineno, line in enumerate(lines, start=1):
        if not line:
            continue
        unmasked = INLINE_CODE_RE.sub("", line)
        for match in MD_LINK_RE.finditer(unmasked):
            target = normalize_link_target(match.group(1))
            if not target or target.startswith("#") or target.lower().startswith(EXTERNAL_SCHEMES):
                continue
            path_part = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not path_part or path_part.startswith("/"):
                continue
            resolved = (md_path.parent / path_part).resolve()
            try:
                resolved.relative_to(resolved_root)
            except ValueError:
                continue
            if resolved.exists():
                resolved_links.append((lineno, target, resolved))
    return resolved_links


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
    clean_lines = strip_fenced_code_blocks(lines)
    total_lines = len(lines)
    utf8_bytes = len(raw_bytes)
    est_tokens = estimate_tokens(text)

    core_idx = next((i for i, line in enumerate(clean_lines) if line.startswith("## 1.")), None)
    core_lines = len(lines[core_idx:]) if core_idx is not None else -1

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

    positions: list[int] = []
    for prefix in REQUIRED_AGENTS_HEADINGS:
        hits = [i for i, line in enumerate(clean_lines) if line.startswith(prefix)]
        if len(hits) == 0:
            errors.append(f"{rel}: missing required section heading '{prefix}'")
        elif len(hits) > 1:
            errors.append(f"{rel}: duplicate section heading '{prefix}' ({len(hits)} occurrences)")
        else:
            positions.append(hits[0])
    if len(positions) == len(REQUIRED_AGENTS_HEADINGS) and positions != sorted(positions):
        errors.append(f"{rel}: required headings ## 0. through ## 6. are out of ascending order")

    detail = (
        f"lines={total_lines}/{MAX_TOTAL_LINES}, "
        f"core_lines={core_lines}/{MAX_CORE_LINES}, "
        f"bytes={utf8_bytes}/{MAX_UTF8_BYTES}, "
        f"est_tokens={est_tokens:.1f}/{MAX_EST_TOKENS}, "
        f"sections={len(positions)}/{len(REQUIRED_AGENTS_HEADINGS)}"
    )
    return (len(errors) == 0, detail, errors)


def check_tool_neutrality(root: Path) -> tuple[bool, str, list[str]]:
    errors: list[str] = []
    all_files = iter_repo_files(root)
    sources_root = (root / "docs" / "sources").resolve()

    template_md_files = sorted(
        p.relative_to(root).as_posix()
        for p in all_files
        if p.suffix.lower() == ".md" and p.relative_to(root).parts[:1] == ("templates",)
    )
    skill_md_files = sorted(
        p.relative_to(root).as_posix()
        for p in all_files
        if p.suffix.lower() == ".md" and p.relative_to(root).parts[:1] == ("skills",)
    )

    targets: list[str] = []
    for rel in template_md_files + NEUTRALITY_STATIC_DOCS + skill_md_files:
        if rel not in targets:
            targets.append(rel)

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

        # Also block resolved relative links targeting docs/sources/ (e.g. ./sources/... from docs/)
        for lineno, raw_target, resolved in extract_resolved_md_links(path, root):
            try:
                resolved.relative_to(sources_root)
            except ValueError:
                continue
            errors.append(
                f"{rel}:{lineno}: disallowed direct link into docs/sources/ '{raw_target}' "
                "(route provenance via ADR-NNNN)"
            )

    detail = f"checked {len(targets)} core/template/skill files, {len(errors)} violation(s)"
    return (len(errors) == 0, detail, errors)


def check_markdown_links(root: Path) -> tuple[bool, str, list[str]]:
    errors: list[str] = []
    md_files = [p for p in iter_repo_files(root) if p.suffix.lower() == ".md"]
    checked_links = 0
    checked_anchors = 0
    resolved_root = root.resolve()
    anchor_cache: dict[Path, set[str]] = {p.resolve(): extract_gfm_anchors(p) for p in md_files}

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
                if not target or target.lower().startswith(EXTERNAL_SCHEMES):
                    continue

                if "#" in target:
                    raw_path, raw_anchor = target.split("#", 1)
                else:
                    raw_path, raw_anchor = target, ""

                path_part = unquote(raw_path.split("?", 1)[0])
                anchor_part = unquote(raw_anchor).strip().lower()

                if not path_part:
                    if anchor_part:
                        checked_links += 1
                        checked_anchors += 1
                        if anchor_part not in anchor_cache.get(md_path.resolve(), set()):
                            errors.append(
                                f"{rel_md}:{lineno}: broken same-file anchor '#{raw_anchor}'"
                            )
                    continue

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
                    continue

                if anchor_part and resolved_target.is_file() and resolved_target.suffix.lower() == ".md":
                    checked_anchors += 1
                    target_anchors = anchor_cache.get(resolved_target)
                    if target_anchors is None:
                        target_anchors = extract_gfm_anchors(resolved_target)
                        anchor_cache[resolved_target] = target_anchors
                    if anchor_part not in target_anchors:
                        errors.append(
                            f"{rel_md}:{lineno}: broken markdown anchor '{target}' "
                            f"(anchor '#{anchor_part}' not found)"
                        )

    detail = (
        f"scanned {len(md_files)} markdown files, {checked_links} link(s), "
        f"{checked_anchors} anchor(s), {len(errors)} broken"
    )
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


def section_has_meaningful_body(lines: list[str], clean_lines: list[str], start_idx: int) -> bool:
    """Verify a markdown H2 section contains non-trivial body content before next H1/H2."""
    section_raw: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for j in range(start_idx + 1, len(lines)):
        m = ATX_HEADING_RE.match(clean_lines[j])
        if m and len(m.group(1)) <= 2:
            break

        line = lines[j]
        fm = FENCE_RE.match(line)
        if not in_fence:
            if fm:
                marker, rest = fm.group(1), fm.group(2)
                if marker[0] == "`" and "`" in rest:
                    section_raw.append(line)
                else:
                    in_fence = True
                    fence_char = marker[0]
                    fence_len = len(marker)
            else:
                section_raw.append(line)
        else:
            stripped = line.lstrip()
            if (
                len(line) - len(stripped) <= 3
                and stripped.startswith(fence_char * fence_len)
                and stripped.strip(fence_char).strip() == ""
            ):
                in_fence = False
                fence_char = ""
                fence_len = 0
            else:
                # Real code lines inside a fenced code block count as meaningful content
                if line.strip():
                    return True

    stripped_comments = HTML_COMMENT_RE.sub("", "\n".join(section_raw))
    for candidate in stripped_comments.splitlines():
        s = candidate.strip()
        if s and not HR_RE.match(s):
            return True
    return False


def check_skills_schema_and_indexes(root: Path) -> tuple[bool, str, list[str]]:
    errors: list[str] = []

    # 1. Check skills/ subdirectories for orphan dirs and validate every SKILL.md
    skills_dir = root / "skills"
    skill_files: list[Path] = []
    if skills_dir.is_dir():
        for child in sorted(skills_dir.iterdir()):
            if child.is_dir() and child.name not in SKIP_DIRS:
                skill_md = child / "SKILL.md"
                if not skill_md.is_file():
                    errors.append(
                        f"orphan skill directory without SKILL.md: {child.relative_to(root).as_posix()}"
                    )
                else:
                    skill_files.append(skill_md)

    for skill_md in skill_files:
        rel = skill_md.relative_to(root).as_posix()
        raw_bytes = skill_md.read_bytes()
        text = raw_bytes.decode("utf-8")
        lines = text.splitlines()
        clean_lines = strip_fenced_code_blocks(lines)
        est_tokens = estimate_tokens(text)

        if len(lines) > SKILL_MAX_LINES:
            errors.append(f"{rel}: lines {len(lines)} exceeds limit {SKILL_MAX_LINES}")
        if len(raw_bytes) > SKILL_MAX_BYTES:
            errors.append(f"{rel}: UTF-8 bytes {len(raw_bytes)} exceeds limit {SKILL_MAX_BYTES}")
        if est_tokens > SKILL_MAX_EST_TOKENS:
            errors.append(
                f"{rel}: estimated tokens {est_tokens:.1f} exceeds limit {SKILL_MAX_EST_TOKENS}"
            )

        positions: list[int] = []
        for prefix in SKILL_REQUIRED_SECTIONS:
            hits = [i for i, line in enumerate(clean_lines) if line.startswith(prefix)]
            if len(hits) == 0:
                errors.append(f"{rel}: missing required section prefix '{prefix}'")
            elif len(hits) > 1:
                errors.append(f"{rel}: duplicate section prefix '{prefix}'")
            else:
                idx = hits[0]
                positions.append(idx)
                if not section_has_meaningful_body(lines, clean_lines, idx):
                    errors.append(f"{rel}: section '{prefix}' has empty or trivial body")
        if len(positions) == len(SKILL_REQUIRED_SECTIONS) and positions != sorted(positions):
            errors.append(f"{rel}: required 5 sections are out of ascending order")

    # 2. Resolved-link index completeness checks
    skills_index = root / "skills/README.md"
    if skills_index.is_file():
        linked_in_skills = {p for _, _, p in extract_resolved_md_links(skills_index, root)}
        for skill_md in skill_files:
            if skill_md.resolve() not in linked_in_skills:
                errors.append(
                    f"skills/README.md missing link to {skill_md.relative_to(root).as_posix()}"
                )

    decisions_dir = root / "docs/decisions"
    decisions_index = decisions_dir / "README.md"
    adr_files = (
        sorted(p for p in decisions_dir.iterdir() if p.is_file() and ADR_FILE_RE.match(p.name))
        if decisions_dir.is_dir()
        else []
    )

    if decisions_index.is_file():
        linked_in_decisions = {p for _, _, p in extract_resolved_md_links(decisions_index, root)}
        index_lines = strip_fenced_code_blocks(
            decisions_index.read_text(encoding="utf-8").splitlines()
        )

        # Parse table rows using escape/code-aware splitter and dynamic '상태' column detection
        index_status_map: dict[Path, str] = {}
        status_col_idx = 2
        for line in index_lines:
            if not line.strip().startswith("|"):
                continue
            if TABLE_SEP_RE.match(line.strip()):
                continue
            cells = split_md_table_row(line)
            if len(cells) < 3:
                continue
            # Detect header row dynamically
            for idx, header_cell in enumerate(cells):
                if "상태" in header_cell or "status" in header_cell.lower():
                    if not MD_LINK_RE.search(cells[0]):
                        status_col_idx = idx
                        break
            if status_col_idx >= len(cells):
                continue
            cell0_unmasked = INLINE_CODE_RE.sub("", cells[0])
            for match in MD_LINK_RE.finditer(cell0_unmasked):
                target = normalize_link_target(match.group(1)).split("#", 1)[0].split("?", 1)[0]
                if not target or target.startswith("/"):
                    continue
                resolved = (decisions_index.parent / unquote(target)).resolve()
                if resolved in index_status_map:
                    errors.append(
                        f"docs/decisions/README.md has duplicate index row for "
                        f"{resolved.relative_to(root.resolve()).as_posix()}"
                    )
                else:
                    index_status_map[resolved] = cells[status_col_idx]

        for adr_path in adr_files:
            rel_adr = adr_path.relative_to(root).as_posix()
            if adr_path.resolve() not in linked_in_decisions:
                errors.append(f"docs/decisions/README.md missing link to {rel_adr}")
                continue
            adr_status = None
            for line in strip_fenced_code_blocks(adr_path.read_text(encoding="utf-8").splitlines()):
                m = ADR_STATUS_RE.match(line)
                if m:
                    adr_status = m.group(1).strip()
                    break
            if adr_status is None:
                errors.append(f"{rel_adr}: missing '- **상태(Status)**: ...' metadata line")
            else:
                table_status = index_status_map.get(adr_path.resolve())
                if table_status is None:
                    errors.append(f"docs/decisions/README.md table missing row for {rel_adr}")
                elif table_status != adr_status:
                    errors.append(
                        f"ADR status mismatch for {rel_adr}: file='{adr_status}' vs index='{table_status}'"
                    )

    sources_dir = root / "docs/sources"
    readme_path = root / "README.md"
    source_files = (
        sorted(p for p in sources_dir.iterdir() if p.is_file() and p.suffix.lower() == ".md")
        if sources_dir.is_dir()
        else []
    )
    if readme_path.is_file():
        linked_in_readme = {p for _, _, p in extract_resolved_md_links(readme_path, root)}
        for src in source_files:
            if src.resolve() not in linked_in_readme:
                errors.append(f"README.md missing link to {src.relative_to(root).as_posix()}")

    detail = (
        f"checked {len(skill_files)} skill(s), {len(adr_files)} ADR(s) + status sync, "
        f"{len(source_files)} source(s), {len(errors)} issue(s)"
    )
    return (len(errors) == 0, detail, errors)


def main() -> int:
    gates = [
        ("1. Required Files", check_required_files),
        ("2. AGENTS.md Budget & Structure", check_agents_budget),
        ("3. Tool & Source Neutrality", check_tool_neutrality),
        ("4. Markdown Links & GFM Anchors", check_markdown_links),
        ("5. Sensitive & Local Path Scan", check_sensitive_and_local_paths),
        ("6. Skill Schema, Indexes & ADR Sync", check_skills_schema_and_indexes),
    ]

    all_passed = True
    print(f"Running verification gates in: {REPO_ROOT.name}")
    print("-" * 72)
    for name, fn in gates:
        ok, detail, errors = fn(REPO_ROOT)
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name}: {detail}")
        if not ok:
            all_passed = False
            for err in errors:
                print(f"       - {err}")
    print("-" * 72)

    if all_passed:
        print(f"ALL GATES PASSED ({len(gates)}/{len(gates)})")
        return 0

    print("VERIFICATION FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
