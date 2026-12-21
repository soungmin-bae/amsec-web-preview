# Codex 인계 문서 — AMSEC 연구실 홈페이지

## 목적
기후대 기존 AMSEC 연구실 홈페이지를 현대화한 일본어·영어 웹사이트이다. 기존 주황색, 실제 연구/실험장치 사진, 대학 공식 일본어·영어 병기 로고를 보존한다. 연구실 이름은 佐々木・坂田・ベ研究室 / Sasaki–Sakata–Bae Laboratory이다. 기존 검토용 사이트: https://amsec-gifu-redesign-2026.researcher-2869.chatgpt.site

## 현재 운영 결정 (2026-12-16)

사용자가 별도 공개 저장소 `soungmin-bae/amsec-web-preview`와 공개 미리보기에 동의했다.
- 미리보기: https://soungmin-bae.github.io/amsec-web-preview/
- 소스와 생성된 dist/를 함께 Git으로 관리한다.
- GitHub Actions가 빌드·검증 후 dist/만 Pages로 배포한다. 최초 수동 배포 후 main 변경으로 자동 갱신한다.
- MACER 저장소와 대학 서버는 수정하지 않는다. 대학 서버 배포에는 별도 승인이 필요하다.
- 아래 요청문과 배치 가이드는 최초 인계 당시의 기록이다. MACER 하위 경로 제안은 채택하지 않았다.

## Codex에게 전달할 요청문 (인계 당시 기록)
아래를 ZIP과 함께 전달한다.

> 첨부한 AMSEC 홈페이지 인계 ZIP을 풀고 AGENTS.md, README.md, HANDOVER.md 및 docs/를 먼저 읽어. 기존 내용, 디자인, 이미지, 일본어·영어 버전을 유지하고 python build.py와 python validate.py로 빌드와 검증을 수행해.
>
> 내 기존 GitHub Pages 미리보기는 https://soungmin-bae.github.io/macer-web-preview/web/design/ 이다. 먼저 soungmin-bae/macer-web-preview 저장소 및 기존 Pages 배포 구조를 검사해. 기존 디자인에는 손대지 말고 별도 경로(예: web/amsec/)에 AMSEC 임시 홈페이지를 올리는 계획을 작성해. 실제 소스는 적절한 별도 폴더에 보존하고, 배포 대상에는 dist/의 내용만 배치해. 기존 배포 workflow와 충돌하지 않게 하고 JP/EN 전환, 메뉴, 모든 이미지와 상대 경로를 검사해. 공개 범위 및 배포 경로를 나와 확인한 다음 배포해. 대학 공식 서버에 직접 배포하지 마.
>
> 앞으로 새 공지, 논문, 교원 정보, 연구 내용은 data/의 JSON을 양 언어로 수정하고 확인된 출처를 기록해. 가짜 연구 그림과 실험장치 사진, 가짜 이벤트는 절대 생성하지 마. 최신 미리보기 주소와 변경 내역, 확인이 남은 항목을 알려줘.

## GitHub Pages 배치
현재 GitHub repo의 실제 파일 및 Actions 설정은 여기서 검사하지 않았다. 아래는 가이드로 경로는 실제 구성에 맞춰 조정한다.
- 기존 preview 주소를 보존한다.
- Pages가 저장소의 root 또는 docs/를 쓰는지, GitHub Actions artifact를 쓰는지 먼저 확인한다.
- 기존 공개 루트 아래 web/amsec/ 폴더에 dist/ **내용**을 배치하면 예상 URL은 https://soungmin-bae.github.io/macer-web-preview/web/amsec/ 이다. 이 URL은 제안이며 아직 존재 여부를 검증하지 않았다.
- 기존 workflow가 있다면 그 workflow에 별도 AMSEC build/복사만 통합한다. 기존 Pages 설정을 덮어쓰지 않는다.
- 소스 repo가 별도라면 docs/github-pages-workflow.example.yml을 참고하여 수동 배포를 구성할 수 있다. 공개 허락 전에는 실행하지 않는다.
- 최종 대학 서버 운영 전에는 대학 내부 지침과 허가를 확인하고, 기존 홈페이지 전체 HTML/CSS/이미지를 백업한 다음 dist/의 내용만 서버 담당자에게 전달한다.

## 일상 유지보수
1. 공지: data/news.json에 날짜, ja/en 제목, 공식 출처를 추가한다.
2. 교원: data/faculty.json에서 동일한 형식으로 수정한다.
3. 연구업적: 2026-12-21 사용자 요청으로 별도 페이지와 메뉴를 전체 삭제했다. 기존 자료는 Git 이력에 보존한다.
4. 연구/장비: data/research.json, data/equipment.json과 실제 원본 이미지 assets/images/를 수정한다.
5. python build.py && python validate.py 실행 후 로컬/미리보기에서 확인한다.
6. GitHub commit 및 승인 후 해당 preview 갱신. 대학 서버 배포는 별도의 승인과 검토 후 진행한다.

## 확인이 필요한 사항
- 연구실의 공식 개명 표기, 교원 성명 영문 표기, 새 助教의 실제 연구실 호실.
- 일본어 연구 문장과 영어 번역 검토.
- 별도 연구업적 페이지는 사용자 요청으로 삭제했다. 교원 소개의 외부 링크는 유지한다.
- 대학 공식 로고의 운영 사이트 적용과 연구자료·사진의 외부 공개 권한을 확인할 것.
- 기존 대학 사이트의 완전한 HTML/CSS 백업은 아직 확보하지 않았다.
- 기존 SmartLab X선 파장 사양에 불일치가 있어 해당 정보는 생략했다. 확인 후 추가.
- 2026.03.18 공지는 이전 연구실 사이트의 실제 과거 개편 기록을 승계한 것. 이번 개편이 완료·승인되었다고 오해하지 않도록 새 개편 공지는 실제 공개 시점에 추가한다.

## 2026-12-21 추가 반영 사항

소유자 확인에 따라 裵 교원실은 공학부 E동 4층 408호로 표시했다. E동 실험실 마지막 호실은 616호이며,
전화번호 행은 공개 페이지에서 삭제했다. 지도는 공식 캠퍼스 원본과 A/E 표식으로 새로 구성했다.
이 기록은 위의 초기 인계 문서 중 조교 호실 미확인 및 과거 지도 관련 기록을 대체한다.
