# hide-back-to-page-bar

Hides the "Back to page N" bar that appears at the bottom of the screen after
following a hyperlink in a PDF.

PDF のリンクで別のページに飛んだあとに出る「Back to page N」の帯を表示しないようにします。

## Install

Copy the file for your OS version to the tablet, then start XOVI:

```sh
scp hideBackToPageBar.qmd root@10.11.99.1:/home/root/xovi/exthome/qt-resource-rebuilder/
ssh root@10.11.99.1 xovi/start
```

Requires XOVI and qt-resource-rebuilder, with the hashtable built for your OS.

## Remove

```sh
rm /home/root/xovi/exthome/qt-resource-rebuilder/hideBackToPageBar.qmd
systemctl restart xochitl
```

## Versions

| OS | File | Tested on | Date |
|---|---|---|---|
| 3.29 | `3.29/hideBackToPageBar.qmd` | Paper Pro Move 3.29.1.0 | 2026-12-05 |

## Conflicts

Do not use together with `hide-hyperlink-back-button`, which modifies the same
function.

## How it works

The patch replaces the function that shows the bar with an empty function.
It contains only hashed identifiers and no reMarkable code.

## License

GPL-3.0-only, because it is based on a GPL-licensed work (see the file header
and `LICENSES/GPL-3.0-only.txt`). The rest of rm-tweaks is MIT.
Unofficial, provided without warranty; use at your own risk.
See the repository README for the full disclaimer.
