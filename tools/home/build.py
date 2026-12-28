#!/usr/bin/env python3
"""Build the bilingual home page (index.html).  Usage: python3 tools/home/build.py ."""
import sys, os, html

def T(ko, en):
    return f'<span class="ko" lang="ko">{ko}</span><span class="en" lang="en">{en}</span>'

CATS = [("all", "전체", "All"), ("puzzle", "퍼즐·추리", "Puzzle"), ("idle", "방치·육성", "Idle"), ("defense", "디펜스·액션", "Defense"), ("adventure", "모험·RPG", "Adventure")]

# id, dir, ko, en, icon, card, cat, tags(ko,en), desc(ko,en), scene(img,pos,tag_ko,tag_en,alt_ko,alt_en)|None
G = [
 ("bakery","inky-bakery","먹물 탐정의 베이커리 클리커","Bakery Clicker","inky-icon-s","bakery-card","idle",
  (["방치형","클리커","육성 시뮬레이션","베이킹"],["Idle","Clicker","Tycoon","Baking"]),
  ("검은 고양이 셰프 먹물과 함께 작은 빵집을 키워 보세요. 반죽을 두드려 코인을 모으고, 오븐과 직원을 늘려 4개의 지점을 완성합니다.",
   "Grow a little bakery with Mukmul, the black cat chef. Tap the dough to earn coins, add ovens and staff, and complete all four branches."),
  ("bakery-card","50% 50%","고양이 셰프 먹물의 작은 빵집 키우기","Grow a little bakery with Chef Mukmul","고양이 베이커리 클리커 스토어 배너","Bakery Clicker store banner")),
 ("cat","cat-detective","먹물 탐정의 숨은그림찾기","Mukmul the Black Cat: Hidden Objects","cat-icon","cat-feature","puzzle",
  (["숨은 그림 찾기","추리","모험","동화"],["Hidden objects","Mystery","Adventure","Storybook"]),
  ("검은 고양이 먹물 탐정과 먹보 조수 보리가 동물 마을의 수상한 사건을 쫓아요. 아름다운 그림 속에 숨은 단서를 찾으며 4개의 챕터, 48개의 에피소드, 240개의 스테이지를 풀어 가는 숨은그림찾기 추리 게임. 광고가 포함되어 있어요.",
   "Detective Mukmul the black cat and his hungry assistant Bori chase strange cases in an animal village. Find clues hidden in beautiful scenes across 4 chapters, 48 episodes and 240 stages. Contains ads."),
  ("cat-feature|cat-feature-en","50% 50%","동물 마을의 사건을 쫓는 숨은그림찾기 추리","A hidden-object mystery in an animal village","먹물 탐정의 숨은그림찾기 스토어 배너","Mukmul the Black Cat: Hidden Objects store banner")),
 ("catapult","catapult-idle","투석기 키우기","Catapult Idle: Siege","catapult-icon-s","catapult-card","idle",
  (["투석기 공성전","복셀","방치형"],["Siege","Voxel","Idle"]),
  ("투석기를 쏘아 요새와 적 투석기를 무너뜨리는 복셀 공성 게임. 땅을 파고 성벽을 부수고, 화염·독·냉기·번개 탄으로 300개 스테이지를 공략하세요.",
   "A voxel siege game where you fire a catapult to bring down forts and enemy catapults. Dig the ground, smash walls, and clear 300 stages with fire, poison, frost and lightning shots."),
  ("catapult-card|catapult-feature-en","50% 50%","요새를 무너뜨리는 복셀 공성전","Voxel sieges that bring forts down","투석기 키우기 스토어 배너","Catapult Idle: Siege store banner")),
 ("drone-storm","drone-storm-defense","드론 스톰 디펜스","Drone Storm Defense","drone-storm-icon-s","drone-card","defense",
  (["타워 디펜스","전략","SF"],["Tower defense","Strategy","Sci-fi"]),
  ("몰려오는 적을 포탑과 드론으로 막아 내는 세로형 디펜스 게임. 포탑 트리를 키우고 영웅과 장비를 모아 스테이지를 공략하세요.",
   "A portrait defense game where turrets and drones hold back waves of enemies. Grow your turret tree and collect heroes and gear to clear the stages."),
  ("drone-card","50% 50%","포탑과 드론으로 막아 내는 SF 디펜스","Sci-fi defense with turrets and drones","드론 스톰 디펜스 스토어 배너","Drone Storm Defense store banner")),
 ("silver-route","silver-route","은빛 항로","The Silver Route","silver-route-icon-s","silver-route-feature","adventure",
  (["무역","항해","퍼즐 해전","육성"],["Trading","Sailing","Puzzle battles","Growth"]),
  ("리스본의 부두에서 첫 배를 띄워, 싼 곳에서 사서 비싼 곳에 파는 대항해 시대 무역 게임. 108개 항구와 59종 교역품을 오가며 47종의 범선으로 선단을 키우고, 해적을 만나면 퍼즐 해전으로 맞서 보세요. 앱을 꺼도 항해는 계속되고, 도착하면 알림으로 알려 드려요.",
   "An age-of-sail trading game that starts with your first ship on the docks of Lisbon: buy low, sell high. Sail between 108 ports with 59 trade goods, grow a fleet from 47 sailing ships, and face pirates in puzzle sea battles. Voyages continue while the app is closed, and a notification tells you when you arrive."),
  ("silver-route-feature","50% 50%","항구와 항구를 잇는 대항해 교역 이야기","An age-of-sail trading story from port to port","은빛 항로 스토어 배너","The Silver Route store banner")),
 ("match","mukmul-match","먹물 사천성","Mukmul Match","match-icon-s","match-card","puzzle",
  (["사천성","퍼즐","힐링","숨은 그림 찾기"],["Tile matching","Puzzle","Cozy","Hidden objects"]),
  ("먹물 탐정 마을의 이웃들을 짝지어 이어 주는 힐링 사천성. 판을 클리어할 때마다 사건 장면 속 숨은 물건을 찾아 이야기를 완성합니다.",
   "A cozy tile-matching game that pairs up the neighbors of Detective Mukmul's village. Each cleared board lets you find a hidden object and complete the story."),
  ("match-card","50% 50%","마을 이웃들을 이어 주는 힐링 사천성","Cozy tile matching with the village neighbors","마을 광장에 모인 먹물 탐정과 동물 이웃들","Detective Mukmul and animal neighbors in the village square")),
 ("storm-arrow","storm-arrow","스톰 매직 애로우","Storm Magic Arrow","storm-arrow-icon-s","storm-arrow-feature","defense",
  (["액션","마법사","3D"],["Action","Mage","3D"]),
  ("마법사 영웅을 직접 조준해 몰려오는 적을 막아 내는 3D 마법사 액션 게임. 강화를 골라 무기와 보조 무기, 함정을 키우고 스테이지와 던전, 무한 모드에 도전하세요.",
   "A 3D mage action game where you aim the hero yourself to stop the enemies rushing in. Pick upgrades for weapons, sub-weapons and traps, then take on stages, dungeons and endless mode."),
  ("storm-arrow-feature","50% 50%","직접 조준하는 3D 마법사 액션","3D mage action where you take aim","스톰 매직 애로우 스토어 배너","Storm Magic Arrow store banner")),
 ("drone-idle","drone-idle","드론 키우기","The Age of Drone Ops","drone-idle-icon-s","drone-idle-feature","idle",
  (["방치형","육성","3D","드론"],["Idle","Growth","3D","Drones"]),
  ("작은 배송 드론에서 시작해 세계 곳곳의 도시로 임무를 넓혀 가는 3D 드론 육성 게임. 부품과 무기를 연구하고 드론을 조립해 더 어려운 작전에 나서 보세요.",
   "A 3D drone game that starts with a small delivery drone and expands to missions in cities around the world. Research parts and weapons and build drones for tougher operations."),
  ("drone-idle-feature|drone-idle-feature-en","50% 50%","세계 도시를 누비는 3D 드론 육성","Raise drones across 3D world cities","드론 키우기 스토어 배너","The Age of Drone Ops store banner")),
 ("mars","mars-escape","화성 탈출기","Mars Escape","mars-icon-s","mars-feature","adventure",
  (["탈출 어드벤처","SF 생존","1인칭"],["Escape adventure","Sci-fi survival","First person"]),
  ("모래폭풍 사고 뒤 화성 기지 '마르스 7'에 홀로 남은 정비 엔지니어가 되어 보세요. 산소와 전력이 줄어드는 기지를 수리하고, 상승선을 발사해 화성을 탈출하는 1인칭 생존 어드벤처.",
   "You are the maintenance engineer left alone at Mars base 'Mars 7' after a dust storm. Repair a base that is running out of oxygen and power, then launch the ascent vehicle in this first-person survival adventure."),
  ("mars-feature|mars-feature-en","50% 50%","홀로 남은 화성 기지에서 살아남기","Survive alone on a Mars base","화성 탈출기 스토어 배너","Mars Escape store banner")),
 ("fireworks","fireworks-idle","폭죽 키우기","Fireworks Idle","fireworks-icon-s","fireworks-feature","idle",
  (["방치형","불꽃놀이","픽셀"],["Idle","Fireworks","Pixel art"]),
  ("셸과 별, 터짐 패턴을 조합해 나만의 폭죽을 만들고 밤하늘에 쏘아 올리는 방치형 게임. 공연을 키우고 불꽃 대회에서 심사위원의 마음을 사로잡아 보세요.",
   "An idle game where you combine shells, stars and burst patterns to design your own fireworks and launch them into the night sky. Grow your show and win over the judges at contests."),
  ("fireworks-feature","50% 50%","나만의 폭죽을 만들어 쏘아 올리기","Design and launch your own fireworks","폭죽 키우기 스토어 배너","Fireworks Idle store banner")),
 ("hamdoku","nyangdoku","냥도쿠","Nyangdoku",None,"scene/hamdoku-card","puzzle",
  (["스도쿠","퍼즐","고양이"],["Sudoku","Puzzle","Cats"]),
  ("고양이들과 함께 푸는 숫자 스도쿠. 방을 하나씩 풀어 가며 냥냥 하우스를 꾸며 보세요.",
   "Number sudoku with a house full of cats. Clear rooms one by one and decorate the cat house."),
  ("scene/hamdoku-card","50% 50%","고양이와 함께 푸는 숫자 스도쿠","Sudoku with a house full of cats","냥도쿠 콘셉트 이미지","Nyangdoku concept image")),
 ("aica","aica-metal-war","아이카: 메탈 워","Aica: Metal War",None,"scene/aica-card","adventure",
  (["턴제","액션 RPG","3D"],["Turn-based","Action RPG","3D"]),
  ("기체에 올라 한 턴씩 수를 겨루는 3D 턴제 액션 롤플레잉 게임. 100개의 판을 돌파하며 새 기체와 스킬을 얻고, 보스 기체에 맞서 보세요.",
   "A 3D turn-based action RPG fought from inside a mech, one turn at a time. Clear 100 stages, earn new machines and skills, and face the boss mechs."),
  ("scene/aica-card","50% 50%","한 턴씩 겨루는 3D 메카 액션 RPG","A 3D turn-based mecha action RPG","아이카: 메탈 워 스토어 배너","Aica: Metal War store banner")),
 ("simdefense","sim-defense","심플 디펜스","SimDefense",None,"simdefense-card","defense",
  (["타워 디펜스","픽셀","SF"],["Tower defense","Pixel art","Sci-fi"]),
  ("길을 따라 대열로 밀려오는 적을 터렛으로 쓸어내는 픽셀 타워 디펜스. 15종의 SF 터렛을 키우고 승급시켜 물량을 막아 내세요.",
   "A pixel tower defense where turrets sweep away columns of enemies marching down the road. Grow and promote 15 sci-fi turrets to hold back the swarm."),
  ("simdefense-card|simdefense-card-en","50% 50%","터렛으로 물량을 막는 픽셀 디펜스","Pixel defense against the swarm","심플 디펜스 전투 화면","SimDefense battle screen")),
 ("deep-space-adventure","deep-space-adventure","딥스페이스 어드벤처","Deep Space Adventure",None,"deep-space-adventure-card","adventure",
  (["우주 탐사","힐링","SF"],["Space exploration","Relaxing","Sci-fi"]),
  ("지구 관제센터가 되어 탐사선을 태양계 너머로 보내는 우주 탐사 게임. 알림이 올 때 잠깐 접속해 스윙바이와 착륙을 지시하고, 토성 웜홀 너머의 다른 우주까지 나아가 보세요.",
   "Run mission control on Earth and send probes beyond the solar system. Check in when an alert arrives to direct swing-bys and landings, and push on through the Saturn wormhole to another universe."),
  ("deep-space-adventure-card|deep-space-adventure-card-en","50% 50%","관제센터에서 지휘하는 우주 탐사","Space exploration from mission control","딥스페이스 어드벤처 스토어 배너","Deep Space Adventure store banner")),
 ("swell-racing","swell-racing","스웰 레이싱","SWELL Racing",None,"swell-racing-card","adventure",
  (["레이싱", "3D", "바다"],["Racing", "3D", "Sea"]),
  ("제트스키와 모터보트 선수를 키워 세계의 항구에서 열리는 대회에 나가는 3D 해양 레이싱 게임. 실제 지도로 만든 항구를 달려 배를 사고, 강화하고, 꾸며 보세요.",
   "A 3D sea racing game where you raise a jet ski and powerboat racer and enter races held in ports around the world. Ride through ports built from real maps, then buy, upgrade and decorate your boats."),
  ("swell-racing-card","50% 50%","세계의 항구를 달리는 제트스키 레이싱","Jet ski racing across the world’s ports","스웰 레이싱 게임 화면","SWELL Racing gameplay")),
 ("shooters","shooters","슈터스","Shooters",None,"shooters-card","adventure",
  (["레이싱", "3D", "우주"],["Racing", "3D", "Space"]),
  ("달에서 명왕성까지, 천체 7곳의 트랙을 로버로 달리는 3D 우주 레이싱·탐사 게임. 나라별 로버를 골라 경주하고 낯선 천체를 탐사해 보세요.",
   "A 3D space racing and exploration game where you drive rovers on tracks across seven worlds, from the Moon to Pluto. Pick a national rover, race and explore unfamiliar worlds."),
  ("shooters-card","50% 50%","달에서 명왕성까지 달리는 로버 레이싱","Rover racing from the Moon to Pluto","슈터스 게임 화면","Shooters gameplay")),
 ("magic-adventure","magic-adventure","매직 어드벤처","Magic Adventure",None,"magic-adventure-card","defense",
  (["액션", "1인칭", "마법"],["Action", "First person", "Magic"]),
  ("황혼의 폐허를 지키는 마법사가 되어 화염구, 번개, 서리 마법으로 몰려오는 적을 막아 내는 1인칭 액션 게임. 로우폴리와 픽셀 화면이 어우러진 세계를 누벼 보세요.",
   "A first-person action game where you guard the ruins at dusk as a mage, stopping waves of enemies with fireballs, lightning and frost. Roam a world of low-poly shapes and pixel rendering."),
  ("magic-adventure-card","50% 50%","황혼의 폐허를 지키는 1인칭 마법사","A first-person mage guarding the ruins at dusk","매직 어드벤처 스토어 배너","Magic Adventure store banner")),
 ("pixel-car-crush","pixel-car-crush","픽셀 카 크러시","Pixel Car Crush",None,"pixel-car-crush-card","idle",
  (["아케이드", "픽셀", "자동차"],["Arcade", "Pixel art", "Cars"]),
  ("미니 자동차로 넓은 맵을 범퍼카처럼 달리며 부딪혀 재화를 모으는 픽셀 아케이드 게임. 모은 재화로 더 강한 차를 사서 다음 지역에 도전하세요.",
   "A pixel arcade game where a mini car roams a wide map like a bumper car, earning money with every crash. Buy stronger cars and take on the next area."),
  ("pixel-car-crush-card","50% 50%","부딪힐수록 강해지는 픽셀 범퍼카","Pixel bumper cars that grow with every crash","픽셀 카 크러시 스토어 배너","Pixel Car Crush store banner")),
 ("marine-salvage","marine-salvage","보물선 탐험","Marine Salvage",None,"marine-salvage-card","adventure",
  (["탐사", "3D", "심해"],["Exploration", "3D", "Deep sea"]),
  ("잠수정을 타고 심해로 내려가 가라앉은 배의 화물을 로봇팔로 건져 올리는 탐사 게임. 점으로 그린 바닷속에서 의뢰를 해결하고 잠수정을 정비해 더 깊이 내려가 보세요.",
   "An exploration game where you dive in a submersible and lift cargo from sunken ships with a robot arm. Take on jobs in a sea drawn with dots, then upgrade your sub to go deeper."),
  ("marine-salvage-card","50% 50%","심해에서 화물을 건져 올리는 잠수정 탐사","Submersible salvage in the deep sea","보물선 탐험 스토어 배너","Marine Salvage store banner")),
 ("riding-after-work","riding-after-work","퇴근 후 라이딩","Riding After Work",None,"riding-after-work-card","idle",
  (["라이딩", "3D", "힐링"],["Riding", "3D", "Relaxing"]),
  ("퇴근길 도심부터 새벽 해안까지, 비에 젖은 3D 밤거리를 혼자 달리는 바이크 라이딩 게임. 달릴수록 새 바이크와 지도가 열립니다.",
   "Ride alone through rain-soaked 3D night streets, from the downtown commute to the coast at dawn. The more you ride, the more bikes and maps you unlock."),
  ("riding-after-work-card|riding-after-work-card-en","50% 50%","밤거리를 달리는 솔로 바이크 라이딩","Solo bike rides through the night city","퇴근 후 라이딩 스토어 배너","Riding After Work store banner")),
 ("mega-mechanic","mega-mechanic","메가 메카닉","Mega Mechanic",None,"mega-mechanic-card","defense",
  (["액션", "메카닉", "복셀"],["Action", "Mecha", "Voxel"]),
  ("조종석에 앉아 거대 메카닉을 직접 몰고 싸우는 복셀 액션 게임. 레이저와 캐논을 골라 쏘고, 기체 상태를 살피며 몰려오는 적 기체를 격파하세요.",
   "A voxel action game where you pilot a giant mech from the cockpit. Fire lasers and cannons, watch your hull and heat, and take down the enemy machines coming at you."),
  ("mega-mechanic-card|mega-mechanic-card-en","50% 50%","조종석에서 싸우는 복셀 메카닉 액션","Voxel mech combat from the cockpit","메가 메카닉 게임 화면","Mega Mechanic gameplay")),
 ("bloom","bloom-and-wishes","블룸 앤 위시스","Bloom &amp; Wishes",None,"bloom-card","idle",
  (["육성", "힐링", "정원"],["Growth", "Relaxing", "Garden"]),
  ("씨앗 온실에서 꽃을 키우고 정령의 주문을 들어주며 정원을 넓혀 가는 수채화 정원 게임. 전시회를 열고 온실을 꾸며 별빛 유리궁까지 키워 보세요.",
   "A watercolor garden game where you grow flowers in a seed greenhouse and fulfil the spirits’ wishes. Hold exhibitions, decorate, and grow your greenhouse into a starlit glass palace."),
  ("bloom-card","50% 50%","정령과 함께 가꾸는 수채화 온실","A watercolor greenhouse tended with spirits","블룸 앤 위시스 게임 화면","Bloom &amp; Wishes gameplay")),
 ("perfect-storm","perfect-storm","퍼펙트 스톰","Perfect Storm",None,"perfect-storm-card","adventure",
  (["구조", "3D", "바다"],["Rescue", "3D", "Sea"]),
  ("폭풍이 몰아치는 밤바다에서 해난구조대가 되어 임무를 수행하는 3D 게임. 헬기 구조와 침몰선 수색, 킹크랩 조업과 폭풍 속 낚시로 자금을 모아 구조대를 키워 보세요.",
   "A 3D game where you run a sea rescue team on a stormy night sea. Fly helicopter rescues, search sinking ships, and fund your team with crab fishing and fishing in the storm."),
  ("perfect-storm-card","50% 50%","폭풍 속 밤바다의 해난구조대","A sea rescue team in the night storm","퍼펙트 스톰 게임 화면","Perfect Storm gameplay")),
 ("wipers","wipers","와이퍼스","Wipers",None,"wipers-card","idle",
  (["시뮬레이션", "3D", "힐링"],["Simulation", "3D", "Relaxing"]),
  ("로프에 매달려 고층 빌딩 유리창을 닦는 1인 게임. 물을 묻히고 스퀴지로 당기고 모서리를 훔치며, 실제 지도로 만든 40개 도시의 빌딩을 아침부터 야간까지 닦아 보세요.",
   "A solo game about cleaning skyscraper windows while hanging from a rope. Wet the glass, pull the squeegee and wipe the edges on towers in 40 cities built from real maps, from morning to night."),
  ("wipers-card","50% 50%","로프에 매달려 닦는 고층 유리창","Skyscraper windows, cleaned from a rope","와이퍼스 게임 화면","Wipers gameplay")),
 ("back-to-the-sf","back-to-the-sf","백 투 더 SF","Back to the SF",None,"back-to-the-sf-card","defense",
  (["슈팅", "1인칭", "SF"],["Shooter", "First person", "Sci-fi"]),
  ("고리 두른 행성이 뜬 세계에 떨어진 청부업자가 되어 다섯 대륙을 누비는 1인칭 슈팅 게임. 총을 모으고 던전 끝의 심장을 거둬, 첨탑 꼭대기의 문으로 돌아가세요.",
   "A first-person shooter where a hired gun is dropped into a world under a ringed planet. Cross five continents, collect guns, take the heart at the end of each dungeon and return through the gate atop the spire."),
  ("back-to-the-sf-card","50% 50%","낯선 행성에 떨어진 1인칭 슈팅","A first-person shooter on a strange world","백 투 더 SF 게임 화면","Back to the SF gameplay")),
 ("cruise-manager","cruise-manager","크루즈 지배인","Cruise Manager",None,"cruise-manager-card","adventure",
  (["시뮬레이션", "3D", "여행"],["Simulation", "3D", "Travel"]),
  ("부산을 출발해 제주, 후쿠오카, 오키나와를 도는 3D 크루즈 여행 시뮬레이터. 배 안을 자유롭게 돌아다니며 활동을 즐기고, 항해 중 폭풍도 겪어 보세요.",
   "A 3D cruise travel simulator that sails from Busan to Jeju, Fukuoka and Okinawa. Wander the ship freely, enjoy the activities on board and ride out a storm at sea."),
  ("cruise-manager-card|cruise-manager-card-en","50% 50%","부산에서 떠나는 3D 크루즈 여행","A 3D cruise setting sail from Busan","크루즈 지배인 스토어 배너","Cruise Manager store banner")),
 ("lucky-pirate","lucky-pirate","럭키 파이레트","Lucky Pirate","lucky-pirate-icon-s","lucky-pirate-card","adventure",
  (["수집형 RPG","자동 전투","해적 모험"],["Collection RPG","Auto battle","Pirate adventure"]),
  ("보물선을 찾아 떠난 해적 선장의 항해. 선박 텔레그래프 레버를 당겨 카드를 뽑고, 항해 중 만난 동료들을 전장에 세우는 자동 전투 수집형 RPG.",
   "The voyage of a pirate captain in search of a treasure ship. Pull the ship's telegraph lever to draw cards and send the companions you meet into auto battles."),
  ("lucky-pirate-card","50% 50%","레버를 당겨 동료를 부르는 해적 RPG","A pirate RPG where a lever calls your crew","럭키 파이레트 스토어 배너","Lucky Pirate store banner")),
]
# 출시된 게임의 Google Play 주소 (게임 id 기준). 출시할 때마다 여기에 추가한다
STORE = {
    "drone-idle": "https://play.google.com/store/apps/details?id=com.strophic.droneops",
    "mars": "https://play.google.com/store/apps/details?id=com.strophic.marsescape",
    "catapult": "https://play.google.com/store/apps/details?id=com.geminipia.catapultidle",
    "cat": "https://play.google.com/store/apps/details?id=com.geminipia.catdetective",
    "drone-storm": "https://play.google.com/store/apps/details?id=com.geminipia.dronestorm",
    "fireworks": "https://play.google.com/store/apps/details?id=com.strophic.fireworks",
    "silver-route": "https://play.google.com/store/apps/details?id=com.strophic.silverroute",
    "storm-arrow": "https://play.google.com/store/apps/details?id=com.strophic.stormarrow",
}
# 인앱결제가 있는 게임(폴더 이름): 카드에 결제·환불 안내 링크를 붙인다
IAP = {"catapult-idle", "drone-storm-defense", "silver-route", "mukmul-match", "storm-arrow", "drone-idle", "fireworks-idle", "lucky-pirate", "aica-metal-war", "sim-defense", "deep-space-adventure", "swell-racing", "shooters", "magic-adventure", "pixel-car-crush", "marine-salvage", "riding-after-work", "mega-mechanic", "bloom-and-wishes", "perfect-storm", "wipers", "back-to-the-sf", "cruise-manager"}
# 사업자 정보 (하단 표시)
BIZ = {"name": "G&amp;C Company", "owner": "최재현", "reg": "214-15-29560", "sales": "제2021-화성봉담-0002호"}
ORDER = ["cat","bakery","catapult","drone-storm","silver-route","match","storm-arrow","drone-idle","mars","fireworks","hamdoku","aica","simdefense","deep-space-adventure","swell-racing","shooters","magic-adventure","pixel-car-crush","marine-salvage","riding-after-work","mega-mechanic","bloom","perfect-storm","wipers","back-to-the-sf","cruise-manager","lucky-pirate"]
# 맨 위: 앞세울 게임(적은 순서대로) → 나머지 출시 게임 → 나머지 개발 중인 게임 → 맨 아래 고정. 같은 묶음 안에서는 기존 순서 유지
TOP = ["perfect-storm", "wipers", "back-to-the-sf", "cruise-manager", "deep-space-adventure", "swell-racing", "shooters", "riding-after-work", "mega-mechanic",
       "magic-adventure", "lucky-pirate", "marine-salvage", "simdefense", "aica", "hamdoku", "mars", "drone-idle", "storm-arrow", "silver-route"]
