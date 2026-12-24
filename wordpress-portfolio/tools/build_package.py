#!/usr/bin/env python3
"""Build the WordPress package from the static site.

Regenerates every derived file of `wordpress-portfolio/`:

  * azim-portfolio/style.css      — theme header + shared design system + per-page CSS
  * azim-portfolio/assets/**      — copy of the static site assets (css/js/images/…)
  * azim-portfolio/assets/js/main.js — shared + page-specific scripts (guarded)
  * azim-portfolio/404.php        — 404 page markup
  * azim-content.xml              — WordPress import file (pages + posts)
  * azim-portfolio.zip            — theme archive for Appearance → Themes → Upload

Run from anywhere:  python3 wordpress-portfolio/tools/build_package.py
"""

from __future__ import annotations

import hashlib
import re
import shutil
import zipfile
from datetime import datetime, timezone
from html import unescape
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
PKG = ROOT / "wordpress-portfolio"
THEME = PKG / "azim-portfolio"
THEME_NAME = "azim-portfolio"
THEME_ASSETS = f"/wp-content/themes/{THEME_NAME}/assets/"

MARKER = "/* ====== Page-specific styles ====== */"

# Static pages in navigation order; slug = URL path after the domain.
PAGE_MAP = {
    "index.html": "/",
    "about.html": "/about/",
    "experience.html": "/experience/",
    "projects.html": "/projects/",
    "expertise.html": "/expertise/",
    "highlights.html": "/highlights/",
    "media.html": "/media/",
    "contact.html": "/contact/",
    "404.html": "/",
}

# Titles shown in wp-admin (browser titles are composed by WordPress).
PAGE_TITLES = {
    "index.html": "Azim Khan",
    "about.html": "About Azim Khan",
    "experience.html": "Experience",
    "projects.html": "Projects",
    "expertise.html": "Expertise",
    "highlights.html": "Career Highlights",
    "media.html": "Media & Stories",
    "contact.html": "Contact",
}

PAGE_IDS = {
    "index.html": 101,
    "about.html": 102,
    "experience.html": 103,
    "projects.html": 104,
    "expertise.html": 105,
    "highlights.html": 106,
    "media.html": 107,
    "contact.html": 108,
}

POSTS = [
    # (file, slug, date "YYYY-MM-DD HH:MM:SS")
    ("blog-growth-built-on-delivery.html", "growth-built-on-delivery", "2026-01-27 09:00:00"),
    ("blog-the-people-behind-the-process.html", "the-people-behind-the-process", "2026-01-22 09:00:00"),
    ("blog-from-concept-to-handover.html", "from-concept-to-handover", "2026-01-24 09:00:00"),
    ("blog-design-vision-on-the-ground.html", "design-vision-on-the-ground", "2026-01-23 09:00:00"),
]

PROJECT_PAGES = [
    "project-ericsson-ahmedabad.html",
    "project-lt-finance-bengaluru.html",
    "project-lt-finance-mahape.html",
    "project-luminous-haridwar.html",
]

BLOG_INDEX_PAGE = ("blog", "Journal", 109)
BLOG_INDEX_EXCERPT = (
    "Stories on leadership, client relationships and execution at FocusOn Interiors."
)

PAGE_DATE = "2026-01-15 10:00:00"

THEME_STYLE_HEADER = """/*
Theme Name: Azim Khan Portfolio
Theme URI: https://focusoninteriors.com/
Author: FocusOn Interiors
Author URI: https://focusoninteriors.com/
Description: Executive portfolio theme for Azim Khan, CEO of FocusOn Interiors. Converted from the static site so every page, project and story can be edited in WordPress.
Version: 1.0.0
Requires at least: 6.0
Tested up to: 6.7
Requires PHP: 7.4
License: GNU General Public License v2 or later
License URI: http://www.gnu.org/licenses/gpl-2.0.html
Text Domain: azim-portfolio
Tags: portfolio, blog, custom-menu, featured-images, one-column, two-columns
*/

"""


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_noscript(text: str) -> str:
    return re.sub(r"<noscript>.*?</noscript>", "", text, flags=re.S)


def style_blocks(text: str) -> list[str]:
    return re.findall(r"<style[^>]*>(.*?)</style>", strip_noscript(text), flags=re.S)


