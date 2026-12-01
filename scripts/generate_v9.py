#!/usr/bin/env python3
"""
generate_v9.py - write the v9 help pages, one Claude Code run per page.

Reads versions/9/manifest.yml, groups its entries by v9 page, and for each
page not written yet runs Claude Code headless (`claude -p`) in the repo that
holds the feature's source, with this repo added. Each run gets a fresh
context: the page's v8 text, where to look in the source, and the rules in
CLAUDE.md. It writes ONE page, and for Document Library pages adds `helpId`
to the dialogs that page covers. Everything else (nav, removing replaced v8
copies, relinking, the doclib BASELINE) is done afterwards by finalize_v9.py,
so runs never fight over shared files.

Progress is kept in versions/9/gen-log.jsonl; a page with a result there is
skipped, so the script can be stopped and started again.

Usage (from ~/Projects/inforouter-help, on the Mac):
    python3 scripts/generate_v9.py --dry-run              # list what would run
    python3 scripts/generate_v9.py --section documents    # one section
    python3 scripts/generate_v9.py --page records/cutoff  # one page
    python3 scripts/generate_v9.py                         # everything left
    python3 scripts/generate_v9.py --redo records/cutoff   # write a page again

Then: python3 scripts/finalize_v9.py && python3 scripts/check_v9.py
"""

import argparse
import datetime
import json
import os
import subprocess
import sys

import yaml

HELP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECTS = os.path.dirname(HELP)
MANIFEST = os.path.join(HELP, "versions/9/manifest.yml")
LOG = os.path.join(HELP, "versions/9/gen-log.jsonl")
V8 = os.path.join(HELP, "versions/8/docs/en")
V9 = os.path.join(HELP, "versions/9/docs/en")

REPOS = {
    "doclib": os.path.join(PROJECTS, "inforouter-doclib"),
    "control-panel": os.path.join(PROJECTS, "inforouter-control-panel"),
    "portals": os.path.join(PROJECTS, "inforouter-portals"),
    "mailroom": os.path.join(PROJECTS, "infoRouter-email-scanner"),
}

# Write in this order: what the app links to most, first.
SECTION_ORDER = [
    "get-started", "documents", "library", "my-work", "search", "metadata",
    "tasks", "workflows", "notifications", "security", "records",
    "templates", "integrations", "admin", "portals",
]

DONE = {"drafted", "inherited", "reviewed"}  # results that count as handled


def load_groups():
    d = yaml.safe_load(open(MANIFEST, encoding="utf-8"))
    groups = {}
    for e in d["pages"] + d["new_pages"]:
        if not e.get("v9"):
            continue
        groups.setdefault(e["v9"], []).append(e)
    pages = []
    for path, entries in groups.items():
        owner = next((e for e in entries if e["status"] != "merge"), entries[0])
        if owner["status"] in ("retire", "skip"):
            continue
        pages.append({
            "v9": path,
            "help_id": owner["help_id"],
            "status": owner["status"],
            "audience": owner.get("audience", "user"),
            "v8": [e["v8"] for e in entries if e.get("v8")],
            "sources": [e["sources"] for e in entries if e.get("sources")],
            "notes": [e["note"] for e in entries if e.get("note")],
        })
    order = {s: i for i, s in enumerate(SECTION_ORDER)}
    pages.sort(key=lambda p: (order.get(p["v9"].split("/")[0], 99), p["v9"]))
    return pages


def repo_for(page):
    if page["status"] == "control-panel" or page["v9"].startswith("admin/"):
        return "control-panel"
    if page["status"] == "portals" or page["v9"].startswith("portals/"):
        return "portals"
    if page["v9"] == "integrations/inforouter-mailroom":
        return "mailroom"
    return "doclib"


def already_done():
    done = {}
    if os.path.exists(LOG):
        for line in open(LOG, encoding="utf-8"):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("result") in DONE:
                done[r["v9"]] = r
    # Pages written before this script (the pilot) count as done.
    for root, _dirs, files in os.walk(V9):
        for f in files:
            if not f.endswith(".md"):
                continue
            text = open(os.path.join(root, f), encoding="utf-8").read(400)
            if "v9_status: drafted" in text or "v9_status: reviewed" in text:
                rel = os.path.relpath(os.path.join(root, f), V9)[:-3]
                done.setdefault(rel, {"result": "drafted", "v9": rel})
    return done


