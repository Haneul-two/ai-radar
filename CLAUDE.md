# AI 기회 보드 — Claude Code 개발 가이드 (현재 상태·규칙)

경과·검증·사고 기록은 `docs/HISTORY.md`, 사양은 `docs/spec*.md`, 작업 규칙 요약은 `AGENTS.md`.
현재 상태(2026-10-12, AI Radar): **로컬 재설계·신청 마감 제외·10출처 수집 확장 구현·검증 완료(Python 214 OK · Node 118 pass · `tools/check_radar_ui.py` 98/98 pageerror 0), 원격 재설계 배포 대기.** 최종 실수집은 root가 진행 중이라 현재 데이터 건수는 최종 수집 후 `docs/HISTORY.md`에 기록한다(예전 dry 164/183건을 현재 데이터로 쓰지 않는다). 기존 운영 승인은 유지되며 원격 반영은 그 범위에서 하되 배포 완료는 확인 전까지 단정하지 않는다. 예약 cron 자동 첫 실행 미검증. 기획 `docs/ai-radar-spec.md`.
이전 상태(운영 시작, 역사): **운영 시작됨.** PR #1 병합(master d01cbf3), 첫 운영 수집(수동 workflow_dispatch run 38190817956) 성공, Pages 최신 빌드가 데이터 커밋 2427883과 동일, 공개 사이트 https://haneul-two.github.io/ai-data-storage/ 정상. 매일 09:00 KST 갱신 활성화(`ENABLE_OPPORTUNITY_UPDATES=true`)·교차 리뷰 반영 완료. 단, **예약 시각에 자동 발생한 첫 실행은 아직 없어 통과로 쓰지 않는다.** 원격 master의 자동 데이터 갱신 3건(ee68ae6→aa04b7e)은 보존 병합했다. `docs/tasks/`·`tools/run_claude.py`는 내부용이라 git 제외(로컬 보관). 증거·run·commit은 `docs/HISTORY.md`.
확장 운영 반영(2026-10-12): PR #2 병합(구현 e82b77e, CI 38208056185 success; merge 04a31cd, Test 38208115198·Pages 38208115264 success). 운영 수동 update run 38208115725 success, 수집 2026-10-12T05:29:11Z, data commit 5b822b9. 운영 데이터 110건 / 7출처(devpost 6 · dacon 10 · wevity 90 · aisummit 1 · seocho 1 · nvidia 1 · aifesta 1), **6출처 ok + aisummit error** — 원인: 응답 크기 2.5MB 상한 초과, 이전 항목 1건과 검증 시각 보존. 7출처 모두 성공이라고 쓰지 않는다. 위비티는 새 조회 89건 + 사라진 기존 항목 stale 보존 = 90건. 새 공식 3출처(seocho·nvidia·aifesta)는 모두 정상. 공개 보드 실Edge 1440/390 8검사 통과·pageErrors 0(`docs/evidence/expanded-public.json`·png), AI FESTA 26은 status closed 1건·open 0건. data commit 5b822b9의 Pages built 확인됨(builds/latest built, 공개 JSON updatedAt 2026-10-12T05:29:11Z·110건이 로컬 운영 최신과 일치, 공개 browser 8검사 재통과·pageErrors 0; `docs/evidence/expanded-deployment.json`). **예약 시각 자동 실행은 아직 미검증.** 과거 로컬 109건 성공 기록은 `docs/HISTORY.md`에 보존.
이전 상태(역사, 운영 시작 전): 로컬 구현·검증 완료(데이터 전체33 = 활성23 + 종료9 + 마감1), 원격(push·workflow·Pages·예약) 미실행. 증거는 `docs/evidence/final-checks.txt`, 통과표는 `docs/verification.md`.

최신 상태(2026-10-14, 이름 변경 완료): 폴더 `C:/Users/caring/Projects/ai-radar`, 저장소 `Haneul-two/ai-radar`(기존 저장소 이름 변경), 공개 URL https://haneul-two.github.io/ai-radar/. 위 본문의 옛 폴더·저장소·`ai-data-storage` URL과 "원격 배포 대기" 서술은 당시 기록이다. 새 주소는 PR #6 병합 2cc8744의 Pages built, 2026-10-14T07:59:28Z `tools/check_naming_public.py` 실검증(공개 JSON이 로컬 배포본과 일치, 보관 175·노출 118·10출처 ok, Edge 1440/390 통과·pageerror 0)이 확인된 범위에서만 정상 서비스로 쓴다. 예약 cron은 schedule 실행 2회 success가 확인됐다. 출처: `AGENTS.override.md`·`README.md`·`docs/HISTORY.md`, 증거 `docs/evidence/naming-production.json`. `.claude/rules/ai-radar-state.md`의 2026-10-13 준비 문구는 과거 기록이다.
최신 상태(2026-10-28): PR #8 병합(938f7cc)으로 NVIDIA 표기 변경 수정·AI 판정 `AX` 추가·출처 2곳(lotteax·linkareer) 배포. 수동 수집 run 40645504322, data d12ce7f Pages built, 공개 12출처 모두 ok·294건. 상세 `docs/HISTORY.md`.

