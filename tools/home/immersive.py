#!/usr/bin/env python3
"""몰입형(3D 스크롤) 시안 페이지 생성.  Usage: python3 tools/home/immersive.py preview
   게임 목록과 문구는 build.py 의 것을 그대로 쓴다."""
import os, sys, json, html
sys.path.insert(0, os.path.dirname(__file__))
from build import G, ORDER, CATS, ICON, EMAIL, T

ACCENT = {"cat": "#f2a24a", "bakery": "#ff8f5a", "catapult": "#6cc36a", "drone-storm": "#f0b03c", "silver-route": "#f3a58a", "match": "#ffb347",
          "storm-arrow": "#a56bff", "drone-idle": "#3fd0e0", "mars": "#ff5a36", "fireworks": "#ffd447", "fantasy-arena": "#4f8dff"}
P = "../"
# 메인 페이지에는 아직 없고 시안에만 넣는 새 게임: (id, 한글, 영문, 장르, 태그, 소개, 한 줄 소개, 대표 색)
EXTRA = [
 ("hamdoku", "냥도쿠", "Nyangdoku", "puzzle", (["스도쿠", "퍼즐", "고양이"], ["Sudoku", "Puzzle", "Cats"]),
  ("고양이들과 함께 푸는 숫자 스도쿠. 방을 하나씩 풀어 가며 냥냥 하우스를 꾸며 보세요.", "Number sudoku with a house full of cats. Clear rooms one by one and decorate the cat house."),
  ("고양이와 함께 푸는 숫자 스도쿠", "Sudoku with a house full of cats"), "#ff8fb8"),
 ("gears", "기어즈", "Gears", "puzzle", (["메카 대전", "퍼즐", "픽셀"], ["Mecha duel", "Puzzle", "Pixel art"]),
  ("바람과 거리, 지형을 읽고 변수를 조율해 마지막 한 발로 승부하는 픽셀 메카 대전 퍼즐.", "A pixel mecha duel puzzle: read the wind, range and terrain, tune the variables and settle it with one last shot."),
  ("한 발로 끝내는 메카 대전 퍼즐", "A mecha duel decided by one shot"), "#ffb23e"),
 ("runner", "런 아이들", "Run Idle", "idle", (["라이딩", "복셀", "힐링"], ["Riding", "Voxel", "Relaxing"]),
  ("퇴근길 도심부터 새벽 해안까지, 복셀로 그린 밤거리를 혼자 달리는 바이크 라이딩 게임.", "Ride alone through voxel night streets, from the downtown commute to the coast at dawn."),
  ("밤거리를 달리는 솔로 바이크 라이딩", "Solo night rides on a voxel bike"), "#35d0c0"),
 ("simdefense", "심디펜스", "SimDefense", "defense", (["타워 디펜스", "전략", "SF"], ["Tower defense", "Strategy", "Sci-fi"]),
  ("기관총과 대포부터 레일건, 궤도 포격까지. 몰려오는 물량을 막아 내는 탑다운 타워 디펜스.", "From machine guns and cannons to railguns and orbital strikes: a top-down tower defense against massive waves."),
  ("몰려오는 물량을 막는 타워 디펜스", "Tower defense against massive waves"), "#7bd04a"),
 ("prime", "프라임 온라인", "Prime Online", "defense", (["SF 방어전", "전략", "영토 점령"], ["Sci-fi defense", "Strategy", "Territory"]),
  ("영웅을 직접 움직이며 육각 칸에 포탑과 채굴기를 세우고, 거점을 점령해 영토를 넓혀 가는 SF 방어전.", "Move your hero, build turrets and miners on hex tiles and capture bases to expand your territory in this sci-fi defense game."),
  ("영웅과 함께 영토를 넓히는 SF 방어전", "Expand your territory with a hero"), "#4aa8ff"),
]
LAST = "fantasy-arena"   # 개발 중인 판타지 아레나는 항상 맨 뒤
ASSETS = json.load(open(os.path.join(os.path.dirname(__file__), "scene_assets.json"), encoding="utf-8"))
PIX = {"gears", "storm-arrow", "drone-idle", "fireworks", "catapult", "mars", "silver-route", "fantasy-arena"}        # 도트 그림은 또렷하게 확대
DROP = {"bakery-main"}                            # 쓰지 않는 그림
MAIN = {"bakery": "bakery-s2"}                                       # 대표 캐릭터를 따로 지정
OPAQUE = {"fireworks-s3", "fireworks-s4", "fireworks-s5", "fireworks-s6"}   # 배경이 있는 그림은 판으로 보여 준다
SLOTS = [(2.6, -1.3, 1.3, 1.4), (-1.6, 1.6, -0.7, 1.2), (2.0, 1.7, -2.4, 1.3), (-3.3, -1.5, 1.7, 1.1), (4.2, 1.2, -0.9, 1.05), (-0.8, -1.9, 1.0, 0.9), (-4.4, 1.3, -3.0, 1.15)]


