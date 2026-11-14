#!/usr/bin/env python3
## @file check.py
#  @brief algorithmic half of the LYCORIS markup check; stdlib only
#  @version 1.1.0
#
#  @purpose catch what an agent miscounts: broken anchor pairs, lost requirement ids,
#           log lines pointing at blocks that no longer exist
#  @scope structure only. Whether a contract is TRUE is the agent's half (review, sweep).
#  @depends stdlib; reads lycoris/project/context.xml, requirements.xml, graph.xml if present
#  @rationale requirement threading must be checkable "by algorithms and by agents";
#             grep counters miss swapped, crossed and renamed anchors.
#  @aag Agent -> check.py -> FAIL/WARN list with file:line -> phase report
#  @keywords validator, anchors, pairing, nesting, REQ registry, dropped requirement, log block reference, legacy markup layers
#  @modulemap SECTION_INPUT: project_paths, registry, graph_modules, code_files;
#             SECTION_CHECKS: check_anchors, check_file, check_registry_coverage;
#             SECTION_CLI: main
#  @changesummary v1.1.0 — paths relative to project root; legacy MARKUP layers; explicit paths no longer break registry and block checks

# Usage (from the project root):  python3 lycoris/tools/check.py [path ...]
# Without paths: code paths from context.xml -> Stack -> CodePaths, else src, app, tests.
# With paths: only those files are reported; registry coverage is skipped (it needs the whole project).
# Exit code 1 if any FAIL. WARN lines never fail the run.

import re
import sys
from pathlib import Path

CODE_EXT = {".py", ".ts", ".tsx", ".js", ".jsx", ".go", ".rs", ".java", ".kt", ".cs",
            ".c", ".h", ".cpp", ".hpp", ".rb", ".php", ".swift", ".scala"}
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "dist", "build", ".doxygen",
             "lycoris", "research", "service_scripts"}
TEST_DIRS = {"tests", "test", "__tests__"}
LEGACY_UNMARKED = {"none", "traps"}

COMMENT = re.compile(r"^\s*(#|//|/\*|\*|--|<!--)")
REGION = re.compile(r"^\s*(?:#|//)\s*#?(end)?region\s+([A-Z][A-Z0-9_]*)\s*$")
ANCHOR = re.compile(r"\b(START|END)_(BLOCK_[A-Z0-9_]+|SECTION_[A-Z0-9_]+|MODULE_CONTRACT|MODULE_MAP"
                    r"|CHANGE_SUMMARY|CONTRACT:\s*[\w.]+)")
REQ = re.compile(r"\bREQ-\d+\b")
LOG_REF = re.compile(r"\[(M-[A-Z0-9-]+)\]\[[\w.<>]+\]\[((?:BLOCK|SECTION)_[A-Z0-9_]+)\]")
# a module contract is the FILE header, not any function contract that happens to carry @purpose
MODULE_CONTRACT = re.compile(r"^\s*##\s*@file\b|START_MODULE_CONTRACT", re.M)


# region SECTION_INPUT
#   PURPOSE: read project artifacts; every reader tolerates a missing file
#   KEYWORDS: context.xml, requirements.xml, graph.xml, CodePaths, MARKUP

def strip_xml_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def project_paths(root: Path) -> list[Path]:
    ctx = root / "lycoris/project/context.xml"
    if ctx.exists():
        m = re.search(r"<CodePaths>(.*?)</CodePaths>", strip_xml_comments(ctx.read_text(encoding="utf-8")), re.S)
        if m and m.group(1).strip():
            return [root / p.strip() for p in re.split(r"[,;\s]+", m.group(1).strip()) if p.strip()]
    return [root / p for p in ("src", "app", "tests")]


def registry(root: Path) -> dict[str, tuple[str, str]] | None:
    path = root / "lycoris/project/requirements.xml"
    if not path.exists():
        return None
    text = strip_xml_comments(path.read_text(encoding="utf-8"))
    reg: dict[str, tuple[str, str]] = {}
    for m in re.finditer(r"<(REQ-\d+)\b([^>]*)>", text):
        status = re.search(r'\bSTATUS="([^"]*)"', m.group(2))
        source = re.search(r'\bSOURCE="([^"]*)"', m.group(2))
        if status:
            reg[m.group(1)] = (status.group(1), source.group(1) if source else "")
    return reg


