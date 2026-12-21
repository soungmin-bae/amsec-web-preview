# AMSEC — 岐阜大学 佐々木・坂田・ベ研究室

Maintenance-ready handover of the reviewed bilingual static website (2026-12-16).
This package includes all the website source code, exact image assets, and a fully built copy of the 10 Japanese/English pages. The refactoring was checked against the reviewed site with byte-identical HTML/CSS/JS/image outputs (excluding the new .nojekyll file). This is a public review preview hosted on GitHub Pages; it has not been deployed to the university server.

## Local preview (Python 3.9+; standard library only)

    python build.py
    python validate.py
    python -m http.server 8000 --directory dist

Open http://localhost:8000/ . The Japanese pages are in the root; English pages are in en/. The existing dist/ is immediately deployable without rebuilding.

## Edit content

| File | Purpose |
| --- | --- |
| data/news.json | Verified news dates, titles in both languages, source URLs; sorted newest first |
| data/faculty.json | Faculty names, positions, descriptions, portraits, links |
| data/research.json | Research overview, topic text, home cards, image filenames and captions |
| data/equipment.json | Equipment descriptions, image filenames, full-size photos, captions |
| data/home.json | Home-page introduction |
| data/site.json | Lab names, site affiliation and navigation labels |
| data/access.json | Address, office and laboratory information |
| data/campus_map.json | Official map source, building markers and paired office/lab labels |
| assets/style.css | Shared visual design and responsive header |
| assets/app.js | Mobile navigation |
| assets/images/ | Original photographs, figures and official logo |
| build.py | Shared static HTML renderer |
| dist/ | Generated public website (do not directly edit) |

Each bilingual object contains "ja" and "en". The equipment and access data currently contain limited trusted HTML for formatting; do not insert untrusted markup. News uses ISO YYYY-MM-DD dates and a source field (source retained for editorial verification; not displayed by the existing design).
Image paths reference assets/images; add original assets there and set the corresponding filename. Adding topics is supported, but check corresponding detail/anchor logic and update renderer/tests as needed. There are five pages per language. Page metadata is in data/site.json and renderers are mapped by slug in build.py; adding a page requires both. Builds remove stale generated HTML for retired pages.
Run the build from any directory; files are resolved relative to build.py. Rebuild and validate after every edit. For a truly clean build remove only the generated dist/ directory first (assets are copied from assets/).

## Handover

- AGENTS.md — coding-agent rules
- HANDOVER.md — Korean handover and copy-paste Codex prompt
- docs/ORIGINAL_NOTES.md — source provenance and unresolved publication checks
- docs/SOURCES.md — confirmed news and image/branding provenance
- docs/github-pages-workflow.example.yml — optional standalone manual deployment workflow (only use after reviewing the existing repository's configuration and receiving public-preview approval)
- .github/workflows/deploy.yml — active build, validation and GitHub Pages deployment workflow

Do not overwrite the owner's existing preview or publish without consent.

## 공개 미리보기와 배포

- 사이트: https://soungmin-bae.github.io/amsec-web-preview/
- 소스: https://github.com/soungmin-bae/amsec-web-preview
- 일본어는 루트, 영어는 `en/`에 있다. 사이트와 저장소는 누구나 열람할 수 있다.
- 기존 MACER 사이트와 대학 홈페이지는 이 저장소의 배포 대상이 아니다.

Python 3.11로 `python build.py`와 `python validate.py`를 실행하고, 로컬에서 화면을 확인한다.
`data/`의 일본어·영어를 함께 수정하고 출처를 기록한다. 생성된 `dist/`를 직접 수정하지 않는다.
소스와 다시 생성한 `dist/`를 함께 커밋한다. `main`에 push하면 Actions의 Deploy AMSEC preview가
빌드·검증 후 `dist/`만 배포한다. pull request에서는 검증만 하고 배포하지 않는다.
Actions → Deploy AMSEC preview → Run workflow로 수동 배포할 수도 있다.
최초 배포는 수동 실행으로 수행한다. Pages 설정은 GitHub Actions 방식을 사용한다.
검증 또는 커밋된 dist/와 재빌드 결과 비교가 실패하면 배포하지 않는다.

내용 변경 후에는 양 언어의 5개 페이지, 언어 전환, 모바일 메뉴, 이미지와 링크를 확인한다.
잘못 배포한 경우 해당 변경 커밋을 revert하고 재배포한다. `main` 갱신은 공개 미리보기를 갱신하므로
검토가 필요한 변경은 브랜치와 pull request로 먼저 검토한다.

## 학교 서버 이전

교원 검토와 별도 학교 서버 배포 승인을 받은 뒤, 승인된 커밋을 기록하고 빌드·검증한다.
기존 학교 홈페이지를 백업한 다음 `dist/`의 **내용**만 서버 담당자에게 전달한다.
소스, 인계 문서, Git 이력은 웹 공개 폴더에 복사하지 않는다.
상대 경로를 유지하므로 학교의 루트 또는 지정 하위 폴더에서도 같은 파일을 사용할 수 있다.
이전 후 일본어·영어 페이지, 이미지와 내부 링크를 실제 학교 주소에서 다시 확인한다.
이후에도 이 저장소의 원본으로 수정·검증하고 승인된 결과물을 학교에 전달한다.

## 검토 상태와 자료 권리

미확인 교원 표기·호실, 번역, 연구실 전체 논문 목록, 장비 사양 및 최종 공개 시 로고·이미지
사용 검토 사항은 `HANDOVER.md`와 `docs/ORIGINAL_NOTES.md`에 보존한다. 추측으로 보완하지 않는다.
원본 출처는 `docs/SOURCES.md`를 따른다. 이번 공개 미리보기 승인은 학교 공식 홈페이지의 최종 승인을 뜻하지 않는다.
이 저장소에는 일괄 MIT 라이선스를 부여하지 않는다. 대학 로고, 사진, 연구 그림 및 제3자 자료의
권리는 각 권리자에게 있으며 원래 출처를 유지한다. 비공개 자료나 인증 정보를 추가하지 않는다.

## 연구업적 페이지 삭제 (2026-12-21)

사용자 요청으로 연구업적 페이지 전체와 메뉴 항목을 일본어·영어 모두 삭제했다.
교원 소개에 있는 researchmap·ORCID·Google Scholar 링크는 유지한다.
우편번호는 공식 안내에 맞게 접근 안내와 모든 페이지 하단에서 501-1193을 사용한다.

## 2026-12-21 검토 수정

헤더의 강좌명과 새 로고, 공지 2건, Personal Homepage 링크, 전화번호 삭제 및 실험실 616호를 반영했다.
Personal Homepage는 사용자가 추후 만들 예정인 주소로, 현재 404임을 안내한 뒤 사용자 지시대로 연결했다.
지도는 공식 캠퍼스 전체 이미지에 기존과 같은 빨강·파랑 말풍선, 화살표와 원을 겹쳐 표시한다. `data/campus_map.json`에서
말풍선 좌표와 양 언어 문구를 관리하며, E408 교원실(4층)과 E동 실험실(6층)을 구분한다.
빌드 시 원본 이미지를 내장한 확대용 SVG도 `dist/assets/maps/`에 생성한다. 지도 클릭 시 확대 안내도를 연다.
공식 원본과 공학부 배치도 출처는 `docs/SOURCES.md`에 기록했다. 과거 map.png/map_thumb.png는 보관만 하며 페이지에서는 사용하지 않는다.
