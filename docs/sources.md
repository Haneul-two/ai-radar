# 수집 소스 사실과 한계

> **AI Radar(2026-10-12, 로컬 구현)**: 출처 10곳(기존 7 + 콘테스트코리아·Dev-Event·AI EXPO KOREA). 이 문서 아래 본문 중 7곳 기준 서술(허용 호스트·위비티·Devpost·aisummit·우선순위·한계)은 '## AI Radar 변경(2026-10-12)'가 우선한다. 반려한 후보와 사유는 [`evidence/radar-source-audit.md`](evidence/radar-source-audit.md)(여기에 긴 목록을 복제하지 않는다). 현재 데이터 건수·출처별 ok는 최종 수집 후 `HISTORY.md`에 기록한다. **원격 재설계 배포 전**이며 원격에서 10출처 모두 ok라는 보장은 없다.

기준일 2026-10-02 실측(공식 행사 3종·위비티 다중 페이지는 2026-10-12 추가). 구현: `collectors/opportunities/sources/`. 실행: `.venv/Scripts/python.exe collectors/collect_events.py [--dry-run|--offline] [--output PATH] [--max-items N]`.

## 공통 정책

- User-Agent `ai-opportunity-board/1.0`. 위비티는 URL이 들어간 긴 UA를 403으로 거절한다(브라우저 흉내는 쓰지 않는다).
- 허용 호스트: devpost.com(*.devpost.com), wevity.com, dacon.io, aisummit.co.kr(각 www 포함), seochoai.kr(www 포함), www.nvidia.com, aifesta.kr(www 포함) — 새 호스트는 정확한 이름만 허용(하위 도메인 아님). 모든 요청과 redirect는 HTTPS 443·userinfo 없음·허용목록을 재검증한다. redirect 3회, 응답 2.5MB, 요청 timeout 15초, 요청 간 1초.
- robots.txt는 호스트별로 실행 중 캐시한다. 404/410만 "규칙 없음"이고 timeout·403·5xx는 `blocked`다(허용으로 보지 않는다). 와일드카드(`*`, `$`)와 최장 일치를 직접 해석한다.
- 소스당 최대 20건(Devpost 기본 10건, 위비티 예외 아래 참고). 외부 신청 링크(위비티 홈페이지 필드)는 fetch하지 않고 안전한 HTTPS 링크로만 저장한다.
- 설명은 200자 이내 요약, 이메일·전화는 `[연락처 생략]`으로 치환한다. 연락처 섹션은 추출하지 않는다.

## Devpost (`devpost`)

- **2026-12-18 수집 중단.** 2026-12-16부터 상세 페이지와 `devpost.com/hackathons`가 Cloudflare challenge(`403`, `Cf-Mitigated: challenge`)를 반환했다. GitHub 수집 서버와 로컬 PC 모두 막혔다. 목록 API는 열려 있지만 국가 자격 문구와 정확한 마감 시각이 없어 한국 참가 근거를 확인할 수 없다. 우회하지 않고 DACON·지피터스와 같이 기본 수집·화면에서 제외했다. 어댑터와 원본 JSON은 보존한다. 아래는 중단 전 방식이다.

- 목록 `https://devpost.com/api/hackathons?search=AI&status[]=open&challenge_type[]=online&page=1` → `{hackathons, meta}`. 구조가 다르면 오류, `hackathons: []`는 정상 0건.
- 필터: `themes`에 Machine Learning/AI, 위치 Online, `open_state=open`, `invite_only=false`. 통과분만 상세 1회 조회.
- 상세: `#eligibility-list`(연령·학생 조건 + 국가 문구, 제외 국가는 `span[title]` tooltip), `[data-iso-date]` 정확한 마감 시각, `meta[name=description]` 한 줄 소개.
- 한국 참가 근거(`rules.korea_allowed`): 전세계 문구 + 제외 목록이 South Korea/Republic of Korea/Korea/KR/한국을 금지하지 않음, 또는 제한 목록이 한국을 명시 포함. **North Korea 제외는 한국 제외가 아니다.** "excluding standard exceptions"만 있고 목록을 알 수 없으면 제외한다.
- 마감: 원문 시각(예 `2026-10-26T17:00:00-04:00`)을 `deadlineAt`에 그대로 두고 `deadlineDate`/`endDate`는 서울 날짜(10-27). `dateNote`에 원문 시간대 표기. 시작일은 목록 `submission_period_dates`.
- 참가비는 출처에서 확인하지 않아 `확인 필요`. 상금 `$0`은 null.

## DACON (`dacon`)

