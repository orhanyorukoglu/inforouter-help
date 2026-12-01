#!/usr/bin/env python3
"""
finalize_v9.py - the deterministic clean-up after generate_v9.py.

Safe to run any number of times. For every v9 page that has been written:
  1. removes the v8 copies it replaces from versions/9/docs/en/
     (and the copies of retired and skipped v8 pages);
  2. repoints every link in the v9 pages that went to a removed copy;
  3. rebuilds the v9 nav from the manifest: written pages at their new path,
     pages not written yet still at their v8 copy;
  4. sets BASELINE in the Document Library's helpTopics.test.ts to the number
     of dialogs still without a help topic.

Usage: python3 scripts/finalize_v9.py [--dry-run]
"""

import argparse
import os
import re

import yaml

HELP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(HELP, "versions/9/docs")
EN = os.path.join(DOCS, "en")
MKDOCS = os.path.join(HELP, "versions/9/mkdocs.yml")
MANIFEST = os.path.join(HELP, "versions/9/manifest.yml")
DOCLIB = os.path.join(os.path.dirname(HELP), "inforouter-doclib")

SECTIONS = [
    ("get-started", "Getting Started"),
    ("library", "Libraries and Folders"),
    ("documents", "Working with Documents"),
    ("metadata", "Properties and Metadata"),
    ("search", "Searching"),
    ("my-work", "My Work"),
    ("tasks", "Tasks"),
    ("workflows", "Workflows"),
    ("notifications", "Notifications and Subscriptions"),
    ("security", "Security"),
    ("records", "Records Management"),
    ("templates", "Templates"),
    ("integrations", "Integrations"),
    ("portals", "Portals"),
    ("admin", "Administration (Control Panel)"),
]

# Where links to a retired v8 page go now.
RETIRED_TARGET = "get-started/the-document-library"

LINK = re.compile(r"\]\(([^)\s#]+\.md)(#[^)]*)?\)")


def front(path):
    head = open(path, encoding="utf-8").read(600)
    m = re.match(r"---\n(.*?)\n---", head, re.S)
    return yaml.safe_load(m.group(1)) if m else {}


def title(path):
    m = re.search(r"^# (.+)$", open(path, encoding="utf-8").read(), re.M)
    return m.group(1).strip() if m else os.path.basename(path)[:-3]


def load():
    d = yaml.safe_load(open(MANIFEST, encoding="utf-8"))
    groups, retired, skipped = {}, [], []
    for e in d["pages"] + d["new_pages"]:
        if e["status"] == "retire":
            retired.append(e["v8"])
        elif e["status"] == "skip":
            skipped.append(e["v8"])
        elif e.get("v9"):
            groups.setdefault(e["v9"], []).append(e)
    return groups, retired, skipped