최신 상태(2026-10-29): 포커스 디자인(제목·요약 3종·왼쪽 검색/유형 열)을 로컬 운영 소스에 적용·검증(`tools/check_focus_ui.py` 42/42, `check_radar_ui.py` 98/98). **원격 미반영, Codex 교차 리뷰 대기.** 상세 `docs/HISTORY.md`.

최신 상태(2026-10-29, 공개 배포 완료): PR #9 병합(구현 ccb0918, merge 4422dcd3555deab2a9b18af112d45e0c9d353b18, 2026-10-29T02:02:56Z), master Test run 40804029908·Pages run 40804029630 success, Pages builds/latest built = 4422dcd. 공개 https://haneul-two.github.io/ai-radar/ 실Edge 1440/768/390/320 검사 24/24·pageerror 0(`docs/evidence/focus-release-20261029/public-checks.json`). 공개 JSON은 로컬과 내용 동일(줄바꿈만 다름). 기록용 커밋·푸시는 아직 하지 않았다. 아래 같은 날 '원격 미반영' 서술은 당시 기록이다.

## 프로젝트 개요

국내 + 한국 참가 가능 해외 온라인 AI 행사·공모전·해커톤 탐색 보드(개인용). 정적 `index.html` + ES modules가 `data/opportunities.json`(+`data/ingest-status.json` overlay)을 fetch해 렌더링한다. 서버 없음, GitHub Pages 동작. 이전 5탭 대시보드(`ai-events.html`, 카테고리 JSON, 뉴스/논문/채용/도구 수집기)는 보관만 하고 쓰지 않는다.

## 아키텍처

```
index.html ─ tokens.css + assets/styles/*.css
           └ assets/app.js ─ render.js ─ view-*.js ─ item-parts.js ─ dom.js/icons.js
                     └ 순수 로직(.mjs, Node 테스트 대상): time · status · visibility · filters · calendar · storage · data · notices · format · safe-url · debug
data/opportunities.json, ingest-status.json  ←  collectors/opportunities/ (백엔드 영역)
```

- 신청 마감(closed/ended) 제외 판정은 `assets/visibility.mjs` 한 곳에서 한다(한국 현재 시각 기준, dateOnly는 한국 당일 끝까지). 화면 코드에 따로 거르지 않는다 — 목록·검색·건수·저장·달력·임박·상세가 어긋나지 않게 하기 위해서다.
- 로직(`.mjs`)은 DOM을 만지지 않고 `now`를 인자로 받는다. DOM 코드(`.js`)에는 판정 로직을 넣지 않는다.
- 화면 갱신: 선택 그룹·검색 입력·헤더 버튼은 한 번 만들고 값만 바꾼다(포커스·캐럿 유지). 결과 영역만 다시 그린다.

## 작업 규칙

- 한 파일에 몰아넣지 않는다. 새 기능은 해당 모듈에 넣거나 새 모듈로 분리한다. (design-lab 시안만 1파일 HTML 예외)
- 색·글꼴·간격·반경은 `tokens.css` 토큰만 쓴다. 컴포넌트 CSS에 리터럴 색을 쓰지 않는다.
- **외부/출처 문자열은 `h()`(text node)·`textContent`로만 넣는다. `innerHTML`·`insertAdjacentHTML` 금지** — 출처 콘텐츠가 스크립트를 실행하지 못하게 하기 위해서다.
- 외부 링크는 `safeHttpsUrl()`을 통과한 https만, `target="_blank" rel="noopener noreferrer"`. 집계 사이트 URL을 '공식 신청'이라 부르지 않는다('안내 페이지 열기', '출처 확인').
- 확인하지 않은 날짜·참가비·자격을 만들지 않는다. 없으면 '미확인'/'확인 필요'로 쓴다. 마감 날짜와 개최 날짜를 섞지 않는다.
- 사용자에게 API·스키마·오류 원문을 보이지 않는다(출처, 마지막 확인, 수집 지연만).
- 저장 기록 쓰기가 실패하면 저장됐다고 말하지 않는다(세션 한정 안내). 저장 id는 데이터에서 사라져도 지우지 않는다.
- `?debug`/`?now`와 `window.__boardDebug`는 localhost/127.0.0.1에서만. production에서 무시.
- `data/*.json`은 수집기 산출물이다. 화면 작업 중 수동 수정·가짜 데이터 작성 금지. 화면 검증은 repo 밖 합성 데이터로 한다.
- `fetch()` URL은 `data/` 하위 상대 경로로 고정.
- 문서 3종(README/CLAUDE/design)은 구현과 함께 갱신한다.