def layers(gid):
    """장면에 놓을 물체 목록: 게임 화면(판)과 캐릭터·스프라이트를 깊이가 다른 자리에 배치한다."""
    a = ASSETS[gid]
    src = lambda n: f"{P}images/scene/{n}.webp"
    out = []
    sprites = [x for x in a["sprites"] if x[0] not in DROP]
    main = a["main"] if a["main"] and a["main"][0] not in DROP else None
    if gid in MAIN:
        k = next(i for i, x in enumerate(sprites) if x[0] == MAIN[gid]); main = sprites.pop(k)
    screens = list(a["screens"])
    def plate(x, y, z, h, ry, s):
        land = s[1] > s[2]
        out.append({"t": "plate", "src": src(s[0]), "a": round(s[1] / s[2], 3), "x": x, "y": y, "z": z, "h": round(h * (0.62 if land else 1), 2), "ry": ry})
    if main:
        asp = main[1] / main[2]
        out.append({"t": "spr", "src": src(main[0]), "a": round(asp, 3), "x": 0.4, "y": -0.15, "z": 0, "h": round(min(4.3, 4.6 / asp), 2), "pix": gid in PIX})
        spots = [(-2.9, 0.15, -1.9, 3.9, 0.3), (3.5, 0.25, -3.3, 3.4, -0.32)]
    else:
        spots = [(0.3, 0.0, 0, 4.4, -0.12), (-3.0, 0.3, -2.3, 3.7, 0.32), (3.4, -0.2, -3.5, 3.3, -0.3)]
    for s, sp in zip(screens, spots):
        plate(*sp, s)
    for s, (x, y, z, h) in zip(sprites, SLOTS):
        if s[0] in OPAQUE:
            out.append({"t": "plate", "src": src(s[0]), "a": round(s[1] / s[2], 3), "x": x, "y": y, "z": z, "h": h, "ry": -0.15 if x > 0 else 0.15})
        else:
            out.append({"t": "spr", "src": src(s[0]), "a": round(s[1] / s[2], 3), "x": x, "y": y, "z": z, "h": h, "pix": gid in PIX})
    return html.escape(json.dumps(out, separators=(",", ":")), quote=True)