def written(v9):
    p = os.path.join(EN, v9 + ".md")
    return os.path.exists(p) and "help_id" in front(p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    groups, retired, skipped = load()

    # 1. Which v8 copies go, and where their links point now
    redirect = {}   # v8 name -> v9 path, or None to unlink
    for v9, entries in groups.items():
        if written(v9):
            for e in entries:
                if e.get("v8"):
                    redirect[e["v8"]] = v9
    for n in retired:
        redirect[n] = RETIRED_TARGET if written(RETIRED_TARGET) else None
    for n in skipped:
        redirect[n] = None

    removed = []
    for name, v9 in redirect.items():
        copy = os.path.join(EN, name + ".md")
        if os.path.exists(copy) and (v9 is None or os.path.join(EN, v9 + ".md") != copy):
            # A retired page whose target is not written yet stays for now.
            if name in retired and v9 is None:
                continue
            removed.append(copy)
    if not args.dry_run:
        for p in removed:
            os.remove(p)

    # 2. Relink
    gone = {os.path.normpath(os.path.join(EN, n + ".md")): v9 for n, v9 in redirect.items()}
    relinked = 0
    for root, _dirs, files in os.walk(DOCS):
        for f in files:
            if not f.endswith(".md"):
                continue
            path = os.path.join(root, f)
            if path in removed:
                continue
            text = open(path, encoding="utf-8").read()

            def fix(m):
                target = os.path.normpath(os.path.join(root, m.group(1)))
                if target not in gone or (os.path.exists(target) and target not in removed):
                    return m.group(0)
                v9 = gone[target]
                if v9 is None:
                    return "](#)"  # a skipped product; text stays, link goes
                new = os.path.relpath(os.path.join(EN, v9 + ".md"), root)
                return f"]({new})"

            new_text = LINK.sub(fix, text)
            new_text = re.sub(r"\[([^\]]+)\]\(#\)", r"\1", new_text)
            if new_text != text:
                relinked += 1
                if not args.dry_run:
                    open(path, "w", encoding="utf-8").write(new_text)

    # 3. Nav
    nav = ["nav:", "  - Home: index.md"]
    for key, label in SECTIONS:
        items = []
        # Manifest order: it lists each section's pages in reading order.
        for v9 in [g for g in groups if g.split("/")[0] == key]:
            if written(v9):
                rel = f"en/{v9}.md"
            else:
                owner = next((e for e in groups[v9] if e["status"] != "merge"), groups[v9][0])
                copy = owner.get("v8")
                if not copy or not os.path.exists(os.path.join(EN, copy + ".md")):
                    continue
                rel = f"en/{copy}.md"
            items.append((title(os.path.join(DOCS, rel)), rel))
        if items:
            nav.append(f"  - {label}:")
            nav += [f"    - {t.replace(':', ' -')}: {r}" for t, r in items]
    cfg = open(MKDOCS, encoding="utf-8").read()
    start = cfg.index("\nnav:\n") + 1
    end = re.search(r"\n(?=[a-z_]+:)", cfg[start + 5:])
    end = start + 5 + end.start() + 1 if end else len(cfg)
    cfg = cfg[:start] + "\n".join(nav) + "\n\n" + cfg[end:].lstrip("\n")
    if not args.dry_run:
        open(MKDOCS, "w", encoding="utf-8").write(cfg)

    # 4. doclib BASELINE
    baseline = None
    test = os.path.join(DOCLIB, "src/config/helpTopics.test.ts")
    if os.path.exists(test):
        baseline = count_without_help(os.path.join(DOCLIB, "src"))
        t = open(test, encoding="utf-8").read()
        t2 = re.sub(r"^const BASELINE = \d+;$", f"const BASELINE = {baseline};", t, flags=re.M)
        if t2 != t and not args.dry_run:
            open(test, "w", encoding="utf-8").write(t2)

    done = sum(1 for g in groups if written(g))
    print(f"pages written: {done} of {len(groups)}")
    print(f"v8 copies removed: {len(removed)}")
    print(f"files relinked: {relinked}")
    print(f"nav entries: {sum(1 for l in nav if l.startswith('    - '))}")
    if baseline is not None:
        print(f"doclib dialogs without a help topic: {baseline}")
    if args.dry_run:
        print("(dry run: nothing written)")


def opening_tag(src, start):
    depth, quote, i = 0, None, start + 1
    while i < len(src):
        c = src[i]
        if quote:
            if c == "\\":
                i += 1
            elif c == quote:
                quote = None
        elif c in "\"'`":
            quote = c
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif c == ">" and depth == 0:
            return src[start:i + 1]
        i += 1
    return src[start:]


def count_without_help(src_root):
    """Same rule as helpTopics.test.ts: ModalShell/ModalHeader tags with no
    helpId= and no `// no help:` line."""
    n = 0
    for root, _dirs, files in os.walk(src_root):
        for f in files:
            if not f.endswith(".tsx") or ".test." in f:
                continue
            path = os.path.join(root, f)
            if path.endswith(("ui/modal-shell.tsx", "ui/modal-header.tsx")):
                continue
            src = open(path, encoding="utf-8").read()
            for m in re.finditer(r"<(ModalShell|ModalHeader)(?=[\s/>])", src):
                tag = opening_tag(src, m.start())
                if re.search(r"\bhelpId=", tag) or re.search(r"// no help: \S", tag):
                    continue
                n += 1
    return n


if __name__ == "__main__":
    main()