## 사고에서 얻은 규칙

- 읽기가 끝나지 않은 로딩/오류 중에 '아직 수집된 기회가 없어요'를 띄운 적이 있다 → 데이터 상태 알림(미수집·지연·출처)은 `phase === 'ready'`에서만, 브라우저 저장 경고는 항상.
- root가 소유한 서버(8012)는 소유하지 않은 구현자가 끝내지 않는다 → 이전에 종료돼 브라우저 연결이 끊겼다.
- 수집기 전체 실패(종료 코드 1)도 `ingest-status.json`을 commit해야 사이트에 실패가 전달된다 → workflow는 collector를 `continue-on-error`로 두고 tests 뒤 commit, 마지막에 실패 표시. 종료 코드 2(손상)는 commit하지 않는다.
- 표준 예외 문구는 괄호 안 실제 국가명이 있어야 한국 참가로 승인한다(`(see rules)`는 거부). curated·신선 결과·저장 항목 모두 `rules.meets_contract`를 거친다.

- 위비티를 1페이지·소스당 20건으로만 읽다 2페이지 10번째의 고용24 해커톤을 놓쳤다 → 위비티는 전용 한도(최대 6페이지·100건)를 쓰고, 이후 페이지 오류는 부분 성공으로 숨기지 않고 소스 실패로 처리한다.
- 공식 행사 페이지의 서브 프로그램 오픈예정·마감을 행사 전체 상태로 읽을 위험이 있다 → 서초 AI 페스타처럼 근거 없는 접수 상태는 `sourceStatus: unknown`, 마감 null로 두고 NVIDIA는 연도 포함 hero 한 줄만 기간으로 읽는다.
- 목록 재렌더가 검색 입력을 다시 만들면 포커스·캐럿이 사라진다 → 입력과 필터 버튼은 재생성하지 않는다.
- 저장 토글이 목록 전체를 다시 그리면 키보드 포커스를 잃는다 → 버튼 상태만 동기화하고, 저장 보기에서만 다시 그린 뒤 포커스를 복원한다.
- 좁은 화면의 달력 칸은 마커 버튼이 44px을 못 만든다 → 칸에는 점만, 클릭은 월 일정 목록(agenda)에서 받는다.
- 모바일 보조 버튼(`calc(--control - …)`)이 36px로 줄어든 적이 있다 → 터치 목표는 `--control`(모바일 44px) 미만으로 줄이지 않는다.
- 가로 overflow 0만 보고 통과시키면 태블릿 첫 제목이 30px이어도 놓친다 → 폭별 제목 최소 폭을 실측한다(상세는 AGENTS.md).
- 목록 현재 페이지가 closed뿐이라 뒷페이지가 없다고 판정하면 활성 항목을 놓친다 → 위비티·콘테스트코리아는 빈/반복 페이지와 상한에서만 멈춘다.
- 위비티 본문에서 '구글폼 신청'만 보고 오프라인 해커톤을 온라인으로 읽을 뻔했다 → 신청 방법은 진행 방식이 아니다. 온라인 접수만으로 온라인 판정은 작품 제출이 곧 참가인 공모전에만(`sources/wevity_body.py`).
- NVIDIA hero가 `M월 D~D일, YYYY`에서 `YYYY년 M월 D~D일`로 바뀌어 4일간 갱신 실패했다 → 공식 페이지 파서는 같은 정보의 표기 순서 변형을 함께 받고, 변경 시 실페이지 문구로 재현 테스트를 추가한다.
- NVIDIA 수정을 로컬 브랜치에 커밋만 하고 push하지 않아 공개 보드 실패 알림이 이틀 더 남았다 → 출처 수정은 PR 병합·수동 수집·공개 JSON 확인까지 해야 끝난 것이다.
- 'LOTTE AX CHALLENGE'가 제목에 AI 단어가 없어 모음 사이트에 올라와도 걸러질 상황이었다 → AI 판정 단어에 `AX`를 두고, 새 표현은 실제 제목으로 `AxKeywordTest`에 추가한다.
- 검증할 때 브라우저 대기 조건을 `.opp`만 쓰면 달력 화면에서 시간초과가 난다 → `.opp, .state, .cal`.
- 모두콘(별도 도메인)·루마 Upstage 행사를 놓쳤다 → 같은 주최의 다른 도메인은 별도 어댑터로 보고, 루마는 공식 iCal만 쓰며 AI 전용 캘린더는 제목에 AI가 없어도 받는다. iCal 주최자 CN은 개인 이름이라 저장하지 않는다.
- 업스테이지·MODUCON으로 검색하면 영어/한글로만 저장된 행사가 안 나왔다 → 검색은 `assets/search-aliases.mjs` 별칭 묶음으로 넓힌다. 새 주최가 한쪽 이름으로만 저장되면 여기에 한 줄 추가한다.
- 마감이 없는 루마·모두콘 행사가 마감순 목록 140번째 근처로 밀렸다 → 마감 없는 행사는 개최일 기준으로 마감 항목 사이에 둔다(정렬에만 쓰고 마감 날짜를 만들지 않는다).
- NVIDIA 행사 종료 후 페이지가 "다시 보기"로 바뀌어 날짜가 사라지자 갱신 실패가 떴다 → 종료 안내 페이지는 오류가 아니라 0건 성공으로 둔다(title 근거가 있을 때만).
- 지피터스가 sitemap을 사이트 전체 색인으로 옮기고 본문 태그를 바꿔 갱신 실패가 떴다 → sitemap 색인은 하위 파일까지 따라가고, 본문 선택자는 한 단계 감싸져도 찾게 둔다.
- 지피터스가 GitHub 수집 서버의 글 요청만 403으로 막아 3일간 실패가 떴다(로컬은 정상) → 사이트가 수집 서버를 막으면 우회하지 않고 DACON처럼 중단(`sources/__init__.py` 제외 + `assets/data.mjs` `RETIRED_SOURCES`). 로컬 성공만으로 운영 정상이라 판단하지 않는다. Devpost(2026-12-18, 상세 페이지 Cloudflare challenge, 로컬도 403)도 같은 처리.
- 출처 일부 실패는 workflow가 성공으로 끝나 며칠씩 몰랐다 → 같은 출처 2회 연속 실패 시 `tools/check_source_health.py`가 workflow를 실패로 표시한다(GitHub 메일).
- 해외 현장 행사는 `rules.GLOBAL_OFFLINE_SOURCES`(majorconf)에서만 받는다 → 사용자가 해외는 대형 학회만 원했고, 다른 출처의 해외 오프라인이 섞이지 않게 하기 위해서다.

