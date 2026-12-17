#!/usr/bin/env python3
"""Repository documentation and integrity validation for JARVIS.

Read-only validation intended for local use and least-privilege GitHub Actions CI:
- parses every tracked JSON file;
- validates all JSON Schemas against Draft 2020-12 and checks schema invariants;
- verifies the documentation manifest counts and directory inventory;
- verifies the Git blob integrity manifest against its baseline and HEAD trees;
- validates relative Markdown links, anchors and explicit internal path references;
- scans tracked content and reachable added history lines for conservative
  credential/sensitive patterns, printing counts/paths only, never values;
- checks for conflict markers.

Exit code 0 means every check passed. This is not a full-history security
clearance and does not replace positive/negative schema fixtures, semantic
consistency checks, host security review or human release approval.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    from jsonschema import Draft202012Validator
except Exception as exc:  # noqa: BLE001
    print(f"FAIL python_import: jsonschema unavailable: {exc}", file=sys.stderr)
    sys.exit(2)

REPO = Path(__file__).resolve().parent.parent
DOC_MANIFEST = "JARVIS_MASTER_DOCUMENTATION/DOCUMENTATION_MANIFEST.json"
INT_MANIFEST = (
    "JARVIS_MASTER_DOCUMENTATION/90_SOURCE_ARCHIVES/"
    "CURRENT_GIT_BLOB_INTEGRITY_MANIFEST.json"
)
SCHEMA_DIR = "JARVIS_MASTER_DOCUMENTATION/17_SCHEMAS_AND_CONTRACTS/jsonschema/"
DRAFT_2020_12 = "https://json-schema.org/draft/2020-12/schema"

# Historical Batch 01 source-member names and the intentionally excluded Batch 67
# report are retained as provenance and are not expected to resolve as live paths.
ALLOWED_MISSING_INLINE_REFS = {
    (
        "JARVIS_MASTER_DOCUMENTATION/18_REQUIREMENT_TRACEABILITY/"
        "HISTORICAL_BATCH_01_REQUIREMENT_ID_CROSSWALK.md",
        "JARVIS_MASTER_DOCUMENTATION/01_PRODUCT_FOUNDATION/03_FUNCTIONAL_REQUIREMENTS.md",
    ),
    (
        "JARVIS_MASTER_DOCUMENTATION/90_SOURCE_ARCHIVES/SOURCE_TO_CANONICAL_CROSSWALK.md",
        "01_PRODUCT_FOUNDATION/01_PRODUCT_VISION.md",
    ),
    (
        "JARVIS_MASTER_DOCUMENTATION/90_SOURCE_ARCHIVES/SOURCE_TO_CANONICAL_CROSSWALK.md",
        "01_PRODUCT_FOUNDATION/02_PRODUCT_REQUIREMENTS.md",
    ),
    (
        "JARVIS_MASTER_DOCUMENTATION/BATCH_COMPLETION_REPORTS/"
        "BATCH_59_BATCH01_SOURCE_IDENTIFIER_RECONCILIATION.md",
        "JARVIS_MASTER_DOCUMENTATION/01_PRODUCT_FOUNDATION/03_FUNCTIONAL_REQUIREMENTS.md",
    ),
    (
        "JARVIS_MASTER_DOCUMENTATION/BATCH_COMPLETION_REPORTS/"
        "BATCH_59_BATCH01_SOURCE_IDENTIFIER_RECONCILIATION.md",
        "JARVIS_MASTER_DOCUMENTATION/01_PRODUCT_FOUNDATION/04_NON_FUNCTIONAL_REQUIREMENTS.md",
    ),
    (
        "JARVIS_MASTER_DOCUMENTATION/BATCH_COMPLETION_REPORTS/"
        "BATCH_60_BATCH01_PRODUCT_REQUIREMENTS_CROSSWALK.md",
        "JARVIS_MASTER_DOCUMENTATION/01_PRODUCT_FOUNDATION/02_PRODUCT_REQUIREMENTS.md",
    ),
    (
        "JARVIS_MASTER_DOCUMENTATION/BATCH_COMPLETION_REPORTS/"
        "BATCH_61_BATCH01_PRODUCT_VISION_PARAGRAPH_RECONCILIATION.md",
        "JARVIS_MASTER_DOCUMENTATION/01_PRODUCT_FOUNDATION/01_PRODUCT_VISION.md",
    ),
    (
        "JARVIS_MASTER_DOCUMENTATION/BATCH_COMPLETION_REPORTS/"
        "BATCH_62_BATCH01_PRODUCT_REQUIREMENTS_PARAGRAPH_RECONCILIATION.md",
        "JARVIS_MASTER_DOCUMENTATION/01_PRODUCT_FOUNDATION/02_PRODUCT_REQUIREMENTS.md",
    ),
    (
        "JARVIS_MASTER_DOCUMENTATION/FINAL_VALIDATION/BASELINE_ACCEPTANCE_2026-12-16.md",
        "JARVIS_MASTER_DOCUMENTATION/BATCH_COMPLETION_REPORTS/"
        "BATCH_67_BATCH01_ARCHITECTURE_PRINCIPLES_PARAGRAPH_RECONCILIATION.md",
    ),
}

PATTERNS = {
    "github_classic_token": re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b"),
    "github_fine_grained_pat": re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    "aws_access_key": re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    "api_key_assignment": re.compile(
        r"(?i)\b(?:api[_-]?key|apikey|secret[_-]?key|access[_-]?token|auth[_-]?token|"
        r"client[_-]?secret)\b\s*[:=]\s*['\"]?[A-Za-z0-9_\-./]{16,}"
    ),
    "password_assignment": re.compile(
        r"(?i)\bpassword\b\s*[:=]\s*['\"][^'\"]{8,}['\"]"
    ),
    "private_key_block": re.compile(
        r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY-----"
    ),
    "slack_webhook": re.compile(
        r"https://hooks\.slack\.com/services/[A-Za-z0-9/_-]{20,}"
    ),
    "google_api_key": re.compile(r"\bAIza[0-9A-Za-z_\-]{30,}\b"),
    "jwt_like": re.compile(
        r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"
    ),
    "email_address": re.compile(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    ),
    "windows_user_path": re.compile(r"[A-Za-z]:\\Users\\[^\\\s\"'`<>|]+"),
}
SENSITIVE_NAME_RX = re.compile(
    r"(?i)(^|/)(\.env[^/]*|id_rsa|id_ed25519|.*\.pem|.*\.key|.*\.p12|.*\.pfx|"
    r"credentials?|secrets?|tokens?|passwords?)(\.|/|$)"
)

failures: list[str] = []
lines: list[str] = []


def emit(text: str = "") -> None:
    print(text)
    lines.append(text)


def fail(message: str) -> None:
    failures.append(message)
    emit(f"FAIL {message}")


def check(condition: bool, name: str, detail: str = "") -> None:
    if condition:
        emit(f"PASS {name}" + (f" {detail}" if detail else ""))
    else:
        fail(name + (f": {detail}" if detail else ""))


def git(*args: str, binary: bool = False, check_rc: bool = True):
    env = os.environ.copy()
    env["GIT_OPTIONAL_LOCKS"] = "0"
    proc = subprocess.run(
        ["git", "-C", str(REPO), *args],
        capture_output=True,
        text=not binary,
        encoding=None if binary else "utf-8",
        errors=None if binary else "replace",
        env=env,
    )
    if check_rc and proc.returncode != 0:
        stderr = proc.stderr if not binary else proc.stderr.decode("utf-8", "replace")
        raise RuntimeError(f"git {' '.join(args)} failed: {stderr.strip()}")
    return proc


def tree_entries(rev: str) -> dict[str, dict[str, object]]:
    raw = git("ls-tree", "-r", "-l", "-z", rev).stdout
    result: dict[str, dict[str, object]] = {}
    for record in raw.split("\0"):
        if not record:
            continue
        meta, path = record.split("\t", 1)
        mode, kind, oid, size = meta.split()
        result[path] = {
            "mode": mode,
            "type": kind,
            "oid": oid,
            "size": int(size),
        }
    return result


def read_text(path: str) -> str:
    return (REPO / path).read_text(encoding="utf-8", errors="replace")


def github_slug(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"`", "", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[^\w\s\-\u00c0-\uffff]", "", text, flags=re.UNICODE)
    text = re.sub(r"\s", "-", text)
    return text


emit("=== JARVIS DOCUMENTATION VALIDATION ===")
head = git("rev-parse", "HEAD").stdout.strip()
head_tree_sha = git("rev-parse", "HEAD^{tree}").stdout.strip()
emit(f"repository_root={REPO}")
emit(f"head={head}")
emit(f"head_tree={head_tree_sha}")

tracked = sorted(
    p for p in git("ls-files", "-z").stdout.split("\0") if p
)
head_tree = tree_entries("HEAD")
check(
    sorted(head_tree) == tracked,
    "tracked_files_match_head_tree",
    f"tracked={len(tracked)} head_tree={len(head_tree)}",
)
status = git("status", "--porcelain", "--untracked-files=no").stdout.strip()
check(status == "", "tracked_worktree_clean", f"changed_entries={len(status.splitlines()) if status else 0}")

# 1. JSON parsing.
emit("\n=== JSON PARSE ===")
json_files = sorted(p for p in tracked if p.lower().endswith(".json"))
parsed_json: dict[str, object] = {}
json_errors: list[str] = []
for path in json_files:
    try:
        parsed_json[path] = json.loads(read_text(path))
    except Exception as exc:  # noqa: BLE001
        json_errors.append(f"{path}: {exc}")
for err in json_errors:
    emit(f"JSON_ERROR {err}")
check(not json_errors, "json_parse", f"files={len(json_files)} parsed={len(json_files) - len(json_errors)} errors={len(json_errors)}")

# 2. Documentation manifest.
emit("\n=== DOCUMENTATION MANIFEST ===")
doc = parsed_json.get(DOC_MANIFEST)
if not isinstance(doc, dict):
    fail("documentation_manifest_readable")
    doc = {}
computed_dirs: Counter[str] = Counter()
for path in tracked:
    parent = Path(path).parent.as_posix()
    key = "ROOT" if parent == "." else parent
    computed_dirs[key] += 1
manifest_dirs = doc.get("directory_file_counts", {})
manifest_dirs = manifest_dirs if isinstance(manifest_dirs, dict) else {}
dir_mismatches = []
for key in sorted(set(computed_dirs) | set(manifest_dirs)):
    if computed_dirs.get(key) != manifest_dirs.get(key):
        dir_mismatches.append(
            f"{key}: computed={computed_dirs.get(key)} manifest={manifest_dirs.get(key)}"
        )
emit(f"directory_entries={len(manifest_dirs)} computed_sum={sum(computed_dirs.values())} manifest_sum={sum(v for v in manifest_dirs.values() if isinstance(v, int))}")
for row in dir_mismatches:
    emit(f"DIRECTORY_MISMATCH {row}")
emit(f"manifest_repository={doc.get('repository')} visibility={doc.get('visibility')} branch={doc.get('branch')}")
check(doc.get("repository") == "taha-cs-22/JARVIS", "documentation_manifest_repository", str(doc.get("repository")))
check(doc.get("visibility") == "public", "documentation_manifest_visibility", str(doc.get("visibility")))
check(
    doc.get("tracked_file_count") == len(tracked),
    "documentation_manifest_tracked_file_count",
    f"manifest={doc.get('tracked_file_count')} actual={len(tracked)}",
)
check(not dir_mismatches, "documentation_manifest_directory_counts", f"mismatches={len(dir_mismatches)}")

schema_files = sorted(
    p for p in tracked if p.startswith(SCHEMA_DIR) and p.lower().endswith(".json")
)
check(
    doc.get("json_schema_files") == len(schema_files),
    "documentation_manifest_json_schema_files",
    f"manifest={doc.get('json_schema_files')} actual={len(schema_files)}",
)

# 3. Git blob integrity manifest.
emit("\n=== GIT BLOB INTEGRITY MANIFEST ===")
integ = parsed_json.get(INT_MANIFEST)
if not isinstance(integ, dict):
    fail("integrity_manifest_readable")
    integ = {}
entries = integ.get("entries", [])
entries = entries if isinstance(entries, list) else []
self_path = integ.get("self_excluded_path")
entry_map: dict[str, dict[str, object]] = {}
duplicate_paths: list[str] = []
for entry in entries:
    if not isinstance(entry, dict):
        duplicate_paths.append("NON_OBJECT_ENTRY")
        continue
    path = entry.get("path")
    if path in entry_map:
        duplicate_paths.append(str(path))
    entry_map[str(path)] = entry
emit(f"baseline_commit={integ.get('baseline_commit')} baseline_tree={integ.get('baseline_tree_sha')} baseline_files={integ.get('baseline_tracked_files')} entries={len(entries)} self_excluded={self_path}")
check(integ.get("repository") == "taha-cs-22/JARVIS", "integrity_manifest_repository", str(integ.get("repository")))
check(not duplicate_paths, "integrity_entry_paths_unique", f"duplicates={len(duplicate_paths)}")
check(self_path == INT_MANIFEST, "integrity_self_excluded_path", str(self_path))
check(self_path not in entry_map, "integrity_self_path_not_listed")
check(
    len(entries) == integ.get("baseline_tracked_files", -1) - 1,
    "integrity_entry_count_matches_baseline",
    f"entries={len(entries)} baseline_files={integ.get('baseline_tracked_files')}",
)

base_commit = str(integ.get("baseline_commit") or "")
base_proc = git("ls-tree", "-r", "-l", "-z", base_commit, check_rc=False)
if base_proc.returncode != 0:
    fail(f"integrity_baseline_commit_resolvable: {base_commit}")
    baseline_tree: dict[str, dict[str, object]] = {}
else:
    baseline_tree = {}
    for record in base_proc.stdout.split("\0"):
        if not record:
            continue
        meta, path = record.split("\t", 1)
        mode, kind, oid, size = meta.split()
        baseline_tree[path] = {"mode": mode, "type": kind, "oid": oid, "size": int(size)}
    actual_base_tree = git("rev-parse", f"{base_commit}^{{tree}}").stdout.strip()
    check(
        actual_base_tree == integ.get("baseline_tree_sha"),
        "integrity_baseline_tree_matches_field",
        f"actual={actual_base_tree} field={integ.get('baseline_tree_sha')}",
    )
    check(
        len(baseline_tree) == integ.get("baseline_tracked_files"),
        "integrity_baseline_file_count",
        f"tree={len(baseline_tree)} field={integ.get('baseline_tracked_files')}",
    )


def compare_tree(label: str, tree: dict[str, dict[str, object]]) -> None:
    if not tree:
        return
    missing = sorted(set(entry_map) - set(tree))
    extra = sorted(set(tree) - set(entry_map) - {self_path})
    oid_bad = sorted(
        p
        for p in set(entry_map) & set(tree)
        if entry_map[p].get("git_blob_sha") != tree[p]["oid"]
    )
    size_bad = sorted(
        p
        for p in set(entry_map) & set(tree)
        if entry_map[p].get("size_bytes") != tree[p]["size"]
    )
    for row in (missing + extra + oid_bad + size_bad)[:20]:
        emit(f"INTEGRITY_MISMATCH[{label}] {row}")
    emit(
        f"integrity_check[{label}]: missing={len(missing)} extra={len(extra)} "
        f"oid_mismatches={len(oid_bad)} size_mismatches={len(size_bad)}"
    )
    check(
        not (missing or extra or oid_bad or size_bad),
        f"integrity_manifest_matches_{label}_tree",
        f"missing={len(missing)} extra={len(extra)} oid={len(oid_bad)} size={len(size_bad)}",
    )


compare_tree("baseline", baseline_tree)
compare_tree("head", head_tree)

# 4. JSON Schema validation.
emit("\n=== JSON SCHEMA VALIDATION ===")
meta_errors: list[str] = []
ids: dict[str, list[str]] = {}
dialects: Counter[str] = Counter()
keyword_findings: list[tuple[str, str]] = []
for path in schema_files:
    schema = parsed_json.get(path)
    if not isinstance(schema, dict):
        meta_errors.append(f"{path}: schema is not a JSON object")
        continue
    try:
        Draft202012Validator.check_schema(schema)
    except Exception as exc:  # noqa: BLE001
        meta_errors.append(f"{path}: {str(exc).splitlines()[0]}")
    schema_id = schema.get("$id")
    if not isinstance(schema_id, str) or not schema_id:
        meta_errors.append(f"{path}: missing/empty $id")
    else:
        ids.setdefault(schema_id, []).append(path)
    dialect = str(schema.get("$schema"))
    dialects[dialect] += 1
    if dialect != DRAFT_2020_12:
        meta_errors.append(f"{path}: unexpected $schema {dialect}")

    def walk(node: object) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                if key in {"$ref", "$dynamicRef", "$recursiveRef", "$defs", "$anchor"}:
                    keyword_findings.append((path, key))
                walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(schema)

duplicate_ids = [k for k, v in ids.items() if len(v) > 1]
emit(f"schema_files={len(schema_files)} dialects={dict(dialects)} unique_ids={len(ids)} duplicate_id_values={len(duplicate_ids)} keyword_findings={len(keyword_findings)} meta_errors={len(meta_errors)}")
for err in meta_errors[:20]:
    emit(f"SCHEMA_META_ERROR {err}")
for path, key in keyword_findings[:20]:
    emit(f"SCHEMA_KEYWORD_FINDING {path} {key}")
check(not meta_errors, "json_schema_meta_validation", f"schemas={len(schema_files)} errors={len(meta_errors)}")
check(
    len(schema_files) == 47 and len(ids) == 47 and not duplicate_ids,
    "json_schema_unique_ids",
    f"schemas={len(schema_files)} unique_ids={len(ids)} duplicates={len(duplicate_ids)}",
)
check(not keyword_findings, "json_schema_no_ref_keywords", f"findings={len(keyword_findings)}")

# 5. Markdown links, anchors and explicit internal path references.
emit("\n=== MARKDOWN LINKS / ANCHORS / INTERNAL PATHS ===")
md_files = sorted(p for p in tracked if p.lower().endswith(".md"))
heading_cache: dict[str, set[str]] = {}


def anchors_for(path: str) -> set[str]:
    if path in heading_cache:
        return heading_cache[path]
    text = read_text(path)
    anchors: set[str] = set()
    counts: Counter[str] = Counter()
    in_fence = False
    for line in text.splitlines():
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.match(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if match:
            base = github_slug(match.group(2).strip())
            index = counts[base]
            counts[base] += 1
            anchors.add(base if index == 0 else f"{base}-{index}")
    heading_cache[path] = anchors
    return anchors


link_re = re.compile(r"(!?)\[([^\]]*)\]\(\s*([^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")
inline_code_path_re = re.compile(r"`([^`\n]+\.(?:md|json|py|yml|yaml|toml|ps1|txt))`")
link_total = 0
external_links = 0
unresolved: list[tuple[str, int, str, str]] = []
anchors_missing: list[tuple[str, int, str, str]] = []
absolute_local: list[tuple[str, int, str]] = []
for md in md_files:
    text = read_text(md)
    cleaned_lines = []
    in_fence = False
    for line in text.splitlines():
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            cleaned_lines.append("")
            continue
        cleaned_lines.append("" if in_fence else line)
    for lineno, line in enumerate(cleaned_lines, 1):
        for match in link_re.finditer(line):
            _bang, _label, target = match.groups()
            link_total += 1
            if target.startswith("#"):
                fragment = unquote(target[1:])
                if fragment and fragment.lower() not in anchors_for(md):
                    anchors_missing.append((md, lineno, target, "same-file anchor missing"))
                continue
            parts = urlsplit(target)
            if parts.scheme or target.startswith("//"):
                external_links += 1
                continue
            if re.match(r"^[A-Za-z]:[\\/]", target) or target.startswith("\\"):
                absolute_local.append((md, lineno, target))
                continue
            rel_path = unquote(parts.path)
            if not rel_path:
                continue
            if rel_path.startswith("/"):
                unresolved.append((md, lineno, target, "root-relative link not resolved"))
                continue
            resolved = (REPO / md).parent / rel_path
            try:
                resolved_rel = resolved.resolve().relative_to(REPO.resolve()).as_posix()
            except Exception:  # noqa: BLE001
                unresolved.append((md, lineno, target, "outside repo or missing"))
                continue
            if not resolved.exists():
                root_fallback = REPO / rel_path
                if root_fallback.exists():
                    unresolved.append(
                        (md, lineno, target, "resolves only from repository root")
                    )
                else:
                    unresolved.append((md, lineno, target, "missing file/dir"))
                continue
            if resolved.is_file() and parts.fragment and resolved_rel.endswith(".md"):
                fragment = unquote(parts.fragment)
                if fragment.lower() not in anchors_for(resolved_rel):
                    anchors_missing.append((md, lineno, target, "cross-file anchor missing"))
emit(
    f"markdown_files={len(md_files)} markdown_links_total={link_total} "
    f"external_links={external_links} unresolved={len(unresolved)} "
    f"missing_anchors={len(anchors_missing)} absolute_local_paths={len(absolute_local)}"
)
for row in unresolved[:50]:
    emit(f"LINK_UNRESOLVED {row[0]}:{row[1]} target={row[2]} reason={row[3]}")
for row in anchors_missing[:50]:
    emit(f"ANCHOR_MISSING {row[0]}:{row[1]} target={row[2]} reason={row[3]}")
for row in absolute_local[:50]:
    emit(f"ABSOLUTE_LOCAL_LINK {row[0]}:{row[1]} target={row[2]}")
check(not unresolved, "markdown_links_resolve", f"total={link_total} unresolved={len(unresolved)} external={external_links}")
check(not anchors_missing, "markdown_anchors_resolve", f"missing={len(anchors_missing)}")
check(not absolute_local, "no_absolute_local_links", f"found={len(absolute_local)}")

# Explicit internal path references in inline code.
code_refs = 0
code_missing: list[tuple[str, int, str]] = []
for md in md_files:
    text = read_text(md)
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), 1):
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for match in inline_code_path_re.finditer(line):
            raw = match.group(1).strip()
            if any(ch in raw for ch in " *<>|{}"):
                continue
            if not ("/" in raw or "\\" in raw):
                continue
            if raw.startswith(("http:", "https:", "file:", "C:", "D:")):
                continue
            cleaned = raw.replace("\\", "/")
            candidates = [
                (Path(md).parent / cleaned).as_posix(),
                cleaned,
                "JARVIS_MASTER_DOCUMENTATION/" + cleaned,
            ]
            valid_candidates = []
            for candidate in candidates:
                resolved = (REPO / candidate).resolve()
                try:
                    resolved.relative_to(REPO.resolve())
                except Exception:  # noqa: BLE001
                    continue
                valid_candidates.append(resolved)
            if not valid_candidates:
                continue
            code_refs += 1
            if not any(candidate.exists() for candidate in valid_candidates):
                code_missing.append((md, lineno, raw))
unexpected_missing = [
    row for row in code_missing if (row[0], row[2]) not in ALLOWED_MISSING_INLINE_REFS
]
allowed_found = len(code_missing) - len(unexpected_missing)
emit(
    f"inline_code_path_refs_checked={code_refs} missing_candidates={len(code_missing)} "
    f"allowed_historical_or_excluded={allowed_found} unexpected_missing={len(unexpected_missing)}"
)
for row in code_missing[:80]:
    tag = (
        "ALLOWED"
        if (row[0], row[2]) in ALLOWED_MISSING_INLINE_REFS
        else "UNEXPECTED"
    )
    emit(f"CODE_PATH_CANDIDATE_MISSING[{tag}] {row[0]}:{row[1]} ref={row[2]}")
check(not unexpected_missing, "explicit_internal_path_refs", f"checked={code_refs} missing={len(code_missing)} unexpected={len(unexpected_missing)}")

# 6. Conflict markers.
emit("\n=== CONFLICT MARKERS ===")
marker_hits: list[tuple[str, int]] = []
for path in tracked:
    text = read_text(path)
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.startswith(("<<<<<<<", "=======", ">>>>>>>")):
            marker_hits.append((path, lineno))
for row in marker_hits[:20]:
    emit(f"CONFLICT_MARKER {row[0]}:{row[1]}")
check(not marker_hits, "no_conflict_markers", f"hits={len(marker_hits)}")

# 7. Safe targeted credential/sensitive-pattern scan (counts/paths only).
emit("\n=== SAFE TARGETED SECRET / SENSITIVE-PATTERN SCAN ===")
emit("scope=current tracked tree and added lines across reachable commits; not full-history security clearance")
current_hits: dict[str, list[tuple[str, int]]] = {name: [] for name in PATTERNS}
for path in tracked:
    text = read_text(path)
    for name, rx in PATTERNS.items():
        for match in rx.finditer(text):
            current_hits[name].append((path, text.count("\n", 0, match.start()) + 1))
for name, hits in current_hits.items():
    emit(f"current_pattern[{name}]={len(hits)}")
    for path, lineno in hits[:20]:
        emit(f"  current_hit[{name}] path={path} line={lineno}")
current_total = sum(len(v) for v in current_hits.values())
sensitive_names = [p for p in tracked if SENSITIVE_NAME_RX.search(p)]
emit(f"sensitive_filename_candidates_current={len(sensitive_names)}")
for path in sensitive_names[:20]:
    emit(f"  sensitive_name path={path}")
check(current_total == 0, "targeted_secret_scan_current_tree", f"files={len(tracked)} hits={current_total}")
check(not sensitive_names, "sensitive_filename_scan_current_tree", f"hits={len(sensitive_names)}")

reachable_commits = [c for c in git("rev-list", "--all").stdout.split() if c]
emit(f"reachable_commits={len(reachable_commits)}")
history_counts = {name: 0 for name in PATTERNS}
history_unique: dict[str, set[tuple[str, str]]] = {name: set() for name in PATTERNS}
proc = subprocess.Popen(
    [
        "git",
        "-C",
        str(REPO),
        "log",
        "-p",
        "--all",
        "--no-color",
        "--format=@@COMMIT@@%H",
        "--no-ext-diff",
    ],
    stdout=subprocess.PIPE,
    stderr=subprocess.DEVNULL,
    env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"},
)
current_commit = ""
current_file = ""
for raw_line in proc.stdout:  # type: ignore[union-attr]
    line = raw_line.decode("utf-8", errors="replace").rstrip("\r\n")
    if line.startswith("@@COMMIT@@"):
        current_commit = line[len("@@COMMIT@@") :].strip()
        current_file = ""
        continue
    if line.startswith("diff --git "):
        parts = line.split(" ")
        if len(parts) >= 4:
            target = parts[3]
            current_file = target[2:] if target.startswith("b/") else target
        continue
    if not line.startswith("+") or line.startswith("+++"):
        continue
    content = line[1:]
    for name, rx in PATTERNS.items():
        if rx.search(content):
            history_counts[name] += 1
            history_unique[name].add((current_commit, current_file))
history_exit = proc.wait()
emit(f"history_scan_exit_code={history_exit}")
for name in PATTERNS:
    emit(
        f"history_pattern[{name}]_added_line_hits={history_counts[name]} "
        f"unique_commit_paths={len(history_unique[name])}"
    )
for name in PATTERNS:
    if name in {"email_address", "windows_user_path"}:
        continue
    for commit, path in sorted(history_unique[name])[:20]:
        emit(f"  history_hit[{name}] commit={commit} path={path}")
history_total = sum(history_counts.values())
check(history_exit == 0, "history_scan_exit")
check(history_total == 0, "targeted_secret_scan_reachable_history_added_lines", f"commits={len(reachable_commits)} hits={history_total}")

# Summary.
emit("\n=== SUMMARY ===")
summary = {
    "head": head,
    "tracked_files": len(tracked),
    "json_files": len(json_files),
    "json_parse_errors": len(json_errors),
    "schema_files": len(schema_files),
    "schema_meta_errors": len(meta_errors),
    "schema_unique_ids": len(ids),
    "markdown_files": len(md_files),
    "markdown_links_total": link_total,
    "markdown_unresolved": len(unresolved),
    "markdown_missing_anchors": len(anchors_missing),
    "inline_code_path_refs": code_refs,
    "inline_code_missing": len(code_missing),
    "inline_code_allowed_historical_or_excluded": allowed_found,
    "inline_code_unexpected_missing": len(unexpected_missing),
    "integrity_entries": len(entries),
    "current_secret_pattern_hits": current_total,
    "reachable_commits": len(reachable_commits),
    "history_secret_pattern_hits": history_total,
    "failure_count": len(failures),
}
emit("SUMMARY_JSON=" + json.dumps(summary, sort_keys=True))
if failures:
    emit(f"VALIDATION_RESULT=FAIL failure_count={len(failures)}")
    sys.exit(1)
emit("VALIDATION_RESULT=PASS failure_count=0")
