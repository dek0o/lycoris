#!/usr/bin/env python3
## @file check.py
#  @brief algorithmic half of the LYCORIS markup check; stdlib only
#  @version 1.0.0
#
#  @purpose catch what an agent miscounts: broken anchor pairs, lost requirement ids,
#           log lines pointing at blocks that no longer exist
#  @scope structure only. Whether a contract is TRUE is the agent's half (review, sweep).
#  @depends stdlib; reads lycoris/project/context.xml, requirements.xml, graph.xml if present
#  @rationale requirement threading must be checkable "by algorithms and by agents";
#             grep counters miss swapped, crossed and renamed anchors.
#  @aag Agent -> check.py -> FAIL/WARN list with file:line -> phase report
#  @keywords validator, anchors, pairing, nesting, REQ registry, dropped requirement, log block reference
#  @modulemap
#    - SECTION_INPUT: project_paths, registry, graph_modules, code_files
#    - SECTION_CHECKS: check_anchors, check_file, check_registry_coverage
#    - SECTION_CLI: main
#  @changesummary v1.0.0 — first version
#
# Usage (from the project root):  python3 lycoris/tools/check.py [path ...]
# Without paths: code paths from context.xml -> Stack -> CodePaths, else src, app, tests.
# Exit code 1 if any FAIL. WARN lines never fail the run.

import re
import sys
from pathlib import Path

CODE_EXT = {".py", ".ts", ".tsx", ".js", ".jsx", ".go", ".rs", ".java", ".kt", ".cs",
            ".c", ".h", ".cpp", ".hpp", ".rb", ".php", ".swift", ".scala"}
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "dist", "build", ".doxygen", "lycoris"}

COMMENT = re.compile(r"^\s*(#|//|/\*|\*|--|<!--)")
REGION = re.compile(r"^\s*(?:#|//)\s*#?(end)?region\s+([A-Z][A-Z0-9_]*)\s*$")
ANCHOR = re.compile(r"\b(START|END)_(BLOCK_[A-Z0-9_]+|SECTION_[A-Z0-9_]+|MODULE_CONTRACT|MODULE_MAP"
                    r"|CHANGE_SUMMARY|CONTRACT:\s*[\w.]+)")
REQ = re.compile(r"\bREQ-\d+\b")
LOG_REF = re.compile(r"\[(M-[A-Z0-9-]+)\]\[[\w.<>]+\]\[((?:BLOCK|SECTION)_[A-Z0-9_]+)\]")
MODULE_CONTRACT = re.compile(r"@purpose\b|START_MODULE_CONTRACT")


# region SECTION_INPUT
#   PURPOSE: read project artifacts; every reader tolerates a missing file
#   KEYWORDS: context.xml, requirements.xml, graph.xml, CodePaths

def strip_xml_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def project_paths(root: Path) -> list[Path]:
    ctx = root / "lycoris/project/context.xml"
    if ctx.exists():
        m = re.search(r"<CodePaths>(.*?)</CodePaths>", strip_xml_comments(ctx.read_text(encoding="utf-8")), re.S)
        if m and m.group(1).strip():
            return [root / p.strip() for p in re.split(r"[,;\s]+", m.group(1).strip()) if p.strip()]
    return [root / p for p in ("src", "app", "tests")]


def registry(root: Path) -> dict[str, str] | None:
    path = root / "lycoris/project/requirements.xml"
    if not path.exists():
        return None
    text = strip_xml_comments(path.read_text(encoding="utf-8"))
    return {m.group(1): m.group(2) for m in re.finditer(r'<(REQ-\d+)\b[^>]*\bSTATUS="([^"]*)"', text)}


def graph_modules(root: Path) -> set[str]:
    path = root / "lycoris/project/graph.xml"
    if not path.exists():
        return set()
    return set(re.findall(r"<(M-[A-Z0-9-]+)\b", strip_xml_comments(path.read_text(encoding="utf-8"))))


