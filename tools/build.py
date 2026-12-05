#!/usr/bin/env python3
"""Build the rm-tweaks website into ./site.

- Copies web/ (the pages) to site/.
- Copies extensions/ to site/extensions/ so pages can show and link the .qmd files.
- Creates one download zip per extension version in site/downloads/:
    <extension>-<os-version>.zip  (the .qmd files + matching LICENSE + the extension README)
  The LICENSE in each zip follows the SPDX-License-Identifier line of its .qmd files
  (texts in LICENSES/); files without one are MIT.
- Replaces {{REPO_URL}} in the pages with "repo_url" from site.json.

Standard library only. Used as the Cloudflare Pages build command:
    python3 tools/build.py      (build output directory: site)
Local preview:
    python3 tools/build.py && python3 -m http.server -d site 8000
"""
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


def main() -> int:
    config = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
    repo_url = config["repo_url"].rstrip("/")

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(WEB, OUT)
    shutil.copytree(EXT, OUT / "extensions")

    for page in OUT.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        page.write_text(text.replace("{{REPO_URL}}", repo_url), encoding="utf-8")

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
