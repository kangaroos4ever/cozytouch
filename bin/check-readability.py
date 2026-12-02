#!/usr/bin/env python3
"""Report newly added or edited source lines that need a readability review."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import sys


SOURCE_EXTENSIONS = {
    ".swift", ".m", ".mm", ".c", ".h", ".cc", ".cpp", ".hpp",
    ".php", ".js", ".jsx", ".cjs", ".mjs", ".ts", ".tsx",
    ".css", ".scss", ".sass", ".less", ".html", ".htm", ".vue", ".svelte",
    ".sql", ".py", ".sh", ".bash", ".zsh", ".command", ".rb", ".go", ".rs",
    ".java", ".kt", ".kts", ".cs", ".ps1", ".lua", ".pl", ".r",
    ".yaml", ".yml", ".toml", ".xcconfig",
}
EXCLUDED_DIRS = {"vendor", "thirdparty", "third-party", "node_modules", "dependencies"}
EXCLUDED_PREFIXES = {
    ("integration", "update-manager", "upstream"),
    ("tools", "update-manager", "runtime"),
}
MINIFIED_SUFFIXES = (".min.css", ".min.js", ".min.cjs", ".min.mjs")
REVIEW_LENGTH = 160
HUNK = re.compile(rb"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")


def git(*args):
    return subprocess.check_output(["git", *args])


def is_source(path):
    parts = tuple(part.casefold() for part in path.parts)
    if EXCLUDED_DIRS.intersection(parts[:-1]):
        return False
    if any(parts[:len(prefix)] == prefix for prefix in EXCLUDED_PREFIXES):
        return False
    if path.name.casefold().endswith(MINIFIED_SUFFIXES):
        return False
    return (
        path.suffix.casefold() in SOURCE_EXTENSIONS
        or path.name in {"Dockerfile", "Containerfile", "Makefile", ".htaccess"}
        or path.name.startswith(("Dockerfile.", "Containerfile."))
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--staged", action="store_true", help="contrôler le contenu du prochain commit (par défaut)")
    mode.add_argument("--base", help="contrôler les commits de la branche depuis sa base commune avec cette référence")
    parser.add_argument("--strict", action="store_true", help="renvoyer 1 si des lignes dépassent le seuil de revue")
    args = parser.parse_args()
    os.chdir(os.fsdecode(git("rev-parse", "--show-toplevel")).rstrip("\n"))
    revisions = ["--cached"]
    if args.base:
        base = git("merge-base", args.base, "HEAD").decode("ascii").strip()
        revisions = [base, "HEAD"]
    options = ["diff", "--no-ext-diff", "--no-textconv", "--find-renames", "--diff-filter=AMRT", *revisions]
    records = iter(git(*options, "--name-status", "-z").split(b"\0"))
    findings = 0
    for status in records:
        if not status:
            break
        paths = [os.fsdecode(next(records))]
        if status.startswith(b"R"):
            paths.append(os.fsdecode(next(records)))
        path = Path(paths[-1])
        if not is_source(path):
            continue
        patch = git("--literal-pathspecs", *options, "--no-color", "--unified=0", "--", *paths)
        number = None
        for line in patch.split(b"\n"):
            match = HUNK.match(line)
            if match:
                number = int(match[1])
            elif line.startswith(b"diff --git "):
                number = None
            elif number is not None and line.startswith(b"+"):
                added = line[1:].removesuffix(b"\r")
                length = len(added.decode("utf-8", errors="replace").expandtabs(4))
                if length > REVIEW_LENGTH:
                    print(f"{path}:{number} — {length} caractères (seuil de revue : {REVIEW_LENGTH})")
                    findings += 1
                number += 1
            elif number is not None and line.startswith(b" "):
                number += 1
    print(f"Lisibilité : {findings} ligne(s) à revoir.")
    return int(args.strict and findings > 0)


if __name__ == "__main__":
    sys.exit(main())
