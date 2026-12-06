# Changelog

Newest first. One entry per change to a tweak or to supported OS versions.

## 2026-12-06

- **swipe-back-to-page**: adds a scroll-to-top button (an up arrow) above the
  page slider, just left of the "Page overview" button. It appears only when
  you are not at the top of the page, and takes you to the top in one step.
  Tested on reMarkable Paper Pro Move, OS 3.29.1.0.
- **swipe-back-to-page**: adds a "Page overview" button (the same icon as in
  the "..." menu) above the page slider, every time you swipe up: just left of
  "Back to page", or at the right end when there is no return page. It opens
  the page overview and closes the slider.
  Tested on reMarkable Paper Pro Move, OS 3.29.1.0.
- **swipe-back-to-page**: first release for OS 3.29. Hides the "Back to page N"
  bar after following a PDF link, and shows a "Back to page N" button above the
  page slider when you swipe up from the bottom, in PDFs and in standard
  notebooks. Pressing it switches between two pages; the slider then hides
  4 seconds after the last press.
  Tested on reMarkable Paper Pro Move, OS 3.29.1.0. GPL-3.0-only.
- **hide-back-to-page-bar** and **swipe-back-to-page** cannot be used together.
  Each tweak page now has an install step that removes the other one if it is
  installed (generated from `extensions/<tweak>/conflicts.json`).

## 2026-12-05

- License: MIT for the repository. `hide-back-to-page-bar` is GPL-3.0-only
  because it is based on a GPL-licensed work. Full texts are in `LICENSES/`.

- **hide-back-to-page-bar**: first release for OS 3.29.
  Tested on reMarkable Paper Pro Move, OS 3.29.1.0.
- Website: home, setup and tweak pages in Japanese and English. Setup and
  tweak pages are split by OS version (`/setup/3.29/`, `/hide-back-to-page-bar/3.29/`),
  each listing the combination we installed and tested.
- Setup (OS 3.29): tripletap (start XOVI by pressing the power button three
  times) is now listed as tested — Paper Pro Move, OS 3.29.1.0, tripletap 1.1.1-r1.
- **IndexNotebook60**: first PDF template (made for Paper Pro Move), with a
  page in Japanese and English at `/ja/templates/index-notebook-60/` and
  `/en/templates/index-notebook-60/`. Licensed under CC BY-NC 4.0.
- Website: Japanese pages moved from `/` to `/ja/`. The top address `/` now
  sends visitors to `/ja/` (browser language Japanese) or `/en/` (any other
  language), and remembers a language picked with the language links. Old
  Japanese addresses redirect to `/ja/`.
