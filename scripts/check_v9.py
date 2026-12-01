#!/usr/bin/env python3
"""
check_v9.py - tests for the finished v9 help.

  1. The v9 site builds, and no written page has a broken link.
  2. Every help topic the Document Library links to (src/config/helpTopics.ts)
     has a page, and its /en/go/<id>/ redirect is in the build.
  3. Every page's help_id is in the manifest, and no id is used twice.
  4. No written page shows a v8 screenshot.
  5. How many pages are drafted, inherited (not yet rewritten) and reviewed.

It also gathers what the generation runs left for Orhan (questions,
unverified statements, screenshots to take) into versions/9/REVIEW.md.

Usage: python3 scripts/check_v9.py [--final]
  --final  pages still inherited and topics without a page are failures,
           not warnings: use it before release.
Exit code 1 when anything fails.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

import yaml

HELP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(HELP, "versions/9/docs")
EN = os.path.join(DOCS, "en")
MANIFEST = os.path.join(HELP, "versions/9/manifest.yml")
LOG = os.path.join(HELP, "versions/9/gen-log.jsonl")
TOPICS = os.path.join(os.path.dirname(HELP), "inforouter-doclib/src/config/helpTopics.ts")


def front(path):
    m = re.match(r"---\n(.*?)\n---", open(path, encoding="utf-8").read(800), re.S)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--mkdocs", default="mkdocs")
    args = ap.parse_args()
    fails, warns = [], []

    pages = {}
    for root, _dirs, files in os.walk(EN):
        for f in files:
            if f.endswith(".md"):
                p = os.path.join(root, f)
                pages[os.path.relpath(p, EN)[:-3]] = front(p)
    written = {k: v for k, v in pages.items() if v.get("help_id")}

    # 1. Build
    site = tempfile.mkdtemp(prefix="help9-")
    b = subprocess.run([args.mkdocs, "build", "-f", os.path.join(HELP, "versions/9/mkdocs.yml"),
                        "-d", site], capture_output=True, text=True)
    if b.returncode != 0:
        fails.append("build failed:\n" + b.stderr[-3000:])
    for line in b.stderr.splitlines():
        if "WARNING" not in line:
            continue
        m = re.search(r"Doc file '(?:en/)?([^']+)\.md'", line)
        if m and m.group(1) in written:
            fails.append("link: " + line.split("-", 1)[-1].strip())
        elif "not included in the \"nav\"" not in line:
            warns.append(line.split("-", 1)[-1].strip())

    # 2. App topics
    topics = re.findall(r'^\s*"([a-z-]+\.[a-z0-9-]+)":', open(TOPICS, encoding="utf-8").read(), re.M) \
        if os.path.exists(TOPICS) else []
    by_id = {}
    for k, v in written.items():
        by_id.setdefault(v["help_id"], []).append(k)
    missing = [t for t in topics if t not in by_id]
    (fails if args.final else warns).extend(f"topic without a page: {t}" for t in missing)
    if b.returncode == 0:
        for hid in by_id:
            if not os.path.exists(os.path.join(site, "en/go", hid, "index.html")):
                fails.append(f"no /en/go/{hid}/ redirect in the build")

    # 3. Ids
    d = yaml.safe_load(open(MANIFEST, encoding="utf-8"))
    known = {e["help_id"] for e in d["pages"] + d["new_pages"] if e.get("help_id")}
    for hid, ks in by_id.items():
        if len(ks) > 1:
            fails.append(f"help_id {hid} on several pages: {ks}")
        if hid not in known:
            fails.append(f"help_id {hid} ({ks[0]}) is not in the manifest")

    # 4. v8 screenshots on written pages
    for k in written:
        text = open(os.path.join(EN, k + ".md"), encoding="utf-8").read()
        for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text):
            if "/images/v9/" not in img and "images/v9/" not in img:
                fails.append(f"{k}: v8 image {img}")

    # 5. Status
    status = {"drafted": [], "reviewed": [], "inherited": []}
    for k, v in pages.items():
        s = v.get("v9_status", "inherited")
        status.setdefault(s, []).append(k)
    left = [k for k in status["inherited"]]
    (fails if args.final else warns).extend(
        [f"{len(left)} page(s) still inherited (not rewritten)"] if left else [])

    # Review list from the generation log
    review = []
    if os.path.exists(LOG):
        last = {}
        for line in open(LOG, encoding="utf-8"):
            try:
                r = json.loads(line)
                last[r["v9"]] = r
            except (ValueError, KeyError):
                pass
        for v9, r in sorted(last.items()):
            s = r.get("summary") or {}
            items = [("Question", q) for q in s.get("questions", [])] + \
                    [("Not verified", u) for u in s.get("unverified", [])] + \
                    [("Screenshot", x) for x in s.get("screenshots", [])]
            if r.get("result") not in ("drafted", "reviewed"):
                items.insert(0, ("Result", f"{r.get('result')} {r.get('reason', '')}".strip()))
            if items:
                review.append(f"## {v9}\n" + "\n".join(f"- **{a}:** {b}" for a, b in items))
        if review:
            open(os.path.join(HELP, "versions/9/REVIEW.md"), "w", encoding="utf-8").write(
                "# v9 help: open points from generation\n\nGenerated by scripts/check_v9.py.\n\n"
                + "\n\n".join(review) + "\n")

    print(f"pages: {len(pages)}  written: {len(written)}  "
          f"drafted: {len(status['drafted'])}  reviewed: {len(status['reviewed'])}  "
          f"inherited: {len(status['inherited'])}")
    print(f"app topics: {len(topics)}  with a page: {len(topics) - len(missing)}")
    if review:
        print(f"open points for review: {len(review)} page(s), see versions/9/REVIEW.md")
    for w in warns:
        print("WARN ", w)
    for f in fails:
        print("FAIL ", f)
    print("OK" if not fails else f"{len(fails)} failure(s)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