def page():
    by = {g[0]: g for g in G}
    n = len(ORDER)
    items = []
    for i in ORDER:
        g = by[i]
        img, pos, tko, ten, ako, aen = g[9]
        items.append({"id": i, "ko": g[2], "en": g[3], "tko": tko, "ten": ten, "tags": g[7], "still": img.partition("|")[0], "alt": ako, "color": ACCENT[i]})
    extras = [{"id": e[0], "ko": e[1], "en": e[2], "tko": e[6][0], "ten": e[6][1], "tags": e[4], "still": f"scene/{e[0]}-card", "alt": e[1], "color": e[7]} for e in EXTRA]
    k = next(n for n, x in enumerate(items) if x["id"] == LAST)
    items[k:k] = extras
    n = len(items)
    scenes = rail = ""
    for k, it in enumerate(items):
        tg = "".join(f"<span>{T(a, b)}</span>" for a, b in zip(*it["tags"]))
        scenes += f'''    <article class="scene" data-color="{it["color"]}" data-en="{it["en"]}" data-layers="{layers(it["id"])}" style="--c:{it["color"]}">
      <img class="still" src="{P}images/{it["still"]}.webp" alt="{it["alt"]}" loading="lazy">
      <p class="no"><b>{k + 1:02d}</b><i>/ {n:02d}</i></p>
      <h2>{T(it["ko"], it["en"])}</h2>
      <p class="sub">{T(it["en"], it["ko"])}</p>
      <p class="tagline">{T(it["tko"], it["ten"])}</p>
      <div class="tags">{tg}</div>
      <a class="cta" href="#g-{it["id"]}">{T("게임 소개", "View game")}<span aria-hidden="true">→</span></a>
    </article>
'''
        rail += f'<button type="button" style="--c:{it["color"]}" aria-label="{k + 1}. {it["ko"]} · {it["en"]}"><i>{k + 1:02d}</i></button>'
    cards = ""
    rows = [(i, d, ko, en, ic, card, cat, tags, desc, True) for i, d, ko, en, ic, card, cat, tags, desc, sc in G]
    k = next(n for n, x in enumerate(rows) if x[0] == LAST)
    rows[k:k] = [(e[0], None, e[1], e[2], None, f"scene/{e[0]}-card", e[3], e[4], e[5], False) for e in EXTRA]
    for i, d, ko, en, ic, card, cat, tags, desc, pol in rows:
        color = ACCENT.get(i) or next(e[7] for e in EXTRA if e[0] == i)
        if pol:
            links = f'<div class="links"><a href="{P}{d}/privacy.html">{T("개인정보처리방침", "Privacy Policy")}</a><a href="{P}{d}/delete-data.html">{T("계정·데이터 삭제", "Delete data")}</a></div>'
        else:
            links = f'<div class="links soon"><span>{T("개발 중", "In development")}</span></div>'
        icon = f'<img class="gi" src="{P}images/{ic}.webp" alt="" width="48" height="48" loading="lazy">' if ic else ""
        tg = "".join(f"<span>{T(a, b)}</span>" for a, b in zip(*tags))
        cards += f'''    <article class="game" id="g-{i}" data-cat="{cat}" style="--c:{color}">
      <div class="pic"><img src="{P}images/{card}.webp" alt="" loading="lazy"></div>
      <div class="txt">
        <h3>{icon}<span>{T(ko, en)}<small>{T(en, ko)}</small></span></h3>
        <div class="tags">{tg}</div>
        <p>{T(desc[0], desc[1])}</p>
        {links}
      </div>
    </article>
'''
    filt = "".join(f'<button type="button" data-cat="{c}"{" class=\"on\"" if c == "all" else ""} aria-pressed="{"true" if c == "all" else "false"}">{T(k, e)}<i>{len(G) + len(EXTRA) if c == "all" else sum(1 for g in G if g[6] == c) + sum(1 for e in EXTRA if e[3] == c)}</i></button>' for c, k, e in CATS)
    return f'''<!doctype html>
<html lang="ko" data-lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<title>strophicgames — 몰입형 시안</title>
<meta name="theme-color" content="#05060a">
<link rel="icon" href="{P}images/mukmul-icon.webp">
<link rel="stylesheet" href="immersive.css">
</head>
<body>
<a class="skip" href="#games">{T("게임 목록으로 건너뛰기", "Skip to games")}</a>
<header class="top">
  <a class="brand" href="./"><img src="{P}images/mukmul-icon.webp" alt="">strophicgames</a>
  <nav><a href="#games">{T("게임", "Games")}</a><a href="#about">{T("소개", "About")}</a><a href="#contact">{T("문의", "Contact")}</a></nav>
  <div class="langs" role="group" aria-label="Language"><button type="button" data-l="ko" lang="ko">한국어</button><button type="button" data-l="en" lang="en">EN</button></div>
</header>

<section class="stage" id="stage" style="--n:{n}" aria-label="게임 주요 장면 · Game scenes">
  <div class="pin" id="pin">
    <canvas id="gl" aria-hidden="true"></canvas>
    <div class="ghost" id="ghost" aria-hidden="true">strophicgames</div>
    <div class="fx" aria-hidden="true"></div>
    <div class="intro">
      <p class="kicker">{T("인디 게임 스튜디오", "Indie game studio")}</p>
      <h1>{T("쉽고 가볍게 즐기는<br><em>포근한 모바일 게임</em>", "Easy to pick up,<br><em>cozy mobile games</em>")}</h1>
      <p class="lede">{T("귀여운 캐릭터부터 드론, 로봇 메카닉까지.<br>아기자기한 손맛, 짬짬이 가볍게 즐기는 게임을 만들어요.", "From cute characters to drones and robot mechs.<br>We make charming games you can enjoy in short breaks.")}</p>
      <button type="button" class="hint" id="hint"><span>{T("스크롤해서 둘러보기", "Scroll to explore")}</span><i aria-hidden="true"></i></button>
    </div>
{scenes}    <nav class="rail" id="rail" aria-label="장면 이동 · Scenes">{rail}</nav>
    <a class="jump" href="#games">{T("게임 목록", "All games")}<span aria-hidden="true">↓</span></a>
  </div>
</section>

<main class="rest">
<section class="sec" id="games">
  <div class="sechead">
    <div><h2 class="title">{T("게임", "Games")}</h2><p class="lead">{T("지금 만들고 있는 게임들이에요.", "The games we are making now.")}</p></div>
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
  <a class="btn" href="mailto:{EMAIL}">{EMAIL}</a>
</div></section>
<footer class="site"><span>© strophicgames</span><nav><a href="#games">{T("게임", "Games")}</a><a href="#about">{T("소개", "About")}</a><a href="mailto:{EMAIL}">{T("문의", "Contact")}</a></nav></footer>
</main>
<script src="immersive.js"></script>
</body>
</html>
'''


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "preview"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(page())
    print("built", os.path.join(out, "index.html"))
