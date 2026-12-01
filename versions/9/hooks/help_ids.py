"""
MkDocs hook: stable help topic links.

The infoRouter apps never link to a help page's address. They link to
`<base>/9/en/go/<help_id>/`, and this hook writes a redirect there to
wherever the page with that `help_id` lives now. Pages can be renamed,
moved or merged without breaking a Help link in an installed system.

A page declares its topic in front matter:

    ---
    help_id: documents.versions
    v9_status: drafted
    ---

Ids come from versions/9/manifest.yml and the apps' src/config/helpTopics.ts.

Redirects are relative, so the built /9/ folder works unchanged when an
air-gapped customer hosts it on their own server.

A help_id used by two pages fails the build.
"""

import os
import re

from mkdocs.exceptions import PluginError

ID = re.compile(r"^[a-z]+(-[a-z]+)*\.[a-z0-9]+(-[a-z0-9]+)*$")

STUB = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Redirecting...</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={url}">
<script>location.replace("{url}" + (location.hash || ""))</script>
</head>
<body><p><a href="{url}">Continue to the help page</a>.</p></body>
</html>
"""

_topics = {}


def on_pre_build(config):
    _topics.clear()


def on_page_markdown(markdown, page, config, files):
    help_id = page.meta.get("help_id")
    if not help_id:
        return markdown
    if not ID.match(str(help_id)):
        raise PluginError(f"{page.file.src_path}: help_id '{help_id}' is not section.page")
    other = _topics.get(help_id)
    if other and other != page.url:
        raise PluginError(f"help_id '{help_id}' is used by two pages: {other} and {page.url}")
    _topics[help_id] = page.url
    return markdown


def on_post_build(config):
    site = config["site_dir"]
    for help_id, url in _topics.items():
        # Pages live under a language folder (en/...); so does go/.
        lang = url.split("/", 1)[0] if "/" in url else "en"
        target = "../../../" + url  # from <site>/<lang>/go/<id>/ up to <site>
        path = os.path.join(site, lang, "go", help_id, "index.html")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(STUB.format(url=target))