def code_files(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for p in paths:
        if p.is_file() and p.suffix in CODE_EXT:
            files.append(p)
        elif p.is_dir():
            files += [f for f in sorted(p.rglob("*"))
                      if f.is_file() and f.suffix in CODE_EXT and not (set(f.relative_to(p).parts) & SKIP_DIRS)]
    return files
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


def is_test_file(path: Path) -> bool:
    return bool({"tests", "test", "__tests__"} & set(path.parts)) or path.name.startswith("test_") \
        or ".test." in path.name or ".spec." in path.name


def check_file(path: Path, reg: dict[str, str] | None, modules: set[str],
               all_blocks: set[str], own_blocks: set[str]) -> tuple[list[tuple[int, str]], list[tuple[int, str]], set[str]]:
    fails: list[tuple[int, str]] = []
    warns: list[tuple[int, str]] = []
    used_reqs: set[str] = set()
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    test = is_test_file(path)
    if not test and text.strip() and not MODULE_CONTRACT.search(text):
        fails.append((1, "no module contract (@purpose or START_MODULE_CONTRACT)"))
    for no, line in enumerate(lines, 1):
        for req in REQ.findall(line):
            used_reqs.add(req)
            if reg is not None and req not in reg:
                fails.append((no, f"{req} is not in the requirements registry"))
            elif reg is not None and reg[req] == "dropped":
                fails.append((no, f"{req} has status dropped but is still referenced"))
        for module, block in LOG_REF.findall(line):
            scope = all_blocks if test or not own_blocks else own_blocks
            if block not in scope:
                fails.append((no, f"log reference to {block}, but no such anchor exists" + ("" if test else " in this file")))
            if modules and module not in modules:
                warns.append((no, f"{module} is not in the root graph"))
    return fails, warns, used_reqs


def check_registry_coverage(reg: dict[str, str], used: set[str]) -> list[str]:
    return [f"{req} has status {status} but no code references it"
            for req, status in sorted(reg.items()) if status in ("implemented", "verified") and req not in used]
# endregion SECTION_CHECKS


# region SECTION_CLI
#   PURPOSE: run all checks, print FAIL/WARN lines with file:line, set the exit code
#   KEYWORDS: exit code, report

def main(argv: list[str]) -> int:
    root = Path.cwd()
    paths = [Path(a) for a in argv] or project_paths(root)
    files = code_files(paths)
    reg = registry(root)
    modules = graph_modules(root)
    fails = warns = 0

    def rel(p: Path) -> str:
        try:
            return str(p.resolve().relative_to(root.resolve()))
        except ValueError:
            return str(p)

    anchors: dict[Path, tuple[list[tuple[int, str]], set[str]]] = {
        f: check_anchors(f.read_text(encoding="utf-8", errors="replace").splitlines()) for f in files}
    all_blocks = set().union(*(names for _, names in anchors.values())) if anchors else set()
    used: set[str] = set()
    for f in files:
        problems, own = anchors[f]
        file_fails, file_warns, reqs = check_file(f, reg, modules, all_blocks, own)
        used |= reqs
        for no, msg in sorted(problems + file_fails):
            print(f"[FAIL] {rel(f)}:{no} — {msg}")
            fails += 1
        for no, msg in sorted(file_warns):
            print(f"[WARN] {rel(f)}:{no} — {msg}")
            warns += 1
    if reg is None:
        print("[WARN] lycoris/project/requirements.xml not found: requirement ids were not checked")
        warns += 1
    else:
        for msg in check_registry_coverage(reg, used):
            print(f"[FAIL] lycoris/project/requirements.xml — {msg}")
            fails += 1
    if not files:
        print("[WARN] no code files found in: " + ", ".join(rel(p) for p in paths))
        warns += 1
    print(f"check.py: {len(files)} files, {fails} FAIL, {warns} WARN")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
# endregion SECTION_CLI