def graph_modules(root: Path) -> dict[str, tuple[str, str]]:
    path = root / "lycoris/project/graph.xml"
    if not path.exists():
        return {}
    text = strip_xml_comments(path.read_text(encoding="utf-8"))
    modules: dict[str, tuple[str, str]] = {}
    for m in re.finditer(r"<(M-[A-Z0-9-]+)\b([^>]*?)(/?)>", text):
        if m.group(3):                      # self-closing tag is a dependency reference, not a definition
            modules.setdefault(m.group(1), ("", "full"))
            continue
        markup = re.search(r'\bMARKUP="([^"]*)"', m.group(2))
        body = text[m.end():text.find(f"</{m.group(1)}>", m.end())]
        mod_path = re.search(r"<Path>(.*?)</Path>", body, re.S)
        modules[m.group(1)] = (mod_path.group(1).strip() if mod_path else "", markup.group(1) if markup else "full")
    return modules


def code_files(root: Path, paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for p in paths:
        p = p if p.is_absolute() else root / p
        if p.is_file() and p.suffix in CODE_EXT:
            files.append(p)
        elif p.is_dir():
            files += [f for f in sorted(p.rglob("*")) if f.is_file() and f.suffix in CODE_EXT
                      and not (set(rel_parts(root, f)) & SKIP_DIRS)]
    return list(dict.fromkeys(files))


def rel_parts(root: Path, path: Path) -> tuple[str, ...]:
    try:
        return path.resolve().relative_to(root.resolve()).parts
    except ValueError:
        return path.parts
# endregion SECTION_INPUT


# region SECTION_CHECKS
#   PURPOSE: per-file structural checks and registry coverage
#   KEYWORDS: unclosed anchor, crossed anchors, duplicate block name, unknown REQ, dropped REQ, dead log reference

## @purpose pairing, nesting and uniqueness of anchors in one file
#  @param lines file lines
#  @return (problems as (line_no, message), set of block and section names defined in the file)
#  @sideeffects none
#  @invariant every close matches the innermost open; nothing stays open at EOF; names unique per file
#  @keywords stack, nesting, swapped anchors, renamed closing anchor
def check_anchors(lines: list[str]) -> tuple[list[tuple[int, str]], set[str]]:
    # region BLOCK_SCAN_ANCHORS
    problems: list[tuple[int, str]] = []
    stack: list[tuple[str, int]] = []
    seen: dict[str, int] = {}
    for no, line in enumerate(lines, 1):
        events: list[tuple[bool, str]] = []
        m = REGION.search(line)
        if m:
            events.append((m.group(1) is None, m.group(2)))
        elif COMMENT.match(line):
            for a in ANCHOR.finditer(line):
                events.append((a.group(1) == "START", re.sub(r"\s+", "", a.group(2))))
        for is_open, name in events:
            if is_open:
                if name in seen:
                    problems.append((no, f"anchor {name} opened twice (first at line {seen[name]}); names must be unique in a file"))
                seen[name] = no
                stack.append((name, no))
            elif not stack:
                problems.append((no, f"closing anchor {name} without an opening one"))
            elif stack[-1][0] == name:
                stack.pop()
            elif any(n == name for n, _ in stack):
                inner, inner_no = stack[-1]
                problems.append((no, f"anchor {name} closed while {inner} (line {inner_no}) is still open: crossed anchors"))
                while stack and stack[-1][0] != name:
                    stack.pop()
                stack.pop()
            else:
                problems.append((no, f"closing anchor {name} does not match the open {stack[-1][0]} (line {stack[-1][1]})"))
    for name, no in stack:
        problems.append((no, f"anchor {name} is never closed"))
    names = {n for n in seen if n.startswith(("BLOCK_", "SECTION_"))}
    return problems, names
    # endregion BLOCK_SCAN_ANCHORS


def is_test_file(parts: tuple[str, ...]) -> bool:
    name = parts[-1]
    stem = name.split(".")[0]
    return bool(TEST_DIRS & set(parts[:-1])) or stem.startswith("test_") or stem.endswith("_test") \
        or ".test." in name or ".spec." in name


def markup_level(parts: tuple[str, ...], modules: dict[str, tuple[str, str]]) -> str:
    rel = "/".join(parts)
    for mod_path, level in modules.values():
        mod_path = mod_path.strip("/")
        if mod_path and (rel == mod_path or rel.startswith(mod_path + "/")):
            return level
    return "full"


def check_file(text: str, test: bool, level: str, reg: dict[str, tuple[str, str]] | None,
               modules: dict[str, tuple[str, str]], all_blocks: set[str], own_blocks: set[str],
               ) -> tuple[list[tuple[int, str]], list[tuple[int, str]], set[str]]:
    fails: list[tuple[int, str]] = []
    warns: list[tuple[int, str]] = []
    used_reqs: set[str] = set()
    if not test and text.strip() and level not in LEGACY_UNMARKED and not MODULE_CONTRACT.search(text):
        fails.append((1, "no module contract (file header '## @file' or START_MODULE_CONTRACT)"))
    for no, line in enumerate(text.splitlines(), 1):
        for req in REQ.findall(line):
            used_reqs.add(req)
            if reg is not None and req not in reg:
                fails.append((no, f"{req} is not in the requirements registry"))
            elif reg is not None and reg[req][0] == "dropped":
                fails.append((no, f"{req} has status dropped but is still referenced"))
        for module, block in LOG_REF.findall(line):
            # product code may only point at its own blocks; tests may point at any block of the project
            if block not in (all_blocks if test else own_blocks):
                fails.append((no, f"log reference to {block}, but no such anchor exists" + ("" if test else " in this file")))
            if modules and module not in modules:
                warns.append((no, f"{module} is not in the root graph"))
    return fails, warns, used_reqs


def check_registry_coverage(reg: dict[str, tuple[str, str]], used: set[str]) -> tuple[list[str], list[str]]:
    fails: list[str] = []
    warns: list[str] = []
    for req, (status, source) in sorted(reg.items()):
        if status in ("implemented", "verified") and req not in used:
            if source.startswith("legacy:"):
                warns.append(f"{req} (legacy) is not threaded through product code yet")
            else:
                fails.append(f"{req} has status {status} but no product code references it")
    return fails, warns
# endregion SECTION_CHECKS


# region SECTION_CLI
#   PURPOSE: run all checks, print FAIL/WARN lines with file:line, set the exit code
#   KEYWORDS: exit code, report, explicit paths

def main(argv: list[str]) -> int:
    root = Path.cwd()
    explicit = bool(argv)
    project = code_files(root, project_paths(root))
    selected = code_files(root, [Path(a) for a in argv]) if explicit else project
    scan = list(dict.fromkeys(project + selected))      # blocks are collected project-wide either way
    reg = registry(root)
    modules = graph_modules(root)
    fails = warns = legacy_unmarked = 0

    texts = {f: f.read_text(encoding="utf-8", errors="replace") for f in scan}
    anchors = {f: check_anchors(texts[f].splitlines()) for f in scan}
    all_blocks: set[str] = set().union(*(names for _, names in anchors.values())) if anchors else set()
    used: set[str] = set()
    for f in scan:
        parts = rel_parts(root, f)
        test = is_test_file(parts)
        level = markup_level(parts, modules)
        problems, own = anchors[f]
        file_fails, file_warns, reqs = check_file(texts[f], test, level, reg, modules, all_blocks, own)
        if not test:
            used |= reqs                                # a requirement named only in tests is not implemented
        if f not in selected:
            continue
        if not test and level in LEGACY_UNMARKED and not MODULE_CONTRACT.search(texts[f]):
            legacy_unmarked += 1
        for no, msg in sorted(problems + file_fails):
            print(f"[FAIL] {'/'.join(parts)}:{no} — {msg}")
            fails += 1
        for no, msg in sorted(file_warns):
            print(f"[WARN] {'/'.join(parts)}:{no} — {msg}")
            warns += 1
    if legacy_unmarked:
        print(f"[WARN] {legacy_unmarked} legacy files without a module contract (graph MARKUP none/traps)")
        warns += 1
    if reg is None:
        print("[WARN] lycoris/project/requirements.xml not found: requirement ids were not checked")
        warns += 1
    elif explicit:
        print("[WARN] explicit paths given: registry coverage skipped (run without paths before handing over a phase)")
        warns += 1
    else:
        cov_fails, cov_warns = check_registry_coverage(reg, used)
        for msg in cov_fails:
            print(f"[FAIL] lycoris/project/requirements.xml — {msg}")
        for msg in cov_warns:
            print(f"[WARN] lycoris/project/requirements.xml — {msg}")
        fails += len(cov_fails)
        warns += len(cov_warns)
    if not selected:
        print("[WARN] no code files found")
        warns += 1
    print(f"check.py: {len(selected)} files, {fails} FAIL, {warns} WARN")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
# endregion SECTION_CLI
