# Initial public preview verification — 2026-12-16

Preview: https://soungmin-bae.github.io/amsec-web-preview/
Initial site commit: b7c64f2
Initial manual Actions run: https://github.com/soungmin-bae/amsec-web-preview/actions/runs/49761139627 (success)

- Python build and validation passed: 12 bilingual pages, 224 internal references, 22 identical source/deployed assets.
- All 35 files in dist/ are byte-identical to the supplied ZIP's dist/.
- All 35 publicly served files returned HTTP 200 and matched local dist/ byte for byte.
- Headless Google Chrome checked all 12 pages at 1440px, 320px and 390px: 36 page/viewport combinations.
- No horizontal overflow, broken images or JavaScript page errors were found.
- Each page's JP/EN switch reached the same page in the other language.
- At both mobile widths, Enter opened and closed the focused menu button with correct aria-expanded and navigation visibility.
- Japanese and English home screenshots were captured at all three widths; desktop and 320px Japanese views were visually reviewed.
- Existing MACER main remained e93d6e9d54f6e8474a9e10d882f3abc835e72ad3; no MACER or university files were changed.

This verifies deployment and preservation, not final faculty approval of the text, translations, office information or image/branding rights. Outstanding editorial checks remain in HANDOVER.md and ORIGINAL_NOTES.md. No university-server deployment has been performed.