- `https://dacon.io/competitions`(SSR)의 `.official-comp` 안 `a[href*="/competitions/official/"]`, 제목 `.name`, 태그 `.keyword`, 상태 `.dday`(참가신청중→open, 마감→closed, 그 외(연습 등)→unknown).
- AI 관련 제목/태그만 최대 20건(open → unknown → closed 순, 목록의 최신순 유지). 각 `/overview/` 상세 조회.
- 상세 inline script `window.__NUXT__=(function...` 은 **실행하지 않고** `competitionDetail` 이후의 따옴표 문자열 필드(`period_start`, `period_end`, `submission_end`, `prize_info`)만 정규식+JSON 문자열 디코드로 읽는다. 변수 참조(`description:k` 등)는 읽을 수 없어 설명은 키워드 요약으로 대체.
- `submission_end`(제출 마감) → `deadlineAt` `+09:00`. `merge_deadline`은 팀 병합 마감이라 쓰지 않는다. `period_start/end`는 대회 기간이며 접수 시작일로 추정하지 않는다. `submission_end`가 시작일보다 앞서는 원문 모순(실제 관측: SW부문 2025-07-15)은 마감으로 쓰지 않고 null.
- 참가 자격은 확인 불가 → `확인 필요`(verified=false). 방식: 제목의 오프라인/온라인, 키워드 `코드 제출`이면 online, 나머지 unknown. `채용` 태그만으로 해커톤을 제외하지 않는다(제목 기준 부트캠프·강의·채용공고만 제외).

## 위비티 (`wevity`)

- 검색은 반드시 `sp=name`(또는 `sp=contents`)이 있어야 필터가 적용된다: `https://www.wevity.com/?c=find&s=1&gub=1&sp=name&sw=AI`. 행 `.list li`(헤더 `li.top`), 제목 `.tit a[href*="gbn=view"]`, `.organ`, `.day .dday`.
- 목록은 `gp=2..6`으로 최대 6페이지(15개씩, 후보 최대 90)까지 읽고 상세는 최대 100건이다. `--max-items`를 주면 그 값(100 이하)이 한도이며 한도를 채우면 다음 페이지를 읽지 않는다. 같은 `ix`는 한 번만 보고, 빈 페이지나 이미 본 페이지가 오면 멈춘다. 2페이지 이후의 HTTP·구조 오류는 소스 오류가 되어 기존 데이터를 보존한다(부분 결과를 성공으로 쓰지 않음).
- 제목을 로컬에서 다시 AI 단어 경계로 걸러 상세 `?c=find&s=1&gub=1&gbn=view&ix=ID`를 조회한다. 상세 `ul.cd-info-list`: 응모대상, 주최/주관, 접수기간(`시작 ~ 마감`), 총 상금/1등 상금, 홈페이지.
- 접수기간 마감은 날짜만 제공 → 상세 본문(`#viewContents`)에서 **마감 날짜 바로 뒤에 붙은 시각**이 하나로 정해질 때만 `deadlineAt`(KST)을 채운다(24:00·밤 12시는 그날 23:59:59). 없거나 서로 다른 시각이 섞이면 null, `dateNote`에 날짜만 제공 명시. 개최일은 제공되지 않아 start/endDate null. 응모대상이 있으면 그대로 저장(원문 표기, "기타"·"제한없음" 포함).
- 방식(2026-10-16~): 제목에 온라인/오프라인이 없으면 본문 접수·진행 문장으로 판정한다(`sources/wevity_body.py`). 근거는 단어와 행동어가 15자 안에 있는 줄만, 문의처 줄 제외. 온라인 접수·제출(이메일·구글폼·홈페이지)만으로 온라인이라 보는 건 공모전뿐(해커톤·행사는 '온라인 진행' 문구 필요). 온라인 접수 + 오프라인 진행은 오프라인, 온라인 진행·재택 + 오프라인은 혼합.
- 참가비: 본문에 `참가비/참가료/교육비 … 무료·없음` 또는 `참가비: N원`이 명시된 경우만 채우고, 없으면 '확인 필요'(공모전은 대부분 무료라 언급 자체가 드물다 — 실측 94건 중 4건).
- 한계: 다수가 AI 영상/이미지 공모전이다(제목에 AI 포함). 2026-10-16 실측 94건 중 방식 42건·마감 시각 38건 판정, 나머지는 근거 문구가 없어 미정. 외부 홈페이지 링크는 여전히 fetch하지 않는다(실측 16곳 중 7곳이 인증서 오류·SNS·스크립트 렌더링이라 읽히지 않음).

## AI Summit Seoul (`aisummit`)

- 공식 행사 단일 페이지 어댑터. 현재 페이지는 **2027.8.11(수) - 8.13(금)** 을 노출하지만 `<title>`은 2026 표기다. 본문 `YYYY.M.D(요일) - M.D` 표기와 `컨퍼런스/EXPO YYYY년 M월 D-D일` 표기만 신뢰하고, 서로 연도가 다르거나 읽지 못하면 오류. 제목 연도가 다르면 소스 메시지에 경고.
- 컨퍼런스 8/11-12, EXPO 8/11-13, 코엑스, 주최 DMK Global/COEX/KITA. 마감·참가비·자격은 확인 필요(추측하지 않음). 푸터/연락처 텍스트는 저장하지 않고 설명은 구조화 필드로 합성.
- `aisummit.co.kr/robots.txt`는 `/api/`, `/search`, `?format=` 계열 등을 막지만 `/`는 허용한다.

