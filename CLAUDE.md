# infoRouter Help (help.inforouter.com)

MkDocs (Material) site, deployed to GitHub Pages by `.github/workflows/deploy.yml`.
Most work here is writing the **version 9** manual from the V9 source code.

## Layout

| Path | Served at | What it is |
|---|---|---|
| `versions/8/` | `/8/` | Frozen v8 manual. **Do not edit**, except factual corrections Orhan asks for. |
| `versions/9/` | `/9/` | The v9 manual. Started as a copy of v8; being rewritten page by page. |
| `scripts/build_root.py` | `/` | Root redirect, `versions.json`, sitemap index, legacy redirects. |
| `legacy/` | `/en/...` | Old ASPX/HTM URL map. Every old `/en/` URL goes to `/8/en/`. Don't touch. |
| `root-static/` | `/` | Files copied to the site root as-is (search console verification). |

Bare domain → v8 until V9 ships. v9 is reachable at `/9/` and in the version menu (`MENU_VERSIONS`, since 2026-12-01), but out of the sitemap and `noindex`.
Release-day switch: `DEFAULT_VERSION` and `PUBLIC_VERSIONS` in `scripts/build_root.py`,
and remove the noindex block in `versions/9/overrides/main.html`.

Languages: pages live under `docs/en/`. Translations will be added later as `docs/<lang>/`
with the same file names. Keep that possible: no English text in file names you create
beyond the existing PascalCase convention, no language-specific paths in links.

## Page status and topic (v9 only)

Every page in `versions/9/docs/` has front matter:

```yaml
---
v9_status: inherited      # inherited | drafted | reviewed
help_id: documents.versions   # once the page has its V9 topic
---
```

- `inherited`: copied from v8, unchecked. Banner: "Not yet updated for version 9".
- `drafted`: rewritten by Claude Code from the V9 source. Banner: "awaiting review".
- `reviewed`: checked by Orhan (or someone he names). No banner. **Never set this yourself.**

A page becomes `drafted` only after every instruction, label and option on it has been
checked against the source. Partly checked pages stay `inherited`.

`help_id` is the stable topic the apps link to (`<base>/9/en/go/<help_id>/`). The hook
`versions/9/hooks/help_ids.py` writes that redirect to wherever the page lives, and fails
the build if two pages claim one id. Ids, v9 paths and sources for every page are in
**`versions/9/manifest.yml`**: it is the work list. A new topic goes in the manifest and in
the apps' `src/config/helpTopics.ts`.

What is left: `grep -L 'v9_status: drafted\|v9_status: reviewed' -r versions/9/docs --include=*.md`

## Where the truth is

V9 is three apps, each its own repo under `~/Projects/`:

| App | Repo | Covers |
|---|---|---|
| Document Library | `inforouter-doclib` | Everything an end user does: libraries, folders, documents, search, tasks, workflows, templates, properties, profile |
| Control Panel | `inforouter-control-panel` | Administration: users, groups, policies, settings, audit, retention schedules |
| Portals | `inforouter-portals` | Portal users and portal administration |

The backend API is documented at apidocs.inforouter.com. Feature behaviour lives in each
app's `src/api/` (what the server is asked) and `src/pages/` + `src/components/` (what the
user sees). The app's own `CLAUDE.md` explains its structure. Read it first.

### Starting map: v8 section → where to look in V9

Superseded by `versions/9/manifest.yml`, which has the source paths per page. Kept as an overview.

| v8 section (versions/9/mkdocs.yml nav) | Look first in |
|---|---|
| Getting Started, Login | doclib `src/pages/LoginPage.tsx`, `src/auth/`, `src/components/AppShell.tsx` |
| The Menu System, Work Area, Selecting Columns | doclib `src/components/AppShell.tsx`, `documents-pane/`, `library/`. **v8 UI; expect a rewrite or removal** |
| Working with Documents | doclib `src/api/documents.ts`, `components/document-viewer/`, `viewer-pane/`, `editor/`, `files/`, `pages/EditorPage.tsx` |
| Working with Folders, Folder rules | doclib `components/library-tree/`, `api/folderCatalog.ts`, `api/folderFlows.ts`, folder rules in `src/api/` |
| Form Templates | doclib `components/templates/`, `pages/TemplateFillPage.tsx` |
| Searching | doclib `components/advanced-search/`, `components/library-search/` |
| Custom Property Sets | doclib `components/properties/` |
| Document Libraries, Library Members | doclib `components/library/`, `library-rail/`, `api/libraryManagers.ts` |
| Tasks, Workflows, Author Reviews | doclib `pages/TasksPage.tsx`, `CreateTaskPageV2.tsx`, `components/tasks/`, `components/review-view/`, `api/documentWorkflows.ts` |
| User Profile (dashboard, my documents, favorites, recycle bin…) | doclib `pages/HomePage.tsx`, `pages/home/`, `pages/UserViewPage.tsx`, `api/myWork.ts`, `api/favorites*` |
| Custom Menus | doclib `api/customMenus.ts` |
| Security, Document/Folder Security | doclib `api/accessList.ts`, `api/folderAccessListCatalog.ts` |
| Administrative Functions, Users and User Management, Auth Policies, LDAP | **Control Panel** repo |
| Portals | **Portals** repo |
| Retention & Disposition, Archiving | doclib (per-document/folder), Control Panel (schedules) |
| Additional Modules (Office Add-in, Hot Folders, Scan Station, Email Scanner) | doclib `api/addins.ts` for what V9 exposes; the modules are separate products |

