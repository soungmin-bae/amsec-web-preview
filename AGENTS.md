# AMSEC laboratory website — instructions for coding agents

## Scope and deployment
- This is the Gifu University Sasaki–Sakata–Bae Laboratory website, initially a private review draft. Preserve the approved layout and the orange/white/charcoal visual identity.
- The owner approved a dedicated public repository and public review preview on 2026-12-16: https://github.com/soungmin-bae/amsec-web-preview and https://soungmin-bae.github.io/amsec-web-preview/ . Sources and generated files are public. Keep the unrelated MACER repository/site unchanged. Do not change repository visibility or university production files without explicit authorization.
- The deployable directory is dist/. Build with Python 3. Nothing requires a Node package, external API, or database.
- Edit data/ for content, assets/ for styling and images, and build.py for templates. Never hand-edit dist/. Rebuild and run python validate.py before committing. Commit sources and rebuilt dist together if appropriate to the target repo.
- Preserve relative href/src paths so the website works both at a domain root and at any nested GitHub Pages path.
- Do not put private credentials, lecture presentations, unpublished data, student information or server access details in a public repository.
- Public GitHub preview hosting is approved. University production hosting still requires separate explicit approval. Future main pushes automatically update the preview after validation.

## Content and sources
- No fabricated events, publications, awards, names, affiliations, technical specifications, figures or photographs. Use primary sources and record links/provenance. For news require a date, Japanese and English titles, and an actual source in data/news.json.
- Use official site https://www1.gifu-u.ac.jp/~amsec/ and the verified source notes in docs/. Preserve original equipment images and descriptions. The new electride figure came from the author's own research introduction presentation, not an unrelated paper. Do not replace it with generated imagery. No artificial experimental/academic images.
- The owner requested the supplied Tokai National Higher Education and Research System / Gifu University JPG logo and the updated diamond-anvil-20261221.png in the header (2026-12-21). Preserve both images unchanged and their aspect ratios. Keep the previous bilingual university SVG archived unchanged. Keep lab identity text separate and retain a white background and spacing.
- Keep Japanese and English versions paired; name format in Japanese is kanji + katakana for Bae, English name only in English. Faculty section is 教員 / Faculty Members; avoid a special career history or keyword section for Bae alone.
- Preserve faculty-page link labels and Google Scholar. On 2026-12-21 the owner requested removal of the entire publications page and its navigation item in both languages. Do not restore this page or add individual publication lists unless requested.
- Maintain scientific nuance and exact references; do not rewrite the research into marketing copy or invent application examples.
- Review outstanding pre-publication issues in docs/ORIGINAL_NOTES.md before final release.
- Maintain keyboard access, menu behavior, alt text, readable contrast, and responsive JP/EN display. Test desktop and 320/390px phone-sized viewport.
- If adding/reordering research topics or new pages, update anchor behavior and template loops/tests; do not break existing page links.

## Standard workflow
1. Inspect relevant data and sources.
2. Edit both languages together; note sources for changed content.
3. Run python build.py && python validate.py.
4. Review the actual website locally (python -m http.server 8000 --directory dist).
5. Summarize changes and limitations; preview before production.