## 서초 AI 페스타 (`seocho`)

- `https://seochoai.kr/` 한 장. head의 JSON-LD `Event`(공용 `sources/jsonld.py`가 읽음)에서 명칭·시작/종료(서울 날짜+개최 시각)·장소명·주최·무료 여부를 읽는다. 값은 코드에 고정하지 않고 페이지 값을 쓴다. `eventStatus`가 EventCancelled일 때만 `sourceStatus: closed`·dateNote에 `행사 취소`(다른 값·하위 프로그램 상태는 무시).
- `offers.validFrom`은 행사 접수 시작이라는 근거가 없어 쓰지 않는다. 일부 프로그램의 사전예약 오픈예정·마감은 축제 전체 상태가 아니므로 `sourceStatus: unknown`, 마감 null, `dateNote`에 개최 시각과 "프로그램별 신청은 공식 사이트 확인"을 둔다.
- 참가비 `무료`는 `isAccessibleForFree`/`price 0` 근거가 있을 때만(서로 어긋나면 `확인 필요`). 자격 `시민 누구나`는 본문에 그 문구가 있을 때만 verified. 도로명 주소는 저장하지 않고 장소명만 쓴다.

## NVIDIA AI Day Seoul (`nvidia`)

- `https://www.nvidia.com/ko-kr/ai-days/`(약 0.5MB). `<title>`의 `AI Day Seoul 연도`, h1 `AI Day Seoul`, h1 뒤 hero 한 줄 `M월 D～D일, 연도 | 장소`(전각 물결·en space는 NFKC로 정규화)에서만 기간을 읽는다. title 연도와 hero 연도가 다르거나 날짜가 잘못되면 오류. 프로그램 탭의 `11월 10일` 같은 세션 시간은 기간으로 쓰지 않는다.
- 이름은 읽은 연도로 `NVIDIA AI Day Seoul {연도}`. 등록 마감은 null, 참가비는 프로그램별이라 `확인 필요(프로그램별로 다름)`. `sourceStatus: open`은 헤더의 `지금 등록하기` CTA가 https 링크로 있을 때만. 등록 링크(register.nvidia.com)는 허용 호스트가 아니라 저장하지 않고 공식 안내 페이지 URL을 쓴다. 한국어 검색을 위해 tags에 `엔비디아`·`AI 데이`·`서울`을 둔다.
- 행사가 끝나면 title이 `… 세션 다시 보기`로 바뀌고 hero 날짜가 사라진다(2026-11-24 확인). 이때만 오류 대신 0건 성공으로 두고, 다음 행사 공지가 나오면 다시 읽는다. title에 `다시 보기`가 없는데 날짜가 없으면 여전히 오류다.

## AI FESTA (`aifesta`)

- `https://www.aifesta.kr/`. 본문은 JS 앱(`#root`)이라 비어 있고 head의 JSON-LD `@graph` 안 `Event`를 읽는다(WebSite·Organization은 무시). 참가비·신청 마감·자격은 제공되지 않아 `확인 필요`. 종료한 행사도 90일 정책으로 저장되고 화면 기본(활성) 목록에서는 빠진다.

## AI Radar 변경(2026-10-12, 로컬)

