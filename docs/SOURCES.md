# Source & asset provenance

## Verified news (2026-12-16 review)
All three items are inherited from https://www1.gifu-u.ac.jp/~amsec/ .
- 2026-04-07 entrance ceremony: university post-event report https://www.gifu-u.ac.jp/news/news/2026/04/entry14-15013.html
- 2026-03-25 graduation/degree conferment ceremony: university post-event report https://www.gifu-u.ac.jp/news/news/2026/03/entry30-14977.html
- 2026-03-18 previous laboratory website renewal: original AMSEC homepage (not this redesign).

## Assets
- Original laboratory and access/equipment photographs and research figures: https://www1.gifu-u.ac.jp/~amsec/ . Filenames retained in assets/images/.
- bae.webp: user-provided formal portrait (IMG_2908.webp); supplied for site use.
- bae-mxene-electride.png: extracted from slide 3 of user's provided 研究紹介-ベ・ソンミン PowerPoint. Citation as provided in research data; verify before public release.
- gifu-university-logo.svg: original official bilingual SVG https://www.gifu-u.ac.jp/assets/images/global/logo_gifu-u.svg ; unchanged.
- Official logo guidance: https://www.gifu-u.ac.jp/about/overview/logo.html and https://www.gifu-u.ac.jp/about/overview/logo_manual_202009.pdf
- Course names: https://www.eng.gifu-u.ac.jp/faculty/e/organization.html
- Bae research profile: https://researchmap.jp/soungminbae/research_areas?lang=ja
- Sakata profile: https://researchmap.jp/ms2255
- Bae publications: https://researchmap.jp/soungminbae/published_papers
- Google Scholar: https://scholar.google.com/citations?user=RKXiXSAAAAAJ
- See ORIGINAL_NOTES.md for earlier review uncertainties. Verify links, technical claims and public asset rights before production. The source PowerPoint itself is not included; only the published-site figure is included.

## Faculty research-output links (2026-12-16)

The publications page now links equally to all three faculty profiles instead of listing Bae-selected papers. Gifu University's official faculty-output directory (https://www.gifu-u.ac.jp/about/information/teaching/results.html) links Shigeo Sasaki to https://researchmap.jp/read0010779, Masafumi Sakata to https://researchmap.jp/ms2255 and Soungmin Bae to https://researchmap.jp/soungminbae. These are the source URLs for data/publications.json. Earlier notes about the selected-paper list describe the original handover, not the current page.

## Additional faculty links (2026-12-16)

Gifu University's research activities page (https://www.gifu-u.ac.jp/research/activities/) points its researcher information link to https://www.gifu-u.ac.jp/about/information/teaching/results.html, which states that outputs are published through researchmap. No separate current university-hosted researcher-output database was identified. Keep researchmap and add accurately labeled official faculty introduction links for Sasaki (https://www.eng.gifu-u.ac.jp/denkidenshi/staff/SASAKI-Shigeo.html) and Sakata (https://www.eng.gifu-u.ac.jp/denkidenshi/staff/SAKATA-Masafumi.html). Both official pages were checked for identity. Bae's Google Scholar URL is reused unchanged from the owner-supplied faculty data: https://scholar.google.com/citations?user=RKXiXSAAAAAJ .

## Laboratory introduction update (2026-12-16)

The four Japanese paragraphs in data/home.json long were supplied verbatim by the owner in the website maintenance chat. The paired English text translates that supplied description, including first-principles calculations, materials informatics and combined experimental/computational research. Blank lines separate the four rendered paragraphs.

## Owner-supplied header artwork (2026-12-16)

The owner explicitly requested replacing the header university mark with their supplied 2.jpg (711 × 165), stored unchanged as assets/images/tokai-gifu-logo.jpg, and placing their supplied 1.png diamond anvil schematic (765 × 765, with alpha) near the laboratory identity, stored unchanged as assets/images/diamond-anvil.png. Neither image was generated, cropped or retouched. The earlier university SVG remains archived unchanged. The new source originals are user-provided; this records provenance and the requested preview use, not a claim of ownership of third-party branding.