def noscript_styles(text: str) -> list[str]:
    out: list[str] = []
    for block in re.findall(r"<noscript>(.*?)</noscript>", text, flags=re.S):
        out.extend(re.findall(r"<style[^>]*>(.*?)</style>", block, flags=re.S))
    return out


def main_markup(text: str) -> str:
    match = re.search(r"<main[^>]*>(.*?)</main>", text, flags=re.S)
    if not match:
        raise SystemExit("no <main> found")
    return match.group(1)


def head_bits(text: str) -> tuple[str, str]:
    """Return the raw (HTML-entity-decoded) document title and meta description."""
    title = re.search(r"<title>(.*?)</title>", text, flags=re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', text)
    return (
        unescape(title.group(1).strip()) if title else "",
        unescape(desc.group(1)) if desc else "",
    )


def script_bodies(text: str) -> list[tuple[str, str]]:
    """Return (attrs, body) for every inline script."""
    return re.findall(r"<script([^>]*)>(.*?)</script>", text, flags=re.S)


# ---------------------------------------------------------------- url rewriting

def build_url_map() -> dict[str, str]:
    url_map = dict(PAGE_MAP)
    for path in sorted(ROOT.glob("blog-*.html")):
        url_map[path.name] = "/" + path.stem[len("blog-"):] + "/"
    for path in sorted(ROOT.glob("project-*.html")):
        url_map[path.name] = "/" + path.stem + "/"
    return url_map


def rewrite_url(url: str, url_map: dict[str, str]) -> str:
    if url.startswith(("http:", "https:", "mailto:", "tel:", "data:", "#", "javascript:")):
        return url
    path, sep, frag = url.partition("#")
    if path.startswith("assets/"):
        new = THEME_ASSETS + path[len("assets/"):]
    elif path in url_map:
        new = url_map[path]
    else:
        raise SystemExit(f"unmapped relative URL: {url!r}")
    return new + sep + frag


ATTR_RE = re.compile(r'\b(href|src|data-full|poster)="([^"]*)"')


def rewrite_markup(markup: str, url_map: dict[str, str]) -> str:
    def sub(match: re.Match) -> str:
        return f'{match.group(1)}="{rewrite_url(match.group(2), url_map)}"'

    return ATTR_RE.sub(sub, markup)


# ---------------------------------------------------------------- css helpers

def iter_rules(css: str):
    """Yield (selector, body) for every rule, looking through @media blocks."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    pos, n = 0, len(css)
    while pos < n:
        brace = css.find("{", pos)
        if brace == -1:
            break
        prelude = css[pos:brace].strip()
        depth, end = 1, brace + 1
        while end < n and depth:
            if css[end] == "{":
                depth += 1
            elif css[end] == "}":
                depth -= 1
            end += 1
        body = css[brace + 1:end - 1]
        if prelude.startswith("@") and not prelude.startswith(("@font-face", "@keyframes")):
            # at-rule block (media/supports/layer/…) — recurse into its body
            yield from iter_rules(body)
        elif prelude:
            for selector in prelude.split(","):
                selector = selector.strip()
                if selector:
                    yield selector, re.sub(r"\s+", " ", body).strip()
        pos = end


# ---------------------------------------------------------------- build pieces

def collect_pages() -> list[dict]:
    url_map = build_url_map()
    files = (
        list(PAGE_MAP)
        + [f for f, _, _ in POSTS]
        + PROJECT_PAGES
    )
    # de-duplicate while keeping order
    seen, ordered = set(), []
    for name in files:
        if name not in seen:
            seen.add(name)
            ordered.append(name)

    pages = []
    for name in ordered:
        text = read(ROOT / name)
        title, desc = head_bits(text)
        pages.append(
            dict(
                file=name,
                title=title,
                excerpt=desc,
                main=rewrite_markup(main_markup(text), url_map),
                text=text,
            )
        )
    return pages


def build_style_css(pages: list[dict]) -> str:
    cores: dict[str, str] = {}
    specifics: list[tuple[str, str]] = []
    for page in pages:
        blocks = style_blocks(page["text"])
        if len(blocks) != 1:
            raise SystemExit(f"{page['file']}: expected 1 style block, got {len(blocks)}")
        block = blocks[0]
        idx = block.find(MARKER)
        if idx == -1:
            raise SystemExit(f"{page['file']}: marker not found")
        cores[page["file"]] = block[:idx]
        specifics.append((page["file"], block[idx + len(MARKER):].strip("\n")))

    shared = cores["index.html"]
    shared_lines = set(shared.split("\n"))
    location_lines: list[str] = []
    for name, core in cores.items():
        if name == "index.html":
            continue
        core_lines = core.split("\n")
        if name.startswith("blog-"):
            # Blog pages share the same core plus aria-current="location" nav
            # rules (the Media link on story pages) — keep just those extras.
            only_blog = [line for line in core_lines if line not in shared_lines]
            only_shared = [line for line in shared.split("\n") if line not in set(core_lines)]
            if not only_blog or any('aria-current="location"' not in line for line in only_blog):
                raise SystemExit(f"{name}: unexpected shared-CSS delta {only_blog[:3]!r}")
            if len(only_shared) != len(only_blog):
                raise SystemExit(f"{name}: unexpected shared-CSS delta {only_shared[:3]!r}")
            if location_lines and only_blog != location_lines:
                raise SystemExit(f"{name}: conflicting location nav rules")
            location_lines = only_blog
            continue
        if core != shared:
            raise SystemExit(f"{name}: shared design system differs from index.html")

    parts = [THEME_STYLE_HEADER, shared]
    if location_lines:
        parts.append(
            "\n/* Nav state for story pages — aria-current=\"location\" on the Media link\n"
            "   (same rules the original blog pages carried in their shared CSS). */\n"
            + "\n".join(location_lines)
        )
    seen_specs: dict[str, str] = {}
    for name, spec in specifics:
        if not spec.strip():
            continue
        digest = hashlib.md5(spec.encode()).hexdigest()
        if digest in seen_specs:
            # Story pages and project pages repeat byte-identical CSS.
            parts.append(
                f"\n/* ====== {name} — identical to {seen_specs[digest]} ====== */"
            )
            continue
        seen_specs[digest] = name
        parts.append(f"\n/* ====== {name} ====== */\n{spec}")
    return "\n".join(parts).rstrip() + "\n"


def build_main_js(pages: list[dict]) -> str:
    shared_hashes: set[str] = set()
    shared_body = ""
    specific: list[tuple[str, str]] = []

    for page in pages:
        for attrs, body in script_bodies(page["text"]):
            if "src=" in attrs:
                continue  # external script — enqueued by functions.php
            body = body.strip()
            if "ld+json" in attrs or '"@context"' in body[:80]:
                continue  # structured data — lives in header.php
            if body.startswith("document.documentElement.classList.add"):
                continue  # moved to header.php
            if "ak-intro-seen" in body:
                continue  # intro mode pre-paint — moved to header.php
            if "Shared behaviour" in body:
                digest = hashlib.md5(body.encode()).hexdigest()
                shared_hashes.add(digest)
                shared_body = body
            else:
                specific.append((page["file"], body))

    if len(shared_hashes) != 1:
        raise SystemExit(f"shared script is not identical on every page: {shared_hashes}")

    # Page-specific scripts are safe on every page thanks to their own element
    # guards; the homepage intro block gets an extra outer guard.
    by_file: dict[str, str] = {}
    for name, body in specific:
        if name in by_file and by_file[name] != body:
            raise SystemExit(f"{name}: conflicting page scripts")
        by_file[name] = body

    order = [
        "index.html",
        "projects.html",
        "experience.html",
        "contact.html",
    ]
    blocks = []
    for name in order:
        body = by_file.pop(name, None)
        if body is None:
            raise SystemExit(f"missing page script for {name}")
        if name == "index.html":
            blocks.append(
                "/* Homepage: intro sequence + scroll-lit statement */\n"
                "if (document.getElementById('intro') || document.querySelector('[data-scrolllit]')) {\n"
                + body
                + "\n}"
            )
        else:
            blocks.append(body)
    if by_file:
        raise SystemExit(f"unprocessed page scripts: {list(by_file)}")

    header = (
        "/* Azim Khan portfolio — theme scripts, assembled from the original static site.\n"
        "   Shared behaviour first; page-specific blocks only run when their elements exist. */\n"
    )
    return header + "\n\n" + shared_body.strip() + "\n\n" + "\n\n".join(blocks) + "\n"


def build_404(pages: list[dict]) -> str:
    page = next(p for p in pages if p["file"] == "404.html")
    content = page["main"].strip("\n")
    if "<?php" in content or "?>" in content:
        raise SystemExit("404 content contains PHP delimiters")
    return (
        "<?php\n"
        "/**\n"
        " * 404 — page not found.\n"
        " * Content is generated from 404.html by tools/build_package.py.\n"
        " *\n"
        " * @package azim-portfolio\n"
        " */\n"
        "\n"
        "get_header();\n"
        "?>\n"
        "\n"
        '<main id="main" tabindex="-1">\n'
        f"{content}\n"
        "</main>\n"
        "\n"
        "<?php\n"
        "get_footer();\n"
    )


# ---------------------------------------------------------------- xml / wxr

def cdata(value: str) -> str:
    if "]]>" in value:
        raise SystemExit("CDATA terminator inside content")
    return f"<![CDATA[{value}]]>"


def wxr_item(*, item_id: int, title: str, link: str, slug: str, date: str,
             content: str, excerpt: str, post_type: str, base: str,
             creator: str = "admin") -> str:
    when = datetime.strptime(date, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
    guid = f"{base}/?{'page_id' if post_type == 'page' else 'p'}={item_id}"
    fields = [
        f"  <title>{escape(title)}</title>",
        f"  <link>{escape(link)}</link>",
        f"  <pubDate>{when.strftime('%a, %d %b %Y %H:%M:%S +0000')}</pubDate>",
        f"  <dc:creator>{cdata(creator)}</dc:creator>",
        f'  <guid isPermaLink="false">{escape(guid)}</guid>',
        "  <description></description>",
        f"  <content:encoded>{cdata(content)}</content:encoded>",
        f"  <excerpt:encoded>{cdata(excerpt)}</excerpt:encoded>",
        f"  <wp:post_id>{item_id}</wp:post_id>",
        f"  <wp:post_date>{cdata(date)}</wp:post_date>",
        f"  <wp:post_date_gmt>{cdata(date)}</wp:post_date_gmt>",
        "  <wp:comment_status>{}</wp:comment_status>".format(cdata("closed")),
        "  <wp:ping_status>{}</wp:ping_status>".format(cdata("closed")),
        f"  <wp:post_name>{cdata(slug)}</wp:post_name>",
        "  <wp:status>{}</wp:status>".format(cdata("publish")),
        "  <wp:post_parent>0</wp:post_parent>",
        "  <wp:menu_order>0</wp:menu_order>",
        f"  <wp:post_type>{cdata(post_type)}</wp:post_type>",
        "  <wp:post_password>{}</wp:post_password>".format(cdata("")),
        "  <wp:is_sticky>0</wp:is_sticky>",
    ]
    if post_type == "post":
        fields.append('  <category domain="category"><![CDATA[Uncategorized]]></category>')
    return "<item>\n" + "\n".join(fields) + "\n</item>\n"


def build_wxr(pages: list[dict]) -> str:
    base = "https://example.com"
    items: list[str] = []

    # Pages: home, about, …, project details.
    for page in pages:
        name = page["file"]
        if name.startswith("blog-") or name == "404.html":
            continue
        if name in PAGE_IDS:
            item_id, slug = PAGE_IDS[name], PAGE_MAP[name].strip("/") or "home"
            title = PAGE_TITLES[name]
        else:  # project detail page
            item_id = 110 + PROJECT_PAGES.index(name)
            slug = name[: -len(".html")]
            html_title = page["title"].split(" — ")[0]
            title = html_title
        items.append(
            wxr_item(
                item_id=item_id,
                title=title,
                link=f"{base}/{slug}/" if slug != "home" else f"{base}/",
                slug=slug,
                date=PAGE_DATE,
                content=page["main"],
                excerpt=page["excerpt"],
                post_type="page",
                base=base,
            )
        )

    # Journal index page (template page-blog.php is picked up from the slug).
    blog_slug, blog_title, blog_id = BLOG_INDEX_PAGE
    items.append(
        wxr_item(
            item_id=blog_id,
            title=blog_title,
            link=f"{base}/{blog_slug}/",
            slug=blog_slug,
            date=PAGE_DATE,
            content="",
            excerpt=BLOG_INDEX_EXCERPT,
            post_type="page",
            base=base,
        )
    )

    # Blog posts.
    for post_id, (file, slug, date) in enumerate(POSTS, start=201):
        page = next(p for p in pages if p["file"] == file)
        match = re.search(r'<h1[^>]*id="article-title"[^>]*>(.*?)</h1>', page["text"], flags=re.S)
        if not match:
            raise SystemExit(f"{file}: article title not found")
        title = unescape(match.group(1).strip())
        items.append(
            wxr_item(
                item_id=post_id,
                title=title,
                link=f"{base}/{slug}/",
                slug=slug,
                date=date,
                content=page["main"],
                excerpt=page["excerpt"],
                post_type="post",
                base=base,
            )
        )

    return (
        '<?xml version="1.0" encoding="UTF-8" ?>\n'
        '<rss version="2.0"\n'
        '  xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/"\n'
        '  xmlns:content="http://purl.org/rss/1.0/modules/content/"\n'
        '  xmlns:wfw="http://wellformedweb.org/CommentAPI/"\n'
        '  xmlns:dc="http://purl.org/dc/elements/1.1/"\n'
        '  xmlns:wp="http://wordpress.org/export/1.2/">\n'
        "<channel>\n"
        "  <title>Azim Khan — Chief Executive Officer, FocusOn Interiors</title>\n"
        f"  <link>{base}/</link>\n"
        "  <description>Executive portfolio of Azim Khan, CEO of FocusOn Interiors.</description>\n"
        "  <pubDate>Thu, 15 Jan 2026 10:00:00 +0000</pubDate>\n"
        "  <language>en-IN</language>\n"
        "  <wp:wxr_version>1.2</wp:wxr_version>\n"
        f"  <wp:base_site_url>{base}/</wp:base_site_url>\n"
        f"  <wp:base_blog_url>{base}/</wp:base_blog_url>\n"
        '  <wp:author><wp:author_id>1</wp:author_id><wp:author_login><![CDATA[admin]]></wp:author_login>'
        "<wp:author_email><![CDATA[kazim5942@gmail.com]]></wp:author_email>"
        "<wp:author_display_name><![CDATA[Azim Khan]]></wp:author_display_name>"
        "<wp:author_first_name><![CDATA[Azim]]></wp:author_first_name>"
        "<wp:author_last_name><![CDATA[Khan]]></wp:author_last_name></wp:author>\n"
        + "".join(items)
        + "</channel>\n"
        "</rss>\n"
    )


# ---------------------------------------------------------------- assets / zip

ASSET_DIRS = ["css", "js", "images", "logos", "media", "project-photos", "docs"]


def copy_assets() -> None:
    for sub in ASSET_DIRS:
        src = ROOT / "assets" / sub
        dst = THEME / "assets" / sub
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)


def make_zip() -> None:
    zip_path = PKG / "azim-portfolio.zip"
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(THEME.rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                archive.write(path, path.relative_to(PKG).as_posix())


# ---------------------------------------------------------------- validation

def validate(pages: list[dict], style_css: str, main_js: str, wxr: str) -> None:
    problems: list[str] = []

    # 1. Every asset reference points at a real theme file; page links are
    #    checked against the import file in step 6 below.
    for page in pages:
        for attr, value in ATTR_RE.findall(page["main"]):
            if value.startswith(("http:", "https:", "mailto:", "tel:", "data:", "#")):
                continue
            if not value.startswith(THEME_ASSETS):
                if value.startswith("/"):
                    continue  # root-relative page link — see step 6
                problems.append(f"{page['file']}: unexpected local reference {value}")
                continue
            rel = value[len(THEME_ASSETS):].split("#", 1)[0]
            if not (THEME / "assets" / rel).exists():
                problems.append(f"{page['file']}: missing theme asset {rel}")

    # 2. Noscript fallbacks from the original head must exist in header.php.
    header_php = read(THEME / "header.php")
    for page in pages:
        for block in noscript_styles(page["text"]):
            probe = block.strip()
            if probe not in header_php:
                problems.append(f"{page['file']}: noscript CSS missing from header.php")

    # 3. Every class used by the markup must be styled somewhere.
    css_classes: set[str] = set()
    for css_file in ("style.css", "assets/css/gallery.css", "assets/css/media-articles.css"):
        css_classes.update(re.findall(r"\.([A-Za-z][\w-]*)", read(THEME / css_file)))
    used: dict[str, set[str]] = {}
    for page in pages:
        for class_attr in re.findall(r'class="([^"]*)"', page["main"]):
            used.setdefault(page["file"], set()).update(class_attr.split())
    for name, classes in used.items():
        for cls in sorted(classes - css_classes):
            # .sp (intro spacer) has no rule in the original site either.
            if cls == "sp":
                continue
            problems.append(f"{name}: class .{cls} not styled in style.css")

    # 4. CSS conflicts: same selector, different declarations, across page blocks.
    owners: dict[str, dict[str, str]] = {}
    for match in re.finditer(r"/\* ====== (\S+\.html) ====== \*/(.*?)(?=\n/\* ====== |\Z)", style_css, flags=re.S):
        for selector, body in iter_rules(match.group(2)):
            owners.setdefault(selector, {})[match.group(1)] = body
    conflicts = {
        sel: variants for sel, variants in owners.items() if len(set(variants.values())) > 1
    }
    for sel, variants in sorted(conflicts.items()):
        problems.append(f"CSS conflict for {sel!r}: {sorted(variants)}")

    # 5. The assembled JS must still contain the original behaviour blocks.
    for probe in ["Shared behaviour", "Mobile navigation", "Scroll reveals", "Footer year",
                  "sector filters", "timeline progress", "copy-to-clipboard", "intro sequence"]:
        if probe not in main_js:
            problems.append(f"main.js lost block: {probe}")

    # 6. WXR parses and every content link resolves to an imported slug.
    import xml.etree.ElementTree as ET

    ns = {
        "wp": "http://wordpress.org/export/1.2/",
        "content": "http://purl.org/rss/1.0/modules/content/",
    }
    root = ET.fromstring(wxr)
    slugs = set()
    for item in root.findall("./channel/item"):
        slug = item.findtext("wp:post_name", namespaces=ns)
        status = item.findtext("wp:status", namespaces=ns)
        if status == "publish":
            slugs.add(slug.strip("/"))
    for page in pages:
        for _, value in ATTR_RE.findall(page["main"]):
            if value.startswith(("http:", "https:", "mailto:", "tel:", "data:", "#", THEME_ASSETS)):
                continue
            path = value.split("#", 1)[0].strip("/")
            if path and path not in slugs:
                problems.append(f"{page['file']}: content link /{path}/ not in import file")

    if problems:
        print("VALIDATION FAILED:")
        for line in problems:
            print("  -", line)
        raise SystemExit(1)
    print(f"validation OK — {len(pages)} documents, {len(slugs)} imported slugs")


# ---------------------------------------------------------------- main

def main() -> None:
    pages = collect_pages()
    style_css = build_style_css(pages)
    main_js = build_main_js(pages)
    four_oh_four = build_404(pages)
    wxr = build_wxr(pages)

    THEME.mkdir(parents=True, exist_ok=True)
    copy_assets()

    (THEME / "style.css").write_text(style_css, encoding="utf-8")
    (THEME / "assets" / "js" / "main.js").write_text(main_js, encoding="utf-8")
    (THEME / "404.php").write_text(four_oh_four, encoding="utf-8")
    (PKG / "azim-content.xml").write_text(wxr, encoding="utf-8")

    validate(pages, style_css, main_js, wxr)
    make_zip()

    zip_size = (PKG / "azim-portfolio.zip").stat().st_size
    print(f"style.css    {len(style_css):>8,} bytes")
    print(f"main.js      {len(main_js):>8,} bytes")
    print(f"content xml  {len(wxr):>8,} bytes")
    print(f"theme zip    {zip_size:>8,} bytes")


if __name__ == "__main__":
    main()