- 허용 호스트 추가(정확한 이름만): `www.contestkorea.com`, `aiexpo.co.kr`(www는 301 이동이라 허용 안 함), `raw.githubusercontent.com`. 우선순위는 기존 7곳 뒤에 contestkorea > devevent > aiexpo.
- **위비티**: 종료 라벨 행은 상세를 읽지 않는다. 목록이 등록순이라 마감이 단조롭지 않으므로, 한 페이지가 전부 종료여도 멈추지 않고 빈 페이지·반복 페이지·상한(6페이지·상세 100건)에서만 멈춘다. 상세 요청 약 89→53건(실측).
- **Devpost**: 목록 meta 총 건수 기준으로 최대 5페이지, 상세 기본 20건(실측 총 23건=3페이지). 한도를 채우면 다음 페이지를 읽지 않고, 이후 페이지 오류는 소스 실패.
- **콘테스트코리아(`contestkorea`)**: 서버 렌더링 GET. 제목 검색 'AI' 최대 12페이지 + '인공지능' 최대 3페이지, 상세 최대 60건. 접수기간은 상세의 연도 포함 `YYYY.MM.DD ~ YYYY.MM.DD`만 쓰고 날짜만 제공(`deadlineAt` null). 목록 마감과 상세 마감이 다르거나 접수중인데 마감이 지났으면 그 항목을 실패로 센다. 심사기간은 개최일이 아니라 `startDate/endDate` null. 현재 페이지가 전부 마감이어도 뒷페이지가 없다고 판정하지 않는다.
- **Dev-Event(`devevent`)**: GitHub raw README 1회(약 120KB), 항목 100 상한. 접수 범위는 날짜만, 원문 시각은 `dateNote`. 일반 세미나는 제목에도 AI 단어가 있어야 하고 해커톤·대회는 AI 태그로 인정. 해외 지명 오프라인(온라인 병행 포함)은 한국 참가 확인 불가라 제외. 행사 landing 링크는 읽지 않고 저장만. `sourceUrl`은 읽은 README의 월 anchor, landing은 `url`. 디렉터리 표기라 날짜·참가비는 원문 확인 필요.
- **AI EXPO KOREA(`aiexpo`)**: `/전시회-개요/` 표에서 행사명·기간·장소·주최를 읽는다. HTTP/robots 조회 실패 시 독립 한국전시산업진흥회 SHOWALA 공개 행사 기록(`www.showala.com/ex/ex_detail.php?idx=4273`)으로 확인한다. 별도 robots/허용 호스트/redirect/2.5MB 제한 유지. 행사명·연도·공식 홈페이지·주최·기간·최종 응답 URL이 일치해야 하고 종료된 기록은 대체 갱신에 쓰지 않는다. 실제 확인 URL은 sourceUrl, 사용자 행사 링크는 기존 url이며 기존 ID는 유지한다. 마감·참가비·자격은 확인 필요. SHOWALA의 다른 회차 등록 경로는 변경 시 재검토해야 한다.
- **AI Summit Seoul(`aisummit`)**: 기존 안전 상한인 앞 2.5MB까지 읽고 멈춘다. GitHub runner의 앞 1MB에는 행사 본문이 없어 날짜를 찾지 못하고, 앞 2.5MB에서는 정상 파싱되는 현상을 재현했다(run 38222377812). 상한 내 연도 포함 기간을 못 찾으면 추측하지 않고 오류로 둔다. 전역 응답 크기·robots·redirect 제한은 그대로 유지한다.
- **교차 출처 중복**: 제목(공백·기호 정규화)+마감일(없으면 개최 시작일)이 같은 다른 출처 항목은 먼저 등록된 출처 하나만 남긴다. 앞 `[..]`는 그 항목의 주최명과 정확히 같을 때만 뗀다(`[Track1]`·`[Seoul]`은 보존 — 누락보다 중복 몇 건이 안전). 날짜가 없으면 합치지 않는다. 같은 날짜의 Track1/Track2는 보존.
- `Fetcher.get(prefix_bytes)`는 `1 <= prefix_bytes <= max_bytes`가 아니면 요청 전에 `ValueError`.
- `--max-items`는 목록형 소스(위비티·Devpost·콘테스트코리아·Dev-Event)의 상세/항목 수 상한.
- **요청 수와 시간**: 소스별 하드 상한 합계는 약 250요청(robots 제외)이라고 보지만 이는 단정할 수 있는 절대 상한이 아니다. 실측 1회(2026-10-12)는 robots·redirect를 포함해 257요청, 약 4분 30초(요청 간격 1초, 요청당 평균 약 1.05초)였다. GitHub 러너는 지연이 클 수 있어 요청당 3초로 가정하면 250요청 ≈ 12.5분이라, workflow는 수집 step `timeout-minutes: 18`, job `25`(기존 15)로 두어 step이 초과해도 tests·commit·실패 표시가 남게 했다.
- 정확한 요청 URL과 소스별 목록/상세 요청 최대치는 audit 문서 §3·§4.

## AX 챌린지 출처 추가(2026-10-28)

- AI 판정 단어에 `AX`(AI 전환, 단어 경계)를 더했다. 기업 챌린지가 제목에 'AI' 없이 `LOTTE AX CHALLENGE`처럼 올라와 걸러졌기 때문이다. `TAX`·`MAXIM`·`AXE`는 해당 없음.
- 허용 호스트 추가(정확한 이름만): `lotteaxchallenge.com`, `linkareer.com`(www·api 하위 도메인 아님). 우선순위는 aiexpo 뒤에 lotteax > linkareer — 같은 챌린지면 공식 출처가 남는다(제목+마감일 중복 키).
- **LOTTE AX CHALLENGE(`lotteax`)**: `https://lotteaxchallenge.com/` 1회(약 0.6MB). 커리어링크 빌더(Next.js)라 일정이 이미지·스크립트로 그려지며, `__NEXT_DATA__` 디자인 데이터의 코드 섹션 원문 `STEPS`(단계별 날짜)와 `CONFIG.deadline`(시간대 포함 예선 마감)을 읽는다. 예선 단계 날짜 끝 = 마감일, 본선 > 마감이어야 하고 아니면 오류. 연도는 마감 일시에서 가져온다(하드코딩 없음). 머리글 '2030년 12월 31일 접수 마감'은 빌더 기본 문구라 쓰지 않는다. 마감 = 온라인 예선 접수 마감, 개최 기간 = 오프라인 본선. 참가비는 미표기라 `확인 필요`.
- **링커리어(`linkareer`)**: 접수중(OPEN) 공모전 목록 최신 등록순 `page=N`(20건/페이지) 최대 40페이지, 빈/반복 페이지에서 멈춤. 목록·상세 모두 `__NEXT_DATA__` Apollo 캐시이며 광고 Activity는 `activities(...)` 쿼리 노드가 아니라 제외. 제목 AI 판정(`AI`/`AX`/인공지능 등) 후보만 상세 최대 120건. 상세의 접수 시작·마감(epoch ms → KST, 마감 23:59:59)·대상·총 상금·주최를 쓴다. 목록 마감과 상세 마감이 다르면 그 항목 실패, 후보 전부 실패면 소스 오류, 이후 페이지 오류도 소스 실패. 홈페이지가 https면 그 링크, 없으면 링커리어 안내 페이지. 담당자 이름·연락처는 읽지 않는다. 2026-10-28 실측: AI 후보 80건(상한 80 당시 30페이지), 상세 실패 0.

