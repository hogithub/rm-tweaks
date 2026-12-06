#!/usr/bin/env python3
"""Build the rm-tweaks website into ./site.

- Copies web/ (the pages) to site/.
- Copies extensions/ to site/extensions/ so pages can show and link the .qmd files.
- Creates one download zip per extension version in site/downloads/:
    <extension>-<os-version>.zip  (the .qmd files + matching LICENSE + the extension README)
  The LICENSE in each zip follows the SPDX-License-Identifier line of its .qmd files
  (texts in LICENSES/); files without one are MIT.
- Replaces {{REPO_URL}} in the pages with "repo_url" from site.json.
- Replaces {{REMOVE_CONFLICTS:<extension>}} in the pages with commands that
  remove the files of the rm-tweaks extensions that cannot be used together with
  <extension> (listed in extensions/<extension>/conflicts.json), if present.
  The lists must name each other both ways, and the version pages of an
  extension with conflicts must contain the placeholder; otherwise the build stops.
- Adds THEME_HEAD just before </head> of every page, so a light/dark choice saved
  by the button in assets/site.js applies before the page is drawn (no flash).
- Adds "?v=<hash of the file>" to the links to /assets/style.css and
  /assets/site.js, so a browser that cached an older copy loads the new one as
  soon as the file changes. The build stops if a page links them in another way.

Standard library only. Used as the Cloudflare Pages build command:
    python3 tools/build.py      (build output directory: site)
Local preview:
    python3 tools/build.py && python3 -m http.server -d site 8000
"""
import hashlib
import html
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
EXT = ROOT / "extensions"
OUT = ROOT / "site"
LICENSES = ROOT / "LICENSES"
SPDX = re.compile(r"SPDX-License-Identifier:\s*([A-Za-z0-9.+-]+)")


def license_of(qmd: Path) -> str:
    """Return the SPDX id declared in a file, or MIT when none is declared."""
    m = SPDX.search(qmd.read_text(encoding="utf-8"))
    return m.group(1) if m else "MIT"


# Where qt-resource-rebuilder reads .qmd files on the tablet.
QRR_DIR = "/home/root/xovi/exthome/qt-resource-rebuilder"
CONFLICTS_PLACEHOLDER = re.compile(r"\{\{REMOVE_CONFLICTS:([a-z0-9-]+)\}\}")
# Light/dark choice saved by the button in assets/site.js (same key there).
# With no saved choice, the page follows the device setting (style.css).
THEME_HEAD = ("<script>try{var t=localStorage.getItem('rm-tweaks-theme');"
              "if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}"
              "catch(e){}</script>\n")


ASSETS = ("style.css", "site.js")


def versioned_assets() -> dict:
    """Map each asset link as written in the pages to the same link with a
    version mark taken from the file's contents."""
    links = {}
    for name in ASSETS:
        digest = hashlib.sha256((WEB / "assets" / name).read_bytes()).hexdigest()[:10]
        links[f"/assets/{name}\""] = f"/assets/{name}?v={digest}\""
    return links


def add_asset_versions(text: str, page: Path, links: dict) -> str:
    """Add the version marks. Stop if an asset is linked in a form we do not
    rewrite (for example already with a query), so no page keeps a stale link."""
    for plain, versioned in links.items():
        text = text.replace(plain, versioned)
    for name in ASSETS:
        for m in re.finditer(r"/assets/" + re.escape(name) + r"[^\"]*\"", text):
            if "?v=" not in m.group(0):
                raise SystemExit(f"{page.relative_to(OUT)}: unexpected link {m.group(0)}")
    return text


def extension_names() -> list:
    return sorted(p.name for p in EXT.iterdir() if p.is_dir())


def conflicts_of(name: str) -> list:
    """Extensions of ours that cannot be used together with `name`."""
    path = EXT / name / "conflicts.json"
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return list(data.get("extensions", []))


def check_conflicts() -> None:
    """Stop the build if a conflict list names an unknown extension, is not
    mirrored by the other extension, or a version page lacks the placeholder."""
    names = extension_names()
    for name in names:
        others = conflicts_of(name)
        for other in others:
            if other not in names:
                raise SystemExit(f"{name}/conflicts.json: unknown extension {other}")
            if other == name:
                raise SystemExit(f"{name}/conflicts.json: lists itself")
            if name not in conflicts_of(other):
                raise SystemExit(f"{name}/conflicts.json lists {other}, but {other}/conflicts.json does not list {name}")
        if not others:
            continue
        mark = "{{REMOVE_CONFLICTS:" + name + "}}"
        for ver_dir in sorted(p for p in (EXT / name).iterdir() if p.is_dir()):
            for lang in ("ja", "en"):
                page = WEB / lang / name / ver_dir.name / "index.html"
                if page.exists() and mark not in page.read_text(encoding="utf-8"):
                    raise SystemExit(f"{page.relative_to(ROOT)}: missing {mark}")


def remove_conflicts_command(name: str) -> str:
    """Shell lines that remove the .qmd files of the extensions that conflict
    with `name`, only when they are present (no error when they are not)."""
    lines = []
    for other in conflicts_of(name):
        files = sorted({q.name for q in (EXT / other).glob("*/*.qmd")})
        if not files:
            raise SystemExit(f"{other}: no .qmd files to remove")
        for f in files:
            path = f"{QRR_DIR}/{f}"
            lines.append(f"if [ -f {path} ]; then rm {path}; fi")
    if not lines:
        raise SystemExit(f"{{{{REMOVE_CONFLICTS:{name}}}}} used, but {name} has no conflicts.json entries")
    return "\n".join(lines)


def main() -> int:
    config = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
    repo_url = config["repo_url"].rstrip("/")
    check_conflicts()

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(WEB, OUT)
    shutil.copytree(EXT, OUT / "extensions")

    asset_links = versioned_assets()
    for page in OUT.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        text = add_asset_versions(text, page, asset_links)
        text = text.replace("{{REPO_URL}}", repo_url)
        text = CONFLICTS_PLACEHOLDER.sub(
            lambda m: html.escape(remove_conflicts_command(m.group(1))), text)
        if "</head>" not in text:
            raise SystemExit(f"{page.relative_to(OUT)}: no </head> to add the theme script to")
        text = text.replace("</head>", THEME_HEAD + "</head>", 1)
        page.write_text(text, encoding="utf-8")

    downloads = OUT / "downloads"
    downloads.mkdir()
    count = 0
    for ext_dir in sorted(p for p in EXT.iterdir() if p.is_dir()):
        readme = ext_dir / "README.md"
        for ver_dir in sorted(p for p in ext_dir.iterdir() if p.is_dir()):
            qmds = sorted(ver_dir.glob("*.qmd"))
            if not qmds:
                continue
            name = f"{ext_dir.name}-{ver_dir.name}"
            with zipfile.ZipFile(downloads / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
                for q in qmds:
                    z.write(q, f"{name}/{q.name}")
                ids = sorted({license_of(q) for q in qmds})
                for spdx in ids:
                    text = LICENSES / f"{spdx}.txt"
                    if not text.exists():
                        raise SystemExit(f"{name}: no license text {text.relative_to(ROOT)}")
                    target = "LICENSE" if len(ids) == 1 else f"LICENSE-{spdx}"
                    z.write(text, f"{name}/{target}")
                if readme.exists():
                    z.write(readme, f"{name}/README.md")
            count += 1

    print(f"Built {OUT.relative_to(ROOT)}/ with {count} download(s).")
    if "OWNER" in repo_url:
        print("Note: set repo_url in site.json to your GitHub repository.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
