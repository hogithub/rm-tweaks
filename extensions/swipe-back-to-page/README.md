# swipe-back-to-page

Hides the "Back to page N" bar that appears at the bottom of the screen after
following a hyperlink in a PDF. Instead, when you swipe up from the bottom to
open the page slider, a "Back to page N" button is shown just above it.

PDF のリンクで別のページに飛んだあとに出る「Back to page N」の帯を表示しないようにします。
代わりに、画面の下から上へスワイプしてページのスライドバーを出したときだけ、その上に
「Back to page N」のボタンを出します。

## How it works for you

- Works in PDFs and in standard notebooks (PDF でも標準のノートでも使えます).
- The return page is the page you were on just before the last page change
  (link, page turn, the slider, or "Back to page"). After dragging the slider,
  it is the page where the drag started.
- Pressing "Back to page" again goes back, so you can switch between two pages.
- After pressing it, the slider hides 4 seconds after the last press, as after
  dragging the slider.
- Opening another document forgets the return page.

## Install

First remove `hide-back-to-page-bar` if it is installed (see Conflicts), then
copy the file for your OS version to the tablet and start XOVI:

```sh
ssh root@10.11.99.1 'if [ -f /home/root/xovi/exthome/qt-resource-rebuilder/hideBackToPageBar.qmd ]; then rm /home/root/xovi/exthome/qt-resource-rebuilder/hideBackToPageBar.qmd; fi'
scp swipeBackToPage.qmd root@10.11.99.1:/home/root/xovi/exthome/qt-resource-rebuilder/
ssh root@10.11.99.1 xovi/start
```

Requires XOVI and qt-resource-rebuilder, with the hashtable built for your OS.

## Remove

```sh
rm /home/root/xovi/exthome/qt-resource-rebuilder/swipeBackToPage.qmd
systemctl restart xochitl
```

## Versions

| OS | File | Tested on | Date |
|---|---|---|---|
| 3.29 | `3.29/swipeBackToPage.qmd` | Paper Pro Move 3.29.1.0 | 2026-12-06 |

## Conflicts

Use only one of these, as they modify the same function:

- `hide-back-to-page-bar` (rm-tweaks; listed in `conflicts.json`, so the
  install steps on the website remove it first)
- `hide-hyperlink-back-button`

## How it works

The patch replaces the function that shows the bar with an empty function, and
adds a small item that remembers the return page and a button shown with the
page slider. It contains only hashed identifiers and no reMarkable code.

## License

GPL-3.0-only, because it is based on GPL-licensed works (see the file header
and `LICENSES/GPL-3.0-only.txt`). The rest of rm-tweaks is MIT.
Unofficial, provided without warranty; use at your own risk.
See the repository README for the full disclaimer.
