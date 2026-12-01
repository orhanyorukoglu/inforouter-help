---
name: help-docs
description: Use when asked to write, update or verify infoRouter V9 help pages (help.inforouter.com) for a Document Library feature, or to "document" a feature for end users. Writes into the sibling inforouter-help repo, not this one.
---

# Writing V9 help pages from this app

The help site is a separate repo: `~/Projects/inforouter-help`. If it isn't already an
accessible directory in this session, stop and tell Orhan to start Claude Code with
`--add-dir ../inforouter-help`.

1. **Read `../inforouter-help/CLAUDE.md` first and follow it.** It holds the page status
   rules (`v9_status: inherited | drafted | reviewed`), writing rules, the v8-section to source map,
   and the build check. Don't restate or override those rules here.
2. Work only in `../inforouter-help/versions/9/`. Never edit `versions/8/`.
3. This repo is the source of truth for what the Document Library does. Read the
   feature's `src/pages/`, `src/components/<area>/` and `src/api/` code before writing.
   Use UI labels exactly as the code renders them.
4. Admin features live in `inforouter-control-panel`, portal features in
   `inforouter-portals`. If a page needs those and they aren't in the session, leave the
   page `inherited` and say which repo is needed.
5. The only app change allowed while documenting: give the dialogs and screens the page
   covers their topic. Pass `helpId="<help_id>"` on their `ModalShell` / `ModalHeader`
   (or `// no help: <why>` inside the tag), add the id to `src/config/helpTopics.ts` if it
   is new, and lower `BASELINE` in `src/config/helpTopics.test.ts` to the new count.
   Nothing else: a bug or a confusing label goes in your summary.

Typical requests:
- "Document check-in/check-out" → find the v9 pages for it (`CheckIn.md`, `CheckOut.md`),
  verify against the source, rewrite, mark verified.
- "Document the new <feature>" → new page per the help repo's rule 7.
- "What help pages are left?" → run the status grep from the help repo's CLAUDE.md and
  group the remaining pages by nav section.