## Writing rules

1. **Only document what you can find in the source.** If you can't find how something
   works, don't guess. Leave the page `inherited` and list it in your summary.
2. **Use the exact UI wording**: button labels, menu items, dialog titles and field names
   as they appear in the code (or its translation strings), in **bold**.
3. **Product names**: "infoRouter", "Document Library", "Control Panel", "Portals".
   Never "doclib", "CP", internal component names or API method names in user-facing text.
4. **Audience first.** End-user pages explain the task ("To check out a document…").
   Admin pages say up front that the user needs administrator rights and which role.
5. **File names come from the manifest.** The app links by `help_id`, never by path, so a
   page may move to its manifest path freely. Don't invent paths or ids outside the manifest.
6. **Don't delete pages.** If a v8 feature doesn't exist in V9, say so in your summary
   and let Orhan decide. Don't quietly remove or empty the page.
7. **New V9 features get new pages** (listed under `new_pages` in the manifest), `drafted` once written, added to the
   `nav:` in `versions/9/mkdocs.yml` in the right section.
8. **Style**: short sentences, numbered steps for procedures, no marketing language,
   no em dashes. Use admonitions (`!!! note`, `!!! warning`) sparingly.
9. **Screenshots**: never leave a v8 screenshot on a `drafted` or `reviewed` page. Where a picture is
   needed and none exists yet, put a placeholder and list it in your summary:
   `<!-- screenshot: <short-id> | <what must be on screen> -->`
   V9 images go in `versions/9/docs/images/v9/`. Capture rules (1440×900, light theme,
   demo data only, no annotations) follow doclib's `SCREENSHOT-AND-VIDEO-PLAN.md`.
10. **No `shortcut:` comments in the code** (Orhan, 2026-12-27). Ponytail asks for them to mark a deliberate shortcut; say it in the reply instead.
11. **Attack the premise** (Orhan, 2026-12-27). When two fixes for the same problem have failed, don't write a third yet. Write down the one assumption both relied on, then test it with an observation that would come out differently if it were false. If it is false, look for what the failures have in common that it didn't predict.

## Doing a page

1. Read the v9 page (it starts as the v8 text), then the source for that feature.
2. Rewrite to match V9. Keep what still holds; replace what doesn't.
3. Move the page to its `v9` path from the manifest (lowercase, hyphenated), add its `help_id`,
   update `nav:` in `versions/9/mkdocs.yml`, and set `v9_status: drafted` only if every
   statement was checked.
4. Build: `mkdocs build -f versions/9/mkdocs.yml -d /tmp/help9` and fix warnings you caused.
5. Summarize: pages drafted, pages left `inherited` and why, screenshot placeholders added,
   v8 features not found in V9.

## Generating the remaining pages

Run on the Mac, from this repo (the sibling repos must sit beside it in ~/Projects):

```bash
python3 scripts/generate_v9.py --dry-run        # what is left, in order
python3 scripts/generate_v9.py --section documents
python3 scripts/generate_v9.py                  # everything left; resumable
python3 scripts/finalize_v9.py                  # nav, old copies, links, doclib BASELINE
python3 scripts/check_v9.py                     # tests; --final before release
```

One `claude -p` run per page, fresh context each time, in the repo that holds the
feature (doclib, control panel, portals, mailroom). A run writes its one page, and in
doclib adds `helpId` to that page's dialogs, nothing else. Progress: versions/9/gen-log.jsonl.
Open points the runs raise land in versions/9/REVIEW.md.

## Build and preview

```bash
pip install -r versions/9/requirements.txt
mkdocs serve -f versions/9/mkdocs.yml          # v9 alone, live reload
# full site exactly as deployed:
mkdocs build -f versions/8/mkdocs.yml -d "$PWD/site/8"
mkdocs build -f versions/9/mkdocs.yml -d "$PWD/site/9"
python scripts/build_root.py && python -m http.server -d site 8000
```
