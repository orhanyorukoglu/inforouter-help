#!/usr/bin/env python3
"""
build_root.py - assemble the site root after the versioned builds.

Expects:
    site/8/   built from versions/8/mkdocs.yml
    site/9/   built from versions/9/mkdocs.yml

Writes into site/:
    index.html       -> redirects to the default version
    versions.json    -> drives the Material version selector
    sitemap.xml      -> sitemap index pointing at the public versions' sitemaps
    robots.txt
    404.html         -> catch-all for /en/ and /<version>/en/ URLs with no page or stub
    en/...           -> legacy redirect layer (old /en/ URLs -> /8/en/)
    files from root-static/ (e.g. Google Search Console verification)

Why the legacy layer points at v8: every URL under /en/ was published by the v8
site or the older ASPX help, and installed v8 systems link to them from the
product's Help buttons. Those users need v8 instructions, not v9.

Release-day switch: change DEFAULT_VERSION and PUBLIC_VERSIONS below (MENU_VERSIONS
already lists 9)
(and remove the noindex block in versions/9/overrides/main.html).

Usage:
    python scripts/build_root.py
"""

import json
import os
import re
import shutil

SITE = "site"
BASE_URL = "https://help.inforouter.com"

# The version the bare domain opens, and the versions in the sitemap and
# search. v9 stays out of both (and noindex) until release.
DEFAULT_VERSION = "8"
PUBLIC_VERSIONS = [
    {"version": "8", "title": "Version 8"},
    # {"version": "9", "title": "Version 9"},   # uncomment on V9 release
]

# The versions the version menu offers (versions.json). Version 9 is listed
# ahead of release (Orhan, 2026-12-01): a page the menu cannot find itself in
# shows the first entry, so /9/ pages said "Version 8".
MENU_VERSIONS = [
    {"version": "9", "title": "Version 9"},
    {"version": "8", "title": "Version 8"},
]

LEGACY_VERSION = "8"  # where old /en/ URLs go, permanently
BUILT_VERSIONS = ("8", "9")  # every version built under site/<v>/