## 명령

```bash
.venv/Scripts/python.exe -m http.server 8012 --bind 127.0.0.1
node --test tests/*.test.mjs
.venv/Scripts/python.exe -m unittest discover -s tests -v
.venv/Scripts/python.exe collectors/collect_events.py --dry-run
.venv/Scripts/python.exe collectors/collect_events.py --offline
.venv/Scripts/python.exe tools/browser_check.py   # 선택: playwright==1.63.0 + installed Edge, 서버 8012 필요
.venv/Scripts/python.exe tools/check_radar_ui.py  # AI Radar 화면 검사(폭 320~1440, 제목 최소 폭 포함), 서버 8012 필요
```

예약 수집(`update.yml`)은 변수 `ENABLE_OPPORTUNITY_UPDATES=true`가 있어야만 동작한다. 켜는 것은 사용자 승인 사항.

## 디자인

`design.md`와 `tokens.css` 참고. 탐색 시안과 조절판은 `design-lab/`(메인에서 링크하지 않음).

- 2026-11-11: 사용자 승인으로 이번에 한해 Codex가 기존 파일을 편집했다. DACON은 기본 수집·화면 표시에서 제외하고 원본 JSON은 보존했다. 이벤터스는 이용 조건 확인 전 자동 수집하지 않는다. Node 120·Python 281·offline 검증 통과, 운영 미배포. 상세 `docs/HISTORY.md`.

- 2026-11-11 출처 확장: DACON 제외 + gpters(공식 확인)·modulabs·seoulaihub 추가로 14출처. UI·마감 필터·주기 유지. Python 326·Node 120 통과, 사용자 배포 승인으로 운영 반영 검증 중. 새 공식 호스트는 검토 없이 자동 허용하지 않는다(커뮤니티 링크를 통한 임의 호스트 조회 방지). 상세 `docs/sources.md`·`docs/HISTORY.md`.