## Faculty telephone extensions (2026-12-16)

The owner supplied the current extensions and requested publication: Shigeo Sasaki 2679, Masafumi Sakata 2676 (from recent email signatures according to the owner), and Soungmin Bae 2677 (owner's own extension). Sasaki's 058-293-2679 also appears in an older official Gifu faculty recruitment notice: https://www.eng.gifu-u.ac.jp/denkidenshi-jyouhou/77796a871480b79625cb07fb44ab1407.pdf . That notice has a 2017 deadline, so it corroborates the number historically; it is not a fresh directory. No public-web corroboration was found for Sakata 2676. Publish the supplied values as extensions only; do not infer complete external telephone numbers.

## Publications removal and postal correction (2026-12-21)

The owner explicitly requested deletion of the entire publications page (JP/EN) and correction of the postal code to 501-1193. This supersedes the earlier publications-page notes. Faculty page links remain unchanged. Postal-code source: https://www.gifu-u.ac.jp/contact/ . The former 801-1193 in the handover was incorrect; access content and shared footers now use 501-1193.

## Annotated corrections implemented (2026-12-21)

- Owner's annotated homepage-correction images (now in the workspace's 261221 correction folder) supply the group name 凝縮電子物性講座, two news items, laboratory-room correction E623 → 616, telephone-row removal, and header presentation. English group wording is a descriptive translation.
- The new appointment date 2026-12-01 and conference participation were supplied by the owner. https://highpressure.jp/new/67forum/ independently confirms the event title and dates (18–20 November 2026), not laboratory attendance. The university directory corroborates Bae's affiliation, not appointment date. Each new news record distinguishes this in editorial_source.
- Personal Homepage uses https://soungmin-bae.github.io/ at the owner's explicit request after being told it returned 404. The owner intends to build that site later; keep the URL as requested and do not describe it as a functioning site.
- New diamond logo: owner-supplied logo.png, moved from Desktop to the workspace's 261221 correction folder, copied byte-for-byte to assets/images/diamond-anvil-20261221.png (542 × 526). No research diagram was generated or retouched. CSS centers it without the previous pixel translation.
- Official campus basemap: https://www.gifu-u.ac.jp/campus_map/campus_map_202401_2.png, linked by https://www.gifu-u.ac.jp/campus_map/ and the Facilities Division's campus-map page. Downloaded unchanged to assets/images/gifu-campus-official.png. Source map date is retained in the original URL; the current official page still links this image.
- Building identification cross-check: https://www.eng.gifu-u.ac.jp/file/r7oc_pamphlet.pdf, PDF page 26 (printed p.24, building plan) and PDF page 28 (printed p.26, fourth-floor plan). A and E labels were visually checked; campus markers identify wings/buildings approximately, not a surveyed room coordinate.
- New map presentation is HTML/inline SVG over the unchanged official image, configured in data/campus_map.json. It includes an engineering-area view, labeled A/E markers and faculty/lab detail cards, plus an expandable full-campus original. Bae's E408 office is explicitly labeled fourth floor, separately from the sixth-floor E labs. Office and room information is owner-confirmed. Earlier handover maps and notes remain archival only; they are no longer displayed.

## Full-campus callout revision (2026-12-21)

The owner rejected the cropped-map / separate-card layout and requested the original map's visual convention. The full unchanged official campus image is now shown with white rounded callouts, red arrows/circles for faculty offices and blue arrows/circles for E-building laboratories. Bae's callout explicitly states Building E, 4th floor, Room 408. The callout coordinates and bilingual text are maintained in data/campus_map.json. They mark the building wing, not a surveyed indoor room location. build.py produces self-contained SVG copies (original PNG embedded unchanged) for zooming and saving in dist/assets/maps/. Earlier cropped-map layout notes are superseded.