STUB = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Redirecting...</title>
<link rel="canonical" href="{abs_url}">
<meta http-equiv="refresh" content="0; url={url}">
<script>location.replace("{url}" + (location.hash || ""))</script>
</head>
<body><p>This page has moved to <a href="{url}">{abs_url}</a>.</p></body>
</html>
"""


def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def stub(rel_path, url):
    """Write a 200-status redirect page. Never overwrites an existing file."""
    full = os.path.join(SITE, rel_path)
    if os.path.exists(full):
        return False
    abs_url = url if url.startswith("http") else BASE_URL + url
    write(full, STUB.format(url=url, abs_url=abs_url))
    return True


def legacy_target(url):
    """Rewrite a v8-era target (/en/X/) to its versioned home (/8/en/X/)."""
    if url.startswith("/en/"):
        return f"/{LEGACY_VERSION}{url}"
    return url


def main():
    for v in BUILT_VERSIONS:
        if not os.path.isdir(os.path.join(SITE, v)):
            raise SystemExit(f"site/{v} missing - build the versions first")

    # 1. Root entry point, version list, sitemap index, robots
    stub("index.html", f"/{DEFAULT_VERSION}/")
    write(os.path.join(SITE, "versions.json"),
          json.dumps([{**v, "aliases": []} for v in MENU_VERSIONS], indent=2))
    sitemaps = "\n".join(
        f"  <sitemap><loc>{BASE_URL}/{v['version']}/sitemap.xml</loc></sitemap>"
        for v in PUBLIC_VERSIONS)
    write(os.path.join(SITE, "sitemap.xml"),
          '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          f"{sitemaps}\n</sitemapindex>\n")
    write(os.path.join(SITE, "robots.txt"),
          f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")

    # 2. Static root files (search console verification etc.)
    if os.path.isdir("root-static"):
        for name in os.listdir("root-static"):
            shutil.copy2(os.path.join("root-static", name), os.path.join(SITE, name))

    # 3. Old ASPX/HTM stubs, retargeted from /en/ to /8/en/
    n_legacy = 0
    for root, _dirs, files in os.walk("legacy/en"):
        for name in files:
            if not name.endswith((".html", ".htm")):
                continue
            src = os.path.join(root, name)
            rel = os.path.relpath(src, "legacy")  # en/Foo.aspx/index.html
            html = open(src, encoding="utf-8").read()
            m = re.search(r'url=([^"\'>\s]+)', html)
            if m and stub(rel, legacy_target(m.group(1))):
                n_legacy += 1

    # 4. Every current v8 page: /en/Page/ -> /8/en/Page/
    n_pages = 0
    v8_en = os.path.join(SITE, LEGACY_VERSION, "en")
    for name in sorted(os.listdir(v8_en)):
        if os.path.isfile(os.path.join(v8_en, name, "index.html")):
            if stub(f"en/{name}/index.html", f"/{LEGACY_VERSION}/en/{name}/"):
                n_pages += 1

    # 5. 404 fallback for URLs with no page or stub: /en/X and /<version>/en/X
    #    (case variants, unknown .aspx, renamed pages)
    name_map = dict(re.findall(r"'([\w-]+)'\s*:\s*'([\w-]+)'",
                               open("legacy/redirects.js", encoding="utf-8").read()))
    pages = {}
    for v in BUILT_VERSIONS:
        en = os.path.join(SITE, v, "en")
        pages[v] = sorted(n for n in os.listdir(en)
                          if os.path.isfile(os.path.join(en, n, "index.html")))
    write(os.path.join(SITE, "404.html"), NOT_FOUND.replace(
        "__NAME_MAP__", json.dumps(name_map)).replace(
        "__PAGES__", json.dumps(pages)).replace(
        "__V__", LEGACY_VERSION).replace(
        "__DEFAULT__", DEFAULT_VERSION))

    print(f"default version: /{DEFAULT_VERSION}/")
    print(f"public versions: {[v['version'] for v in PUBLIC_VERSIONS]}")
    print(f"menu versions: {[v['version'] for v in MENU_VERSIONS]}")
    print(f"legacy ASPX/HTM stubs: {n_legacy}")
    print(f"v8 page stubs at /en/: {n_pages}")
    print(f"404 name map entries: {len(name_map)}")


NOT_FOUND = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Page not found - infoRouter Help</title>
<meta name="robots" content="noindex">
<script>
(function () {
  var map = __NAME_MAP__;            // lowercase old name -> v8 page name
  var pages = __PAGES__;             // version -> its real page names

  // Find a page name in one version: the rename map first (only when that
  // version has the page it names), then the name itself in any case.
  function find(v, key) {
    var byLower = {};
    pages[v].forEach(function (p) { byLower[p.toLowerCase()] = p; });
    return (map[key] && byLower[map[key].toLowerCase()]) || byLower[key];
  }

  var path = location.pathname;
  // A help topic the apps link to (/<version>/en/go/<help_id>/) whose page
  // is not written yet: that version's home, not a dead end.
  var go = path.match(/^\\/(\\d+)\\/en\\/go\\/[^\\/]+\\/?$/i);
  if (go && pages[go[1]]) { location.replace("/" + go[1] + "/"); return; }
  // Old /en/ URLs (they go to v8), and dead or miscased ones inside a
  // version (/8/en/..., /9/en/...), which stay in that version.
  var m = path.match(/^\\/(?:(\\d+)\\/)?en(?:\\/([^\\/]+?)(?:\\.(?:aspx|asp|htm|html))?)?\\/?$/i);
  if (!m) return;
  var v = m[1] || "__V__";
  if (!pages[v]) return;             // not a version we build
  var target = m[2] && find(v, m[2].toLowerCase());
  var dest = target ? "/" + v + "/en/" + target + "/" : "/" + v + "/";
  // A target that itself 404s would land here again: stop on this page.
  if (dest !== path) location.replace(dest + location.hash);
})();
</script>
<style>
  body { font-family: Roboto, -apple-system, Segoe UI, sans-serif; max-width: 40rem;
         margin: 4rem auto; padding: 0 1rem; color: #222; line-height: 1.6; }
  a { color: #3f51b5; }
</style>
</head>
<body>
<h1>Page not found</h1>
<p>The page you are looking for may have moved.</p>
<p><a href="/__DEFAULT__/">Go to the infoRouter Help home page</a></p>
</body>
</html>
"""

if __name__ == "__main__":
    main()