- 2026-11-12 운영 배포 완료: PR #10 merge 93e1cd8, 수집 run 42974791385 success, 데이터 f6e9c30과 Pages built 일치. 14출처 모두 ok(gpters 1·modulabs 7·seoulaihub 5 보관), 공개 PC1440/모바일390 새 출처·런치톡 검색·DACON 제외·오류0 확인. Python326·Node120 통과. 증거 `docs/evidence/community-sources-public.json`, 경과 `docs/HISTORY.md`. 앞의 운영 미배포 문구는 과거 기록이다.

- 2026-11-16: 사용자 승인으로 Codex가 브라우저 탭 제목을 `AI 행사 모아보기`로 수정했다. 관련 제목 검사와 README 동기화, HTML 제목·Python 검사 구문 확인 통과. 로컬 적용, 운영 미배포.

- 2026-11-16 탭 제목 배포 완료: PR #11, merge dcf7fec와 Pages built 일치. 공개 실브라우저 1440/390에서 `AI 행사 모아보기`, 기존 브랜드·목록 로딩·오류0 확인. 앞의 운영 미배포는 변경 당시 기록이다. 증거 `docs/evidence/tab-title-public-20261116.json`.

- 2026-11-18 출처 확장: 모두콘·루마(iCal)·주요 AI 학회(ccfddl) 추가로 17출처. Python 359·Node 120·offline 통과, dry-run 17출처 ok·444건, Codex 교차 리뷰 12건 반영. 브랜치 `feat/luma-moducon-majorconf`, 운영 미배포. 상세 `docs/sources.md`·`docs/HISTORY.md`.

- 2026-11-18 운영 배포 완료: PR #12 merge 9a0a9e5, 수집 run 44221881708 success, 데이터 c9bc3ca와 Pages built 일치. 공개 444건·17출처 모두 ok(moducon 1·luma 13·majorconf 9). 공개 실Edge 1440/390에서 Upstage·모두콘·NeurIPS 검색 각 1건, 가로 넘침 없음, pageerror 0. 앞의 운영 미배포 문구는 당시 기록이다.

- 2026-11-18 검색·정렬 개선: 한글·영어 검색 별칭, 마감 없는 행사 개최일 기준 정렬. Upstage Open Stage 이틀 표시는 실제 2일 행사(11/19 Career Day·11/20 Solar Day)라 수정하지 않음. Node 122·`check_radar_ui` 98/98·`check_focus_ui` 42/42 통과. 브랜치 `fix/search-alias-date-sort-20261118`.

- 2026-11-24 출처 수정: NVIDIA(행사 종료 다시 보기 페이지)·지피터스(sitemap 색인 이동·본문 태그 변경) 갱신 실패 수정, Codex 리뷰 3건 반영. Python 369·Node 122 통과, 실조회 2곳 ok. 브랜치 `fix/nvidia-gpters-source-20261124`. 상세 `docs/HISTORY.md`.

- 2026-11-24 운영 배포 완료: PR #15 merge dfee958, 수집 run 45307300664 success, 데이터 16df022와 Pages built 일치. 공개 17출처 모두 ok·486건, 공개 실Edge 1440/390 실패 문구 없음·pageerror 0. 앞의 브랜치 서술은 당시 기록이다.

- 2026-11-30 지피터스 수집 중단(수집 서버 HTTP 403, 활성 16출처)·연속 실패 알림 추가. Python 375·Node 123 통과. 브랜치 `fix/gpters-retire-health-alert-20261130`. 상세 `docs/HISTORY.md`.

- 2026-11-30 운영 배포 완료: PR #17 merge 26df647, 수집 run 46375701286 success, 데이터 37c54a8와 Pages built 일치. 공개 16출처 모두 ok, 실Edge 1440/390 실패 문구 없음·pageerror 0. 앞의 브랜치 서술은 당시 기록이다.

- 2026-12-18 Devpost 수집 중단(상세 페이지 Cloudflare challenge HTTP 403, 활성 15출처). Python 377·Node 124 통과. 브랜치 `fix/devpost-retire-20261218`, 운영 미배포. 상세 `docs/HISTORY.md`.

- 2026-12-21 운영 배포 완료: PR #18 merge 684354f, 수집 run 50715576685 success, 데이터 a7f0106과 Pages built 일치. 공개 15출처 모두 ok, 실Edge 1440/390 실패 문구 없음·pageerror 0. 앞의 운영 미배포 문구는 당시 기록이다.
