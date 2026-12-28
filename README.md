# strophicgames 사이트 (정적 페이지)

GitHub Pages 로 올리는 정적 사이트입니다. 빌드 과정이 없습니다.

| 주소 | 내용 |
|---|---|
| `/` | 게임 목록 (카드 11개) |
| `/inky-bakery/privacy.html` | 먹물 탐정의 베이커리 클리커 개인정보처리방침 |
| `/inky-bakery/delete-data.html` | 먹물 탐정의 베이커리 클리커 계정·데이터 삭제 안내 (Play Console 의 "데이터 삭제 URL") |
| `/cat-detective/privacy.html`, `/cat-detective/delete-data.html` | 먹물 탐정의 숨은그림찾기 (Mukmul the Black Cat: Hidden Objects) |
| `/catapult-idle/privacy.html`, `/catapult-idle/delete-data.html` | 투석기 키우기 (Catapult Idle: Siege) (Play Console 의 개인정보처리방침 URL / 데이터 삭제 URL) |
| `/drone-storm-defense/privacy.html`, `/drone-storm-defense/delete-data.html` | 드론 스톰 디펜스 (Play Console 의 개인정보처리방침 URL / 데이터 삭제 URL) |
| `/silver-route/privacy.html`, `/silver-route/delete-data.html` | 은빛 항로 (The Silver Route) |
| `/mukmul-match/privacy.html`, `/mukmul-match/delete-data.html` | 먹물 사천성 (Mukmul Match) |
| `/storm-arrow/privacy.html`, `/storm-arrow/delete-data.html` | 스톰 매직 애로우 (Storm Magic Arrow) |
| `/drone-idle/privacy.html`, `/drone-idle/delete-data.html` | 드론 키우기 (The Age of Drone Ops) |
| `/mars-escape/privacy.html`, `/mars-escape/delete-data.html` | 화성 탈출기 (Mars Escape) |
| `/mars-escape/credits.html` | 화성 탈출기 사진·모형 출처 (게임 설정에서 연결, 직접 수정) |
| `/fireworks-idle/privacy.html`, `/fireworks-idle/delete-data.html` | 폭죽 키우기 (Fireworks Idle) |
| `/lucky-pirate/privacy.html`, `/lucky-pirate/delete-data.html` | 럭키 파이레트 (Lucky Pirate) |
| `/nyangdoku/privacy.html`, `/nyangdoku/delete-data.html` | 냥도쿠 (Nyangdoku) |
| `/aica-metal-war/privacy.html`, `/aica-metal-war/delete-data.html` | 아이카: 메탈 워 (Aica: Metal War) |
| `/sim-defense/privacy.html`, `/sim-defense/delete-data.html` | 심플 디펜스 (SimDefense) |
| `/deep-space-adventure/privacy.html`, `/deep-space-adventure/delete-data.html` | 딥스페이스 어드벤처 (Deep Space Adventure) |
| `/swell-racing/privacy.html`, `/swell-racing/delete-data.html` | 스웰 레이싱 (SWELL Racing) |
| `/shooters/privacy.html`, `/shooters/delete-data.html` | 슈터스 (Shooters) |
| `/magic-adventure/privacy.html`, `/magic-adventure/delete-data.html` | 매직 어드벤처 (Magic Adventure) |
| `/pixel-car-crush/privacy.html`, `/pixel-car-crush/delete-data.html` | 픽셀 카 크러시 (Pixel Car Crush) |
| `/marine-salvage/privacy.html`, `/marine-salvage/delete-data.html` | 보물선 탐험 (Marine Salvage) |
| `/riding-after-work/privacy.html`, `/riding-after-work/delete-data.html` | 퇴근 후 라이딩 (Riding After Work) |
| `/mega-mechanic/privacy.html`, `/mega-mechanic/delete-data.html` | 메가 메카닉 (Mega Mechanic) |
| `/bloom-and-wishes/privacy.html`, `/bloom-and-wishes/delete-data.html` | 블룸 앤 위시스 (Bloom & Wishes) |
| `/perfect-storm/privacy.html`, `/perfect-storm/delete-data.html` | 퍼펙트 스톰 (Perfect Storm) |
| `/wipers/privacy.html`, `/wipers/delete-data.html` | 와이퍼스 (Wipers) |
| `/back-to-the-sf/privacy.html`, `/back-to-the-sf/delete-data.html` | 백 투 더 SF (Back to the SF) |
| `/cruise-manager/privacy.html`, `/cruise-manager/delete-data.html` | 크루즈 지배인 (Cruise Manager) |
| `/payment.html` | 결제·환불 및 이용 제한 안내 (청약철회 기준, 약관 위반·부정 이용 제재). 모든 게임 카드와 방침에서 연결 |
| `/privacy.html` | 예전 주소 유지용(먹물 탐정의 숨은그림찾기 (Mukmul the Black Cat: Hidden Objects) 방침과 같은 내용) |

## 개인정보처리방침·삭제 안내 (한국어·영어)
게임별 `privacy.html`, `delete-data.html` 과 루트 `privacy.html` 은 `tools/policy/build.py` 로 생성합니다. 게임별 사실(광고 형식, 인앱결제 여부, 로그인, 삭제 메뉴 경로 등)은 `tools/policy/games.py` 에서 고친 뒤 아래처럼 다시 생성하세요. 페이지를 직접 고치면 다음 생성 때 덮어써집니다.

```bash
python3 tools/policy/build.py .
```

## 메인 페이지 (한국어·영어)
`index.html` 은 `tools/home/build.py` 로 생성합니다. 게임 추가·문구 수정은 그 파일의 게임 목록에서 고친 뒤 아래처럼 다시 생성하세요.

```bash
python3 tools/home/build.py .
```

## 디자인 파일
- `site.css` : 메인 페이지와 방침·삭제 안내 페이지가 함께 쓰는 공통 스타일(흰 배경의 미니멀 매거진 디자인).
- `images/` : 앱 아이콘, 카드 그림, 장면 그림.

## 바꾸면 안 되는 주소
Play Console 과 AdMob 에 등록된 주소이므로 폴더·파일 이름을 그대로 둡니다.
- 사이트 주소 `/strophicgames/`, 게임별 `privacy.html`, `delete-data.html`, `fireworks-idle/delete-account.html`, 루트 `privacy.html`
- AdMob 이 읽는 `app-ads.txt` 는 별도 저장소 `geminipia.github.io` 의 루트에 있습니다. 이 저장소의 `app-ads.txt` 는 사본입니다.