def prompt_for(page, repo):
    v8_files = "\n".join(
        f"   - versions/9/docs/en/{n}.md  (the v8 text, copied; may already be gone)"
        f"\n     original: versions/8/docs/en/{n}.md"
        for n in page["v8"]
    ) or "   - none: this is a new V9 feature with no v8 page"
    sources = "\n".join(f"   - {s}" for s in page["sources"]) or "   - none listed: find it"
    notes = "\n".join(f"   - {n}" for n in page["notes"]) or "   - none"
    app_rule = {
        "doclib": (
            "6. In THIS repo (the Document Library), give the dialogs this page documents\n"
            f"   their topic: add helpId=\"{page['help_id']}\" to their <ModalShell> / <ModalHeader>\n"
            "   opening tag. Nothing else in the app: no other code, no BASELINE change, no new\n"
            "   topics (the id already exists in src/config/helpTopics.ts). A bug or a confusing\n"
            "   label goes in your summary."
        ),
    }.get(repo, "6. Do not change this repo at all. It is source to read, nothing more.")

    return f"""You are writing ONE page of the infoRouter version 9 help.

The help repo is at ../inforouter-help. Read ../inforouter-help/CLAUDE.md first and
follow it exactly. The three pilot pages in ../inforouter-help/versions/9/docs/en/documents/
(check-out-and-check-in.md, versions.md, uploading.md) are the agreed standard for tone,
depth and structure: read one before you start.

The page
   path:     ../inforouter-help/versions/9/docs/en/{page['v9']}.md
   help_id:  {page['help_id']}
   audience: {page['audience']}
   status in manifest: {page['status']}

What it replaces (merge them all into this one page):
{v8_files}

Where to look in the source (this repo is {repo}):
{sources}

Decisions already made by Orhan, to follow:
{notes}

Rules
1. Only document what you can find in the source. Use the exact UI wording, in bold.
2. Front matter: help_id as above, and v9_status: drafted only if every statement was
   checked against the source; otherwise v9_status: inherited.
3. Write only that one page file in the help repo. Do not edit mkdocs.yml, the manifest,
   other pages, or delete anything: a script does that afterwards.
4. Link other v9 pages by their manifest path (versions/9/manifest.yml, field v9), relative
   to this page, even if they are not written yet.
5. No v8 screenshots. Where a picture is needed, add the placeholder from CLAUDE.md.
{app_rule}

When you are done, end your reply with exactly one line:
SUMMARY: {{"status": "drafted" or "inherited", "dialogs": [files you added helpId to],
"unverified": [statements you could not check], "screenshots": [placeholder ids],
"questions": [things Orhan must decide]}}
"""


def run(page, args):
    repo = repo_for(page)
    cwd = REPOS[repo]
    if not os.path.isdir(cwd):
        return {"result": "skipped", "reason": f"{cwd} not found"}
    cmd = [
        args.claude, "-p", prompt_for(page, repo),
        "--add-dir", HELP,
        "--permission-mode", "acceptEdits",
        "--allowedTools", "Read", "Glob", "Grep", "Edit", "Write",
        "--output-format", "json",
        "--max-turns", str(args.max_turns),
    ]
    if args.model:
        cmd += ["--model", args.model]
    started = datetime.datetime.now()
    try:
        out = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                             timeout=args.timeout)
    except subprocess.TimeoutExpired:
        return {"result": "timeout", "repo": repo}
    seconds = round((datetime.datetime.now() - started).total_seconds())
    if out.returncode != 0:
        return {"result": "error", "repo": repo, "seconds": seconds,
                "stderr": out.stderr[-2000:]}
    try:
        text = json.loads(out.stdout).get("result", "")
    except ValueError:
        text = out.stdout
    summary = {}
    for line in reversed(text.splitlines()):
        if line.startswith("SUMMARY:"):
            try:
                summary = json.loads(line[len("SUMMARY:"):].strip())
            except ValueError:
                pass
            break
    page_file = os.path.join(V9, page["v9"] + ".md")
    if not os.path.exists(page_file):
        return {"result": "error", "repo": repo, "seconds": seconds,
                "reason": "no page written", "reply": text[-2000:]}
    head = open(page_file, encoding="utf-8").read(400)
    status = "drafted" if "v9_status: drafted" in head else "inherited"
    return {"result": status, "repo": repo, "seconds": seconds, "summary": summary}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--section")
    ap.add_argument("--page")
    ap.add_argument("--redo")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--claude", default="claude")
    ap.add_argument("--model")
    ap.add_argument("--max-turns", type=int, default=60)
    ap.add_argument("--timeout", type=int, default=1800, help="seconds per page")
    args = ap.parse_args()

    done = already_done()
    todo = []
    for p in load_groups():
        if args.redo:
            if p["v9"] == args.redo:
                todo.append(p)
            continue
        if args.page and p["v9"] != args.page:
            continue
        if args.section and not p["v9"].startswith(args.section + "/"):
            continue
        if p["v9"] in done:
            continue
        todo.append(p)
    if args.limit:
        todo = todo[: args.limit]

    print(f"{len(todo)} page(s) to write, {len(done)} already done")
    for i, p in enumerate(todo, 1):
        line = f"[{i}/{len(todo)}] {p['v9']}  ({repo_for(p)}; from {', '.join(p['v8']) or 'new'})"
        if args.dry_run:
            print(line)
            continue
        print(line, flush=True)
        r = run(p, args)
        r.update({"v9": p["v9"], "help_id": p["help_id"],
                  "at": datetime.datetime.now().isoformat(timespec="seconds")})
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(r) + "\n")
        print(f"      -> {r['result']}"
              + (f" in {r.get('seconds')}s" if r.get("seconds") else "")
              + (f": {r.get('reason')}" if r.get("reason") else ""), flush=True)
        if r["result"] == "error" and "rate" in (r.get("stderr") or "").lower():
            print("Rate limited: stopping. Run again later to continue.")
            sys.exit(2)


if __name__ == "__main__":
    main()