## 저장·병합 규칙

- 전체 원격 실패 시 `data/opportunities.json`은 바이트 불변이고 `data/ingest-status.json`만 갱신된다. 부분 실패는 성공 소스만 교체하고 실패 소스 행·`verifiedAt`·`lastSuccessAt`을 보존한다.
- 성공 소스에서 사라진 활성 항목은 `stale=true`(verifiedAt 유지), 종료 후 90일이 지난 항목만 제외한다. 날짜가 없는 항목은 verifiedAt 기준.
- id = `소스id-sha1(canonical sourceUrl)[:12]`. 서로 다른 소스가 같은 canonical `url`을 가리키면 소스 우선순위(devpost > dacon > wevity > aisummit > seocho > nvidia > aifesta > contestkorea > devevent > aiexpo)로 한 건만 남긴다.
- 기존 JSON이 손상됐거나 계약을 어기면 종료 코드 2로 중단하고 어떤 파일도 쓰지 않는다. 종료 코드 1은 모든 소스 실패.
- `data/curated.json`(수동 입력, `schemaVersion: 2`, 전체 항목 계약)은 현재 비어 있다. 값이 있으면 검증 후 병합하며 자동 재확인은 하지 않는다(각 항목의 `verifiedAt`이 입력 시점). 기존 `data/events.json`은 건드리지 않는다.

## 파이프라인 계약(2차 리뷰 보완 포함)

