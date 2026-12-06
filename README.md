

# rm-tweaks

Small mods that fit your reMarkable tablet to the way you work.
reMarkable タブレットを、自分の使い方に合わせて少しだけ改造する拡張集です。

rm-tweaks is a collection of [XOVI](https://github.com/asivery/xovi) extensions
(`.qmd` files for qt-resource-rebuilder). A reboot always returns the tablet to stock.

**Website / 解説ページ:** https://rm-tweaks.com/ (English: https://rm-tweaks.com/en/ ・ 日本語: https://rm-tweaks.com/ja/)

> **Unofficial and provided without warranty. Use entirely at your own risk.**
> 非公式・無保証です。すべて自己責任で使用してください。
> See the [Disclaimer](#disclaimer--免責事項) below.

## Tweaks

| Tweak | What it does | OS | Tested on |
|---|---|---|---|
| [hide-back-to-page-bar](extensions/hide-back-to-page-bar/) | Hides the "Back to page N" bar shown after following a PDF link | 3.29 | Paper Pro Move 3.29.1.0 |
| [swipe-back-to-page](extensions/swipe-back-to-page/) | Hides that bar, and shows "Back to page N" above the page slider when you swipe up from the bottom, together with a Page overview button, in PDFs and standard notebooks (use either this or hide-back-to-page-bar) | 3.29 | Paper Pro Move 3.29.1.0 |

## PDF templates

| Template | What it is | Made for | License |
|---|---|---|---|
| [IndexNotebook60](https://rm-tweaks.com/en/templates/index-notebook-60/) | An index that links to 60 long grid notebooks | Paper Pro Move | CC BY-NC 4.0 |

PDF templates need no XOVI. Send the PDF to the tablet like any other PDF.

## Install

1. Set up XOVI and qt-resource-rebuilder (once), using the setup page for your
   OS version: https://rm-tweaks.com/en/setup/ (English) / https://rm-tweaks.com/ja/setup/ (Japanese)
2. Copy the tweak's `.qmd` file for your OS version to
   `/home/root/xovi/exthome/qt-resource-rebuilder/` (first remove any tweak
   listed under Conflicts in the tweak's README)
3. Run `xovi/start`

Paper Pro and Paper Pro Move require developer mode, and enabling it
factory-resets the device.

## Repository layout

```
extensions/<tweak>/<os-version>/*.qmd   the tweak files (source of truth)
extensions/<tweak>/README.md            per-tweak notes
extensions/<tweak>/conflicts.json       rm-tweaks tweaks that cannot be used together with it
                                        (the install steps on the website remove them first)
web/index.html                          entry page: sends visitors to /ja/ or /en/ by browser language
web/ja/, web/en/                        Japanese and English pages (same layout under each)
web/{ja,en}/setup/<os-version>/         setup page for one OS version
web/{ja,en}/<tweak>/<os-version>/       tweak page for one OS version
web/{ja,en}/templates/<template>/       PDF template page
web/files/<template>/                   the template PDF and its preview images
web/_redirects                          Cloudflare Pages redirects (old Japanese addresses to /ja/)
tools/build.py                          builds the website into site/
site.json                               repository URL used by the website
LICENSE, LICENSES/                      MIT, plus full texts of other licenses used
```

Build and preview the website locally:

```sh
python3 tools/build.py
python3 -m http.server -d site 8000
```

## Reporting problems

Open an issue with your device model, OS version, what happened, and the output of:

```sh
journalctl -u xochitl -n 300 --no-pager | grep -i -E "qt-resource|qmldiff"
```

Support for future OS versions is not guaranteed.

## Disclaimer / 免責事項

THE FILES AND INSTRUCTIONS IN THIS REPOSITORY ARE PROVIDED "AS IS", WITHOUT
WARRANTY OF ANY KIND. USE THEM ENTIRELY AT YOUR OWN RISK. The authors and
contributors of rm-tweaks accept no liability and will provide no compensation
for any direct or indirect loss or damage arising from their use, including data
loss, a damaged or unbootable device, or loss of manufacturer warranty coverage.
rm-tweaks is unofficial and not affiliated with, endorsed by, or supported by
reMarkable. By using these files you agree to this disclaimer. See also the
warranty disclaimers in each file's license (LICENSE, LICENSES/).

本リポジトリのファイルと手順は無保証・現状のまま提供します。すべて自己責任で使用して
ください。利用によって生じたいかなる損害（データの消失、端末の故障・起動不能、メーカー
保証の対象外となることなどを含む）についても、rm-tweaks の作者および関係者は一切責任を
負わず、補償も行いません。reMarkable 社とは関係のない非公式のものです。使用した時点で、
本免責事項に同意したものとみなします。

reMarkable is a trademark of reMarkable AS.

## License

MIT, see [LICENSE](LICENSE), except for files that state a different license in
an `SPDX-License-Identifier` line. The full texts are in [LICENSES/](LICENSES/).

| Path | License |
|---|---|
| everything else | MIT |
| `extensions/hide-back-to-page-bar/` | GPL-3.0-only (based on a GPL-licensed work) |
| `extensions/swipe-back-to-page/` | GPL-3.0-only (based on GPL-licensed works) |
| `web/files/` (PDF templates and their previews) | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (the design; embedded fonts follow their own authors' terms) |

## Credits

- Runs on [XOVI](https://github.com/asivery/xovi) and
  [qt-resource-rebuilder](https://github.com/asivery/rm-xovi-extensions) by asivery.
- Credits for works that individual tweaks are based on are given in the header
  of each `.qmd` file.