BOTTOM = ["bakery", "bloom"]
ORDER.sort(key=lambda i: (0, TOP.index(i)) if i in TOP else (3, BOTTOM.index(i)) if i in BOTTOM else (1, 0) if i in STORE else (2, 0))
G.sort(key=lambda g: ORDER.index(g[0]))
EMAIL = "strophicgames@gmail.com"

ICON = {
 "art": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 1 0 0 18c1.2 0 2-.8 2-1.9 0-.5-.2-.9-.5-1.3-.3-.4-.5-.8-.5-1.3 0-1 .9-1.9 2-1.9h2.2A3.8 3.8 0 0 0 21 10.800C21 6.5 17 3 12 3Z"/><circle cx="7.5" cy="11" r="1.2"/><circle cx="10" cy="7.3" r="1.2"/><circle cx="14.5" cy="7.3" r="1.2"/><circle cx="17" cy="10.8" r="1.2"/></svg>',
 "play": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="7" width="19" height="11" rx="5.5"/><path d="M7 11v3M5.5 12.500h3"/><circle cx="15.5" cy="11.5" r=".9"/><circle cx="18" cy="13.5" r=".9"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7.5 8 6 8-6"/></svg>',
}


def build(prefix):
    by = {g[0]: g for g in G}
    slides = thumbs = ""
    for n, i in enumerate(ORDER):
        g = by[i]; img, pos, tko, ten, ako, aen = g[9]
        lazy = "" if n == 0 else ' loading="lazy"'
        ko_img, _, en_img = img.partition("|")
        if en_img:
            pic = f'<img class="ko" src="{prefix}images/{ko_img}.webp" alt="{ako}" style="object-position:{pos}"{lazy}><img class="en" src="{prefix}images/{en_img}.webp" alt="{aen}" style="object-position:{pos}" loading="lazy">'
        else:
            pic = f'<img src="{prefix}images/{ko_img}.webp" alt="{ako} · {aen}" style="object-position:{pos}"{lazy}>'
        img = ko_img
        slides += f'''        <figure class="slide"><div class="shot">{pic}</div><figcaption><div><b>{T(g[2], g[3])}</b><span>{T(tko, ten)}</span></div><a href="#g-{i}">{T("게임 소개", "View game")}</a></figcaption></figure>\n'''
        thumbs += f'''<button type="button" aria-label="{g[2]} · {g[3]}"><img src="{prefix}images/{img}.webp" alt="" style="object-position:{pos}" loading="lazy"></button>'''
    cards = ""
    for i, d, ko, en, ic, card, cat, tags, desc, sc in G:
        icon = f'<img class="gi" src="{prefix}images/{ic}.webp" alt="" width="48" height="48" loading="lazy">' if ic else ""
        tg = "".join(f"<span>{T(a, b)}</span>" for a, b in zip(*tags))
        store = f'<a class="store" href="{STORE[i]}" target="_blank" rel="noopener">{T("Google Play에서 받기", "Get it on Google Play")}</a>' if i in STORE else ""
        pay = f'<a href="{prefix}payment.html">{T("결제·환불·이용 제한", "Refunds &amp; sanctions") if d in IAP else T("이용 제한 안내", "Sanctions")}</a>'
        cards += f'''    <article class="game" id="g-{i}" data-cat="{cat}">
      <div class="pic"><img src="{prefix}images/{card}.webp" alt="" loading="lazy"></div>
      <div class="txt">
        <h3>{icon}<span>{T(ko, en)}<small>{T(en, ko)}</small></span></h3>
        <div class="tags">{tg}</div>
        <p>{T(desc[0], desc[1])}</p>
        <div class="links">{store}<a href="{prefix}{d}/privacy.html">{T("개인정보처리방침", "Privacy Policy")}</a><a href="{prefix}{d}/delete-data.html">{T("계정·데이터 삭제", "Delete data")}</a>{pay}</div>
      </div>
    </article>
'''
    filt = "".join(f'<button type="button" data-cat="{c}"{" class=\"on\"" if c == "all" else ""} aria-pressed="{"true" if c == "all" else "false"}">{T(k, e)}<i>{len(G) if c == "all" else sum(1 for g in G if g[6] == c)}</i></button>' for c, k, e in CATS)
    home = prefix or "./"
    return f'''<!doctype html>
<html lang="ko" data-lang="ko">
<head>
<meta charset="utf-8">
<meta name="google-site-verification" content="qZT_7Kr7-ZET0MWVyPE2yGwUlXHmtmTPAj5OZq5aGUo" />
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>strophicgames — 쉽고 가볍게 즐기는 모바일 게임</title>
<meta name="description" content="strophicgames — 쉽고 가볍게 즐기는 모바일 게임을 만드는 인디 게임 스튜디오 · Indie studio making easy, cozy mobile games">
<meta property="og:type" content="website">
<meta property="og:title" content="strophicgames">
<meta property="og:description" content="쉽고 가볍게 즐기는 포근한 모바일 게임 · Easy, cozy mobile games">
<meta property="og:image" content="https://geminipia.github.io/strophicgames/images/chapter1.webp">
<meta name="theme-color" content="#ffffff">
{"<meta name=\"robots\" content=\"noindex\">" if prefix else ""}
<link rel="icon" href="{prefix}images/mukmul-icon.webp">
<link rel="stylesheet" href="{prefix}site.css">
</head>
<body class="home">
<a class="skip" href="#games">{T("게임 목록으로 건너뛰기", "Skip to games")}</a>
<header class="top"><div class="in">
  <a class="brand" href="{home}"><img src="{prefix}images/mukmul-icon.webp" alt="">strophicgames</a>
  <nav><a href="#games">{T("게임", "Games")}</a><a href="#about">{T("소개", "About")}</a><a href="#contact">{T("문의", "Contact")}</a></nav>
  <div class="langs" role="group" aria-label="Language"><button type="button" data-l="ko" lang="ko">한국어</button><button type="button" data-l="en" lang="en">EN</button></div>
</div></header>

<section class="hero"><div class="wrap">
  <div class="say">
    <span class="kicker">{T("인디 게임 스튜디오", "Indie game studio")}</span>
    <h1>{T("쉽고 가볍게 즐기는<br><em>포근한 모바일 게임</em>", "Easy to pick up,<br><em>cozy mobile games</em>")}</h1>
    <div class="side"><p>{T("귀여운 캐릭터부터 드론, 로봇 메카닉까지.<br>아기자기한 손맛, 짬짬이 가볍게 즐기는 게임을 만들어요.", "From cute characters to drones and robot mechs.<br>We make charming games you can enjoy in short breaks.")}</p>
    <div class="btns"><a class="btn main" href="#games">{T("게임 보기", "See the games")}</a><a class="btn" href="#about">{T("스튜디오 소개", "About the studio")}</a></div></div>
  </div>
  <div class="show">
    <div class="reel" id="reel" role="region" aria-roledescription="carousel" aria-label="게임 주요 장면 · Game scenes">
      <div class="track" tabindex="0">
{slides}      </div>
      <button class="nav prev" type="button" aria-label="이전 장면 · Previous">‹</button>
      <button class="nav next" type="button" aria-label="다음 장면 · Next">›</button>
    </div>
    <div class="thumbs" id="thumbs">{thumbs}</div>
  </div>
</div></section>

<section class="sec" id="games">
  <div class="sechead">
    <div><h2 class="title">{T("게임", "Games")}</h2>
    <p class="lead">{T("출시한 게임과 지금 만들고 있는 게임들이에요.", "Games we have released and games we are making now.")}</p></div>
    <div class="filter" id="filter" role="group" aria-label="장르 · Genre">{filt}</div>
  </div>
  <div class="games">
{cards}  </div>
</section>

<section class="about" id="about"><div class="in">
  <h2 class="title">{T("스튜디오 소개", "About the studio")}</h2>
  <p class="lead">{T("strophicgames는 누구나 쉽게 시작하고, 잠깐만 해도 즐거운 게임을 목표로 해요.", "strophicgames aims for games anyone can start easily and enjoy even in a few minutes.")}</p>
  <div class="cols">
    <div><span class="ic">{ICON["art"]}</span><h3>{T("아기자기한 그림", "Charming art")}</h3><p>{T("수채화처럼 부드러운 먹물 탐정의 이야기부터 픽셀 도트의 중독성 있는 재미, 전략이 필요한 SF 세계까지 담아요.", "From the soft, watercolor-like stories of Detective Mukmul to addictive pixel art and strategic sci-fi worlds.")}</p></div>
    <div><span class="ic">{ICON["play"]}</span><h3>{T("짬짬이 즐기는 재미", "Fun in short breaks")}</h3><p>{T("복잡한 설명 없이 바로 시작하고, 잠깐만 해도 성장이 느껴지는 게임을 만들어요.", "Games you can start without long explanations and feel progress in even after a short session.")}</p></div>
    <div><span class="ic">{ICON["mail"]}</span><h3>{T("귀 기울이는 개발", "We listen")}</h3><p>{T("플레이해 주신 분들의 의견을 읽고 더 재미있는 게임으로 다듬어 갈게요.", "We read what players tell us and keep polishing the games.")}</p></div>
  </div>
</div></section>

<section class="contact" id="contact"><div class="in">
  <div><h2 class="title">{T("문의", "Contact")}</h2><p>{T("게임에 대한 의견, 오류 제보, 제휴 문의 모두 환영이에요.", "Feedback, bug reports and business inquiries are all welcome.")}</p></div>
  <a class="btn main" href="mailto:{EMAIL}">{EMAIL}</a>
</div></section>

<footer class="site"><span>© strophicgames</span><nav><a href="#games">{T("게임", "Games")}</a><a href="#about">{T("소개", "About")}</a><a href="{prefix}payment.html">{T("환불·이용 제한 안내", "Refunds &amp; sanctions")}</a><a href="mailto:{EMAIL}">{T("문의", "Contact")}</a></nav>
  <p class="biz">{T(f'상호 {BIZ["name"]} · 대표자 {BIZ["owner"]} · 사업자등록번호 {BIZ["reg"]} · 통신판매업 신고번호 {BIZ["sales"]}', f'Company: {BIZ["name"]} · Representative: {BIZ["owner"]} · Business registration no.: {BIZ["reg"]} · Mail-order business report no.: {BIZ["sales"]}')}<br>{T("문의", "Contact")} {EMAIL}</p></footer>
<script>
(function () {{
  var KEY = 'site-lang', root = document.documentElement, btns = document.querySelectorAll('.langs button');
  function apply(l, save) {{
    root.setAttribute('data-lang', l); root.lang = l;
    btns.forEach(function (b) {{ b.setAttribute('aria-pressed', b.dataset.l === l); }});
    document.title = l === 'en' ? 'strophicgames — Easy, cozy mobile games' : 'strophicgames — 쉽고 가볍게 즐기는 모바일 게임';
    document.querySelectorAll('.game .links a:not(.store)').forEach(function (a) {{ a.hash = l; }});
    if (save) try {{ localStorage.setItem(KEY, l); }} catch (e) {{}}
  }}
  var l = null; try {{ l = localStorage.getItem(KEY); }} catch (e) {{}}
  if (l !== 'ko' && l !== 'en') l = (navigator.language || '').toLowerCase().indexOf('ko') === 0 ? 'ko' : 'en';
  btns.forEach(function (b) {{ b.addEventListener('click', function () {{ apply(b.dataset.l, true); }}); }});
  apply(l, false);
}})();
(function () {{
  var reel = document.getElementById('reel'); if (!reel) return;
  var track = reel.querySelector('.track'), slides = reel.querySelectorAll('.slide'), thumbs = document.querySelectorAll('#thumbs button');
  var i = 0, timer = null, calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function mark(n) {{
    i = n;
    thumbs.forEach(function (t, k) {{ t.classList.toggle('on', k === n); t.setAttribute('aria-current', k === n); }});
    var t = thumbs[n], box = t && t.parentNode;
    if (box && box.scrollWidth > box.clientWidth) box.scrollTo({{ left: t.offsetLeft - (box.clientWidth - t.offsetWidth) / 2, behavior: calm ? 'auto' : 'smooth' }});
  }}
  function go(n) {{ n = (n + slides.length) % slides.length; track.scrollTo({{ left: n * track.clientWidth, behavior: calm ? 'auto' : 'smooth' }}); mark(n); }}
  function start() {{ stop(); if (!calm) timer = setInterval(function () {{ go(i + 1); }}, 5000); }}
  function stop() {{ if (timer) {{ clearInterval(timer); timer = null; }} }}
  var raf = 0;
  track.addEventListener('scroll', function () {{ cancelAnimationFrame(raf); raf = requestAnimationFrame(function () {{ var n = Math.round(track.scrollLeft / track.clientWidth); if (n !== i) mark(n); }}); }});
  thumbs.forEach(function (t, k) {{ t.addEventListener('click', function () {{ go(k); start(); }}); }});
  reel.querySelector('.prev').addEventListener('click', function () {{ go(i - 1); start(); }});
  reel.querySelector('.next').addEventListener('click', function () {{ go(i + 1); start(); }});
  track.addEventListener('keydown', function (e) {{
    if (e.key === 'ArrowLeft') {{ go(i - 1); start(); e.preventDefault(); }}
    if (e.key === 'ArrowRight') {{ go(i + 1); start(); e.preventDefault(); }}
  }});
  var show = reel.parentNode;
  ['mouseenter', 'focusin', 'touchstart'].forEach(function (ev) {{ show.addEventListener(ev, stop, {{ passive: true }}); }});
  ['mouseleave', 'focusout', 'touchend'].forEach(function (ev) {{ show.addEventListener(ev, start, {{ passive: true }}); }});
  document.addEventListener('visibilitychange', function () {{ document.hidden ? stop() : start(); }});
  window.addEventListener('resize', function () {{ track.scrollTo({{ left: i * track.clientWidth }}); }});
  mark(0); start();
}})();
(function () {{
  var box = document.getElementById('filter'); if (!box) return;
  var btns = box.querySelectorAll('button'), cards = document.querySelectorAll('.games .game');
  btns.forEach(function (b) {{
    b.addEventListener('click', function () {{
      var c = b.dataset.cat;
      btns.forEach(function (x) {{ var on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); }});
      cards.forEach(function (g) {{ g.hidden = c !== 'all' && g.dataset.cat !== c; }});
    }});
  }});
  document.querySelectorAll('.reel figcaption a').forEach(function (a) {{ a.addEventListener('click', function () {{ btns[0].click(); }}); }});
}})();
</script>
</body>
</html>
'''


if __name__ == "__main__":
    out, prefix = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(build(prefix))
    print("built", os.path.join(out, "index.html"))