- 모든 신선한 소스 결과와 `curated.json` 항목은 같은 계약(`rules.meets_contract`)을 통과해야 한다: AI 관련성, 지역(KR 또는 GLOBAL+online), 자격 확인(GLOBAL은 `eligibilityVerified`와 한국 참가 증거), 초대 전용 제외. 신선한 결과는 위반 항목만 건너뛰고 메시지에 "계약 위반으로 N건 제외"를 남기며, curated 위반은 `ExistingDataError`로 중단(원본 보존). curated 파일이 없거나 비어 있으면 정상이다.
- 저장된 stale 항목도 병합 때 같은 계약을 다시 검사해 위반분은 출력에서 뺀다(예: 나중에 추가된 internal 대회 규칙).
- "excluding standard exceptions"는 **괄호 안에 실제 국가명 목록**(예: Brazil, Crimea, Cuba, Iran, North Korea, Quebec, Russia)이 있을 때만 승인한다. `(see rules)`·TBD·빈 괄호는 거부한다.
- Fetcher는 redirect 대상의 robots.txt를 **요청 전에** 검사한다(중간 redirect 포함).
- DACON은 목록 **1페이지만** 본다. 위비티는 AI 검색 최대 6페이지(위 참고).
- Devpost 상세 한국 참가 문구와 위비티 응모대상은 원문을 그대로 보여주며, 원문이 바뀌면 안전하게 제외 쪽으로 동작한다.
- workflow Actions 버전은 2026-10-02에 직접 조회한 최신 릴리스 기준이다: [actions/checkout v7.0.1](https://github.com/actions/checkout/releases), [actions/setup-python v7.0.0](https://github.com/actions/setup-python/releases), [actions/setup-node v7.0.0](https://github.com/actions/setup-node/releases) (workflow에는 major `@v7`로 고정).

## 알려진 한계

- DACON은 1페이지(14건 수준)만 본다. 위비티는 6페이지·후보 90건 상한이라 그 뒤 항목은 누락될 수 있고, 한 번의 수집에 약 4분(요청 간격 1초)이 든다.
- 콘테스트코리아·위비티의 응모 대상은 원문 표기이며 개인/팀/기업 구분은 하지 않는다. Dev-Event는 커뮤니티 큐레이션이라 제목에 AI 단어가 없는 일반 세미나는 놓칠 수 있다.
- 공식 행사 3곳은 지정한 사이트만 매일 확인한다. 웹 전체의 다른 행사는 발견하지 못하며, 사이트 마크업이 바뀌면 오류로 표시되고 이전 데이터가 보존된다.
- 위비티는 종료·마감 항목(2026-10-12 수집 기준 37건)도 목록에 있어 보드의 마감·종료 필터에 쌓인다.
- AI Summit의 이전 1MB 읽기 제한 오류는 PR #4로 해결했다. AI EXPO의 환경별 HTTP 202 차단은 PR #5로 독립 전시포털 확인 경로를 추가했다. 최신 운영 run 38262223254에서는 10개 출처가 모두 정상 갱신됐다. 기본·대체 경로에서 확인할 수 없는 경우에는 계속 오류와 이전 데이터 보존 정책을 적용한다.
- Devpost 한국 참가 판정은 상세 페이지의 문구 휴리스틱이다. 문구가 바뀌면 안전하게 제외 쪽으로 동작한다.
- 온오프믹스는 일반 UA 자동 수집을 금지해 제외했다(robots `Disallow: /`).


## 2026-11-11 출처 변경. 로컬 적용, 운영 미배포

- DACON: HTTP 202와 `x-amzn-waf-action: challenge` 응답으로 수집이 실패했다. 기본 수집 대상과 화면 데이터 로더에서 제외했다. 기존 수집 파일과 어댑터는 보존한다. 2026-09-01 운영진 답변에서는 제출 API 외 대회 정보 조회 API를 제공하지 않는다고 안내했다. 근거: https://dacon.io/competitions/official/236754/talkboard/417284.
- 이벤터스: AI 행사 보완 후보. 공식 AI 검색은 https://event-us.kr/search?query=AI 이며, 공식 메뉴에는 AI · AX 검색도 있다. 공개 검색 페이지에 행사명·모집 마감·개최일·참가 방식 데이터가 포함된 것을 확인했다. 아직 수집기와 네트워크 허용목록에는 추가하지 않았다.
- 이벤터스 robots.txt는 일반 공개 페이지를 허용하지만 `/rss/event`는 차단한다. https://event-us.kr/legal/service 제13조는 사전 승낙 없이 서비스 정보를 복제하거나 제3자에게 제공하는 행위를 제한한다. 이번 연동에 대한 이용 허용은 확인되지 않았으므로 자동 수집·재게시는 활성화하지 않는다. robots 허용만으로 콘텐츠 재사용 허용을 단정하지 않는다.
- 활성 출처는 Devpost, 위비티, AI Summit Seoul, 서초 AI 페스타, NVIDIA AI Day Seoul, AI FESTA, 콘테스트코리아, Dev-Event, AI EXPO KOREA, LOTTE AX CHALLENGE, 링커리어 11곳이다. 기존 참가 조건과 수집 주기는 유지한다.


## 2026-11-11. 커뮤니티 행사 발견 확장

활성 출처는 기존 DACON 제외 11곳과 아래 3곳을 합친 14곳이다. UI·신청 마감 제외·지역과 참가 조건·수집 주기는 유지한다.

### 지피터스·공식 확인 (`gpters`)

- **2026-11-30 수집 중단.** 2026-11-28부터 GitHub 수집 서버의 뉴스레터 글 요청이 HTTP 403(Cloudflare)으로 막혔다. 같은 날 같은 글·같은 UA가 로컬 PC에서는 200이었다. 사이트가 막은 요청을 우회하지 않고 DACON과 같이 기본 수집·화면에서 제외했다. 어댑터와 원본 JSON은 보존한다. 대체 경로인 공개 피드(`/feed.xml`)는 글 요약만 있어 행사 링크를 찾을 수 없다. 아래는 중단 전 방식이다.
- 사이트 sitemap `https://www.gpters.org/sitemap.xml`(2026-11-23부터 옛 `/newsletter/sitemap.xml`이 여기로 이동, 하위 파일 21개 색인)의 같은 호스트 `/sitemap/*.xml`을 모두 읽어 `/newsletter/post/` 글 중 최근 60일 내 수정된 최신 8개를 확인한다. 하위 파일 하나라도 못 읽거나 뉴스레터 글이 0건이면 실패로 둔다. 차단된 검색·RSS·회원 경로는 사용하지 않는다.
- `article.prose` 또는 `article` 안 `.prose`(2026-11-23 변경) 본문의 신청·참가·행사 링크에서 추적 매개변수를 제거하고 중복을 합친다. 승인된 정확한 공식 호스트만 공통 Fetcher로 확인한다. 목록의 모든 외부 주소를 임의로 조회하지 않는다. 미지원 호스트와 검증 실패는 상태 메시지에 건수로 남긴다.
- 공식 페이지의 JSON-LD Event에서 국내 KR 장소, 주최, AI 관련성, 시간대가 있는 개최 시작·종료를 확인한다. 이 정보가 없거나 모호하면 발행하지 않는다. 공식 조회 최대 10건이다.
- 현재 지원 공식 호스트는 `gpters.OFFICIAL_HOSTS`에 명시한다. 새 도메인의 행사는 호스트와 데이터 해석 방식 검토 후 확장해야 한다. 모든 웹 행사를 자동으로 확인하는 방식은 아니다.
- `www.axchallenge.com`은 공식 모집 Offer의 `validFrom`과 `validThrough`를 접수 기간으로 확인했다. 다른 호스트의 Offer 유효기간을 임의로 접수 마감으로 쓰지 않는다. 본문은 재게시하지 않고 공식 행사 필드와 링크만 저장한다. `sourceUrl`은 실제 확인한 공식 페이지이고 `dateNote`에 발견한 뉴스레터 링크를 남긴다.

### 모두의연구소 (`modulabs`)

- 공식 홈페이지의 세미나 링크로 연결되는 `https://biz.modulabs.co.kr/event` 목록 1페이지와 상세 최대 20건을 확인한다. 이 호스트의 robots는 HTTP 404이며 공통 Fetcher가 규칙 없음으로 처리한다.
- 공개 SSR의 `self.__next_f.push` 문자열을 JSON으로만 읽고 `events`·`event` queryKey를 선택한다. 스크립트·외부 API를 실행하지 않는다.
- AI 관련·공개·사용 중인 개인 행사만 저장한다. 기업 전용·부트캠프·강좌·채용·7일 초과 행사는 제외한다. 개최 시각은 원문 UTC에서 서울 시각으로 변환한다. 원문 모집 상태는 유지하며 확인하지 못한 접수 마감·참가비·자격은 미확정으로 둔다.
- 모두모임은 공개 상세에서 확정 일정을 확인하지 못해 수집하지 않는다. 첫 페이지 뒤의 행사는 놓칠 수 있다.

### 서울 AI 허브 (`seoulaihub`)

- 공식 공지 `https://seoulaihub.kr/board/board_basic/board_list.asp?scrID=0000000170&pageNum=4&subNum=1&ssubNum=1`을 최대 3페이지, 상세 최대 20건 확인한다. `pageNum=4`는 메뉴 번호이며 페이지 이동은 `page=2`부터다. 고정 공지는 중복 제거한다.
- 제목·본문에서 AI 행사 여부와 일반 시민 등 개인 참가 근거, 연도가 포함된 행사 일시를 확인한다. 기업 모집·입주·지원금·전시 부스·장기 교육·채용은 제외한다. 이미지·신청폼·첨부파일은 읽지 않는다.
- 접수 마감과 행사 일시를 구분한다. 연도나 참가 근거가 없거나 지원하지 않는 축약 날짜 범위는 추측하지 않고 제외한다. 접수 진행 상태는 미확정으로 둔다. 연락처는 저장 전에 마스킹한다.

- 운영 반영 확인(2026-11-12): PR #10과 수집 run 42974791385, 데이터/Pages f6e9c30. 새 세 출처를 포함한 활성 14출처 모두 ok. 공개 PC·모바일 검증 통과. 상세 `docs/HISTORY.md`와 `docs/evidence/community-sources-public.json`.

## 2026-11-18 출처 확장: 모두콘 · 루마 · 주요 AI 학회

사용자 요청: 루마 행사(예: Upstage Open Stage)와 모두콘처럼 놓치던 국내외 AI 행사를 가져온다. 사용자 결정: 해외는 대형 학회만, 루마는 공식 iCal 구독 + 주최자 캘린더 목록, 루마 일정은 제목·설명에 AI가 있으면 규모와 관계없이 포함. 허용 호스트 추가(정확한 이름만): `moducon.modulabs.co.kr`, `api.lu.ma`. 우선순위는 기존 14곳 뒤에 moducon > luma > majorconf.

### 놓친 원인

- 모두콘은 모두의연구소 행사 목록(`biz.modulabs.co.kr/event`)이 아니라 별도 도메인에 있어 기존 `modulabs` 어댑터가 볼 수 없었다.
- 루마 링크는 Dev-Event가 올린 것만 저장했고 루마 자체는 읽지 않았다. Upstage Open Stage는 Dev-Event에 없었다.
- 해외 현장 행사는 계약(`country == GLOBAL`이면 온라인 + 한국 참가 근거)에 막혀 처음부터 받지 않았다.

### 모두콘 (`moducon`)

- `https://moducon.modulabs.co.kr/` 한 장. head의 JSON-LD Event를 공용 `sources/jsonld.py`로 읽는다(서초·AI FESTA와 같은 규칙). 신청 마감·참가비는 근거가 없어 `확인 필요`.

### 루마 (`luma`)

- 루마 약관은 공식 지원 인터페이스 밖의 접근과 콘텐츠 재게시를 금지한다. 그래서 웹 페이지·내부 API는 읽지 않고, 루마가 달력 앱 구독용으로 공개하는 iCal 주소 `https://api.lu.ma/ics/get?entity=...&id=...`만 읽는다(robots는 `/insights/`만 차단). 제목·일시·링크만 저장하고 설명 본문은 AI 판정에만 쓰며 저장하지 않는다(설명란에는 제목).
- 피드: 서울 탐색(`discplace-eQieweHXBFCWbCj`, 인기 16건 수준) + `sources/luma.py`의 `CALENDARS` 9곳. 서울 피드만으로는 Upstage Open Stage가 빠져 주최자 캘린더를 함께 구독한다. 주최자 추가는 `CALENDARS` 한 줄. 개인 캘린더는 넣지 않는다.
- AI 전용 캘린더(Upstage AI Events·Codex Community·c0mpiled·Beyond the Vibes)는 제목에 AI가 없어도 AI 행사로 본다. 나머지는 제목·설명에 AI 단어가 있어야 한다. 같은 UID는 한 번만, 서울 피드에서 걸러진 일정도 뒤의 AI 전용 캘린더에서 받을 수 있다.
- 한국 판정: `GEO` 좌표가 한국 범위(위도 33~38.7, 경도 124.5~131)이거나, 좌표가 없으면 주소 문구(서울·Korea 등). 해외·위치 미확인(온라인 포함) 일정은 뺀다. 이미 끝난 일정과 7일 넘는 일정도 뺀다.
- 주최자는 캘린더 이름(서울 피드는 null). iCal `ORGANIZER`의 CN은 개인 호스트 이름이라 저장하지 않는다. `STATUS:CANCELLED`만 closed, 나머지는 unknown. 신청 마감은 iCal에 없어 null.
- 일부 피드만 실패하면 나머지로 부분 성공하고 메시지에 확인한 피드 수를 남긴다. 전부 실패하면 소스 오류. 상한 80건.
- 한계: 목록에 없는 주최자의 행사는 서울 인기 피드에 올라올 때만 잡힌다. 온라인 루마 일정은 받지 않는다.

### 주요 AI 학회 (`majorconf`)

- 데이터: [ccfddl/ccf-deadlines](https://github.com/ccfddl/ccf-deadlines)(MIT, 2026-11-17에도 갱신). `raw.githubusercontent.com`(기존 허용 호스트)의 `conference/AI/{nips,icml,iclr,cvpr,iccv,eccv,aaai,ijcai,acl,emnlp,naacl}.yml` 11회 조회.
- PyYAML 없이 `title`·`description`·`year`·`link`·`date`·`place` 스칼라 줄만 읽는다. `date`의 `Month D-D`, `Month D - Month D`, 여러 개최지 표기는 가장 이른 날~가장 늦은 날. 연도를 넘는 표기·해석 불가 표기는 추측하지 않고 뺀다(메시지에 건수).
- 오늘 이후 끝나고 400일 안에 시작하는 회차만. 논문 제출 마감은 참가 신청 마감이 아니라 `deadline`에 쓰지 않는다. 참가비·등록 마감은 `확인 필요`.
- 개최지에 한국이 있으면 `KR`, 아니면 `GLOBAL` + 지역 `해외 현장 · 개최지`. 해외 현장 허용은 `rules.GLOBAL_OFFLINE_SOURCES = ("majorconf",)`에서만 한다. 다른 출처의 해외 항목은 여전히 온라인 + 한국 참가 근거가 필요하다.
- id는 회차별 공식 링크 기준(같은 파일 안 여러 연도가 같은 id가 되지 않게). 표시 출처는 GitHub 파일 페이지.
- 한계: 학술 학회만이다. NVIDIA GTC·AWS re:Invent·Google I/O 같은 산업 행사는 아직 없다.

### 실측(2026-11-18 dry-run, 파일 미수정)

- 17출처 모두 ok, 전체 444건, 약 5분 56초(수집 step 제한 18분 안).
- moducon 1(모두콘 2026, 12/12 이화여대 ECC) · luma 13(국내 AI 일정 15건 중 Dev-Event와 겹친 2건은 교차 출처 중복 제거) · majorconf 9(NeurIPS 2026 12/8~11, AAAI·ICLR·NAACL·CVPR·ICML·IJCAI·ACL·ICCV 2027).

### Codex 교차 리뷰 반영(2026-11-18)

- 학회 날짜에 연도가 여럿이거나 회차 연도와 다르면 추측하지 않고 뺀다. `July 5 — 12`처럼 긴 대시 범위도 읽는다.
- id: majorconf는 `GitHub 파일 페이지?edition=연도`, 모두콘은 `공식 주소?edition=연도`. 여러 회차가 같은 공식 링크를 써도 id가 겹치지 않는다. 모두콘 주최는 `모두의연구소` 고정(JSON-LD 개인 주최자 이름 미저장).
- 루마: 한국 판정은 LOCATION과 설명의 `Address:` 문단만 본다(본문의 'Korea' 문구 무시). GEO가 군사분계선 북쪽 서부(위도 37.9 초과·경도 127.1 미만)면 제외. 링크는 첫 줄 `Get up-to-date information at:`만 쓰고 없으면 UID로 만든다. 읽을 수 없는 DTEND는 형식 오류, 종일 일정의 DTEND는 배타적이라 하루 뺀다. 초대 전용·제외 제목은 UID를 차지하기 전에 거른다. `END:VCALENDAR`가 없는 끊긴 응답은 피드 실패. iCal 날짜·시각 형식을 엄격히 검사한다.

