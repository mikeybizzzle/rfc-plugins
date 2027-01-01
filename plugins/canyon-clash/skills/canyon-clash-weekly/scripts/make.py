#!/usr/bin/env python3
"""Build the weekly Canyon Clash mail and images.

Usage: python3 make.py teams.json OUTPUT_DIR
       python3 make.py --setup OUTPUT_DIR   (leader guide only)
teams.json: {"teams": [{"team": 1, "time": "Fri, Jan 1, 18:00 Apocalypse Time", "players": {"A1": "Name", ... "D5": "Name"}}]}
"time" may be "" or left out. An empty or missing slot is shown as OPEN.
Writes team-N-mail.txt and canyon-clash-team-N-assignments.png per team, plus canyon-clash-how-we-win.png.
Roles are written in three places: mail(), assignments() and squad_setup(). Change all three.
Strategy wording is in mail() and how_we_win(). CORE lists the core team slots.
"""
import base64, html, json, random, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SLOTS = [q + str(i) for q in "ABCD" for i in range(1, 6)]
CORE = ["A1", "B1", "C1", "D1", "A2", "B2", "C2", "D2", "C3", "D3"]


def mail(team, time, T):
    L = lambda k, r: f"- [{k}] {T[k]} = {r}"
    out = [f"CANYON CLASH — TEAM {team} SETUP"] + ([time] if time else [])
    out += ["", "SUBS: Take the slot and role of the player you replace.", "",
      "🔴 LEFT MILITARY BASE", "", L("A1", "Defend"), L("A2", "Defend"),
      L("A3", "Start at Enemy Hive → Left Base when bases open (hold base during core)"), "",
      "🔵 BOTTOM MILITARY BASE", "", L("B1", "Defend"), L("B2", "Defend"),
      L("B3", "Start at Our Hive → Bottom Base when bases open (hold base during core)"), "",
      "🟡 ENEMY HIVE", "", L("C1", "Defend"), L("C2", "Defend"), L("A4", "Static"), L("A5", "Static"), "",
      "🟢 OUR HIVE", "", L("D1", "Defend"), L("D2", "Defend"), L("B4", "Static"), L("B5", "Static"), "",
      "🟣 BOSS AREA", "", L("C3", "Attack/Rotate"), L("D3", "Attack/Rotate"),
      L("C4", "Static"), L("D4", "Static"), L("C5", "Static"), L("D5", "Static"), "",
      "👹 BOSS #1 (5 MIN): OPTIONAL", "🔥 BOSS #2 (15 MIN): CRITICAL — +50% POINTS/SEC FOR 5 MIN", "👹 BOSS #3 (25 MIN): OPTIONAL", "",
      "🚨 DURING BOSS #2", "Base under pressure → Stay on Boss", "Base about to fall → SAVE THE BASE", "",
      "🟠 CORE TEAM", ""] + [f"- [{k}] {T[k]}" for k in CORE] + ["", "[A3] and [B3] stay at the bases", "",
      "🚛 CORE TRANSPORT", "", "- Stack on carrier", "- Follow the same route", "- Hide the carrier", "- Protect the carrier", "- Priority: Tank Power ≥ 6M", "",
      "8 PHASES", "", "1. Start", "2. Military Bases Open", "3. Boss Spawns", "4. Post-Boss Reset", "5. Core Preparation", "6. Core Fight", "7. Core Transport", "8. Final Sprint", "",
      "💣 PRIORITY", "", "1. Military Bases", "2. Boss #2", "3. Core / Transport", "",
      "📡 Teleport allowed with troops outside HQ.", "Heal 75–85 soldiers per batch.", "❌ Do not waste Speed-Ups."]
    return "\n".join(out) + "\n"


# ---------- drawing ----------
# Location colors match the mail: red, blue, yellow, green, purple. Orange is core.
R, B, Y, G, P, O, N = "#d2322a", "#2f7fd6", "#f2bd2a", "#3fae53", "#8b55d8", "#f08a1c", "#5b6478"
DARK = {"#f2bd2a", "#f08a1c"}  # badges that need dark text
INK, CREAM, GOLD = "#241008", "#f3eae0", "#ffd55a"
ic={'shield':'<path d="M24 4l17 6v13c0 11-7 18-17 21C14 41 7 34 7 23V10z"/>',
'hex':'<path d="M24 3l18 10.500v21L24 45 6 34.500v-21z"/>',
'people':'<circle cx="24" cy="14" r="8"/><path d="M10 44c0-12 6-18 14-18s14 6 14 18z"/><circle cx="8" cy="20" r="5"/><circle cx="40" cy="20" r="5"/><path d="M0 42c0-9 3-13 8-14l2 4c-3 3-4 6-4 10zM48 42c0-9-3-13-8-14l-2 4c3 3 4 6 4 10z"/>',
'skull':'<path fill-rule="evenodd" d="M24 4c12 0 19 8 19 18 0 6-3 10-7 13v8H12v-8c-4-3-7-7-7-13C5 12 12 4 24 4zM16 19a5.500 5.500 0 1 0 0 11 5.500 5.500 0 0 0 0-11zm16 0a5.500 5.500 0 1 0 0 11 5.500 5.500 0 0 0 0-11zM24 29l-3 6h6z"/>',
'warn':'<path fill-rule="evenodd" d="M24 4l22 39H2zM21.500 18l1 13h3l1-13zM24 34a3 3 0 1 0 0 6 3 3 0 0 0 0-6z"/>',
'star':'<path d="M24 3l6.500 14 15 1.800-11 10.400 3 15L24 36.700 10.500 44.200l3-15-11-10.400 15-1.800z"/>',
'cup':'<path d="M13 4h22v4h9c0 11-4 16-11 17-2 3-4 5-6 6v5h7v7H14v-7h7v-5c-2-1-4-3-6-6C8 24 4 19 4 8h9zm0 8H9c.5 4 2 7 4.500 8zm22 0h4c-.5 4-2 7-4.500 8z"/>'}


def svg(n, s=46, c="currentColor"):
    return f'<svg viewBox="0 0 48 48" width="{s}" height="{s}" fill="{c}" aria-hidden="true" style="flex-shrink:0">{ic[n]}</svg>'


def fg(c):
    return INK if c in DARK else "#ffffff"


def embers(n=70, w=1080, h=2600):
    rnd = random.Random(7)
    out = []
    for _ in range(n):
        x, y, r = rnd.randint(0, w), int(h * rnd.random() ** 1.5), rnd.uniform(1.5, 5)
        out.append(f'<ellipse cx="{x}" cy="{y}" rx="{r:.1f}" ry="{r * rnd.uniform(1.4, 3.4):.1f}" fill="{rnd.choice(["#ff9a3c", "#ffc46b", "#ff6a2a"])}" opacity="{rnd.uniform(.35, .95):.2f}" transform="rotate({rnd.randint(15, 60)} {x} {y})"/>')
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true" style="position:absolute;left:0;top:0;filter:drop-shadow(0 0 5px #ff7a2a)">{"".join(out)}</svg>'


def ridge(pts, c):
    return f'<path fill="{c}" d="M0 420L' + "L".join(f"{x} {y}" for x, y in pts) + 'L1080 420z"/>'


SKY = ('<svg viewBox="0 0 1080 420" width="1080" height="420" aria-hidden="true" style="position:absolute;left:0;top:0"><defs>'
       '<radialGradient id="glow" cx=".5" cy=".9" r=".7"><stop offset="0" stop-color="#ff8a3a" stop-opacity=".75"/><stop offset="1" stop-color="#ff5a1a" stop-opacity="0"/></radialGradient>'
       '<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-color="#2a0907" stop-opacity="0"/><stop offset="1" stop-color="#2a0907"/></linearGradient></defs>'
       '<rect width="1080" height="420" fill="url(#glow)"/>'
       + ridge([(0, 150), (60, 120), (190, 118), (215, 190), (250, 205), (270, 265), (420, 285), (600, 280), (800, 262), (822, 200), (860, 180), (880, 105), (1010, 100), (1080, 135)], "#7a2c17")
       + ridge([(0, 235), (95, 225), (120, 285), (240, 305), (420, 330), (660, 325), (850, 300), (950, 282), (975, 220), (1080, 212)], "#4c160d")
       + '<rect width="1080" height="420" fill="url(#fade)"/></svg>')


def scene(n):
    return "data:image/webp;base64," + base64.b64encode((HERE / f"assets/scenes/{n}.webp").read_bytes()).decode()


def art(n, w, y, right=0, fade=45):
    """A painted scene at the right of a header. w: width, y: which part shows (% from the top), fade: how far in it is solid (%).
    The scenes are 900px wide and drawn at 2x, so keep w at 450 or less or they look soft."""
    return f'<div style="position:absolute;top:0;bottom:0;right:{right}px;width:{w}px;background:url({scene(n)}) 50% {y}%/{w}px auto;-webkit-mask-image:linear-gradient(to right,transparent,#000 {fade}%)"></div>'


# Header title -> scenes as (name, width, y, right, fade). Change a header's title here too.
HEADER_ART = {
    "LEFT BASE": [("left", 250, 66)], "BOTTOM BASE": [("bottom", 230, 36)], "ENEMY HIVE": [("enemy", 235, 42)], "OUR HIVE": [("our", 240, 40)],
    "BOSS AREA": [("boss", 330, 26)], "CORE TEAM (10)": [("route", 250, 52, 190), ("core", 240, 45)],
    "START": [("our", 150, 42, -22, 50)], "BASES OPEN": [("left", 140, 68, -28, 55)], "BOSS SPAWNS": [("boss", 210, 30)],
    "POST-BOSS RESET": [("hospital", 150, 48, 0, 65)], "CORE PREP": [("route", 210, 30)], "CORE FIGHT": [("tanks", 230, 48)],
    "CORE TRANSPORT": [("truck", 170, 38, 0, 60)], "FINAL SPRINT": [("flag", 200, 42)],
    "BOSS #2: EMERGENCY RULES": [("boss", 330, 26)], "PRIORITY ORDER": [("bottom", 185, 36, 0, 55)], "KEY RULES": [("hospital", 230, 50)],
    # leader and player guides
    "Left Base + Enemy Hive": [("left", 190, 67, 172, 50), ("enemy", 190, 42, 0, 25)], "Bottom Base + Our Hive": [("bottom", 180, 40, 172, 40), ("our", 190, 42, 0, 25)],
    "Enemy Hive + Boss": [("enemy", 210, 42, 190), ("boss", 220, 28, 0, 30)], "Our Hive + Boss": [("our", 210, 42, 190), ("boss", 220, 28, 0, 30)],
    "Left Military Base": [("left", 300, 67)], "Bottom Military Base": [("bottom", 280, 38)], "Enemy Hive": [("enemy", 290, 42)], "Our Hive": [("our", 290, 42)], "Boss Area": [("boss", 310, 27)],
}


def header_art(t):
    return "".join(art(*a) for a in HEADER_ART.get(t, []))


def sky(h, *sides):
    """Canyon background, h pixels deep, with a painted scene in the left or right corner."""
    def corner(n, side, y):
        to = "right" if side == "left" else "left"
        return f'<div style="position:absolute;top:0;{side}:0;width:440px;height:{h}px;background:url({scene(n)}) 50% {y}%/440px auto;-webkit-mask-image:linear-gradient(to {to},#000 50%,transparent),linear-gradient(#000 60%,transparent);-webkit-mask-composite:source-in"></div>'
    return SKY + "".join(corner(*s) for s in sides)


FLAG, TOWER = ("flag", "left", 12), ("tower", "right", 22)


def wire():
    seg = "".join(f'<path d="M{x} 15q22 -11 45 0t45 0"/><path d="M{x} 15q22 11 45 0t45 0"/><path d="M{x + 36} 3l18 24M{x + 54} 3l-18 24"/>' for x in range(0, 1080, 90))
    return f'<svg viewBox="0 0 1080 30" width="1020" height="28" aria-hidden="true" style="display:block;margin:2px 0 0" fill="none" stroke="#b9aaa0" stroke-width="3" stroke-linecap="round">{seg}</svg>'


def ribbon(text):
    return f'''<div style="position:relative;height:132px">
<svg viewBox="0 0 1020 132" width="1020" height="132" aria-hidden="true" style="position:absolute;left:0;top:0"><defs><linearGradient id="rb" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#8a3518"/><stop offset=".5" stop-color="#cf7a35"/><stop offset="1" stop-color="#8a3518"/></linearGradient></defs>
<path fill="#6b2410" d="M0 30H120V128H0L34 79z"/><path fill="#6b2410" d="M1020 30H900V128H1020L986 79z"/><path fill="#35100a" d="M62 108L120 128V108zM958 108L900 128V108z"/>
<rect x="62" y="6" width="896" height="102" fill="url(#rb)"/><path stroke="#f3b36b" stroke-width="3" d="M62 9H958M62 105H958"/></svg>
<h1 class="os ol" style="position:absolute;left:62px;top:6px;width:896px;height:102px;margin:0;display:flex;align-items:center;justify-content:center;font-size:66px;line-height:1;color:{GOLD};white-space:nowrap">{text}</h1></div>'''


css = '''body{margin:0}
#root{position:relative;width:1080px;box-sizing:border-box;overflow:hidden;color:#f3eae0;font-family:'Barlow Condensed','Arial Narrow',sans-serif;font-variant-ligatures:none;font-feature-settings:'liga' 0,'calt' 0,'dlig' 0;
background:radial-gradient(900px 620px at 85% 4%,rgba(190,28,20,.55),transparent 70%),radial-gradient(900px 700px at 0% 0%,rgba(112,86,130,.6),transparent 70%),radial-gradient(900px 900px at 100% 55%,rgba(150,30,16,.38),transparent 70%),radial-gradient(900px 900px at 0% 85%,rgba(170,52,20,.34),transparent 70%),linear-gradient(#3b2233,#2a0907 420px,#1c0605)}
.os{font-family:'Oswald','Barlow Condensed',sans-serif;font-weight:700}
.ol{text-shadow:-3px -3px 0 #1d0804,3px -3px 0 #1d0804,-3px 3px 0 #1d0804,3px 3px 0 #1d0804,0 -4px 0 #1d0804,0 4px 0 #1d0804,-4px 0 0 #1d0804,4px 0 0 #1d0804,0 6px 6px rgba(0,0,0,.5)}
.card{display:flex;flex-direction:column;border:3px solid #f0a35c;box-shadow:0 0 0 2px #3a1208,0 8px 18px rgba(0,0,0,.45);background:rgba(16,5,4,.86)}
.hd{position:relative;overflow:hidden;display:flex;align-items:center;gap:20px;height:78px;padding-right:16px;border-bottom:3px solid #f0a35c;background:linear-gradient(90deg,rgba(44,14,6,.92) 0%,rgba(44,14,6,.72) 45%,rgba(44,14,6,.1) 85%),radial-gradient(300px 90px at 88% 30%,rgba(255,214,160,.55),transparent),linear-gradient(#d68c5c,#b9683c)}
.bg{position:relative;align-self:stretch;width:88px;display:flex;align-items:center;justify-content:center;clip-path:polygon(0 0,100% 0,86% 100%,0 100%);flex-shrink:0}
.bg:before{content:"";position:absolute;inset:0;background:linear-gradient(rgba(255,255,255,.35),rgba(255,255,255,0) 50%,rgba(0,0,0,.22))}
.bg>*{position:relative;margin-right:8px}
.tt{position:relative;font-size:41px;line-height:1;color:#fff;white-space:nowrap;flex-grow:1}
.bd{padding:14px 16px 16px;display:flex;flex-direction:column;gap:10px;flex-grow:1}
.pl{display:flex;align-items:center;gap:13px}
.k{width:68px;height:52px;border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:37px;font-weight:800;line-height:1;flex-shrink:0;box-shadow:inset 0 3px 0 rgba(255,255,255,.3),inset 0 -4px 0 rgba(0,0,0,.25)}
.nm{font-size:40px;font-weight:700;line-height:1.05;flex-grow:1;white-space:nowrap;min-width:0;overflow:hidden;padding:2px 0;color:#fff}
.ro{font-size:34px;font-weight:600;line-height:1.05;white-space:nowrap;color:#dccdbf}
.hot{color:#ffd55a}
.sub{background:rgba(240,163,92,.13);padding:10px 14px 12px;font-size:34px;font-weight:600;line-height:1.2;margin-top:2px;text-wrap:balance}
.sub b,.li b{font-weight:800;color:#ffd55a}
.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.li{display:flex;gap:12px;font-size:35px;font-weight:600;line-height:1.14}
.li:before{content:"";width:12px;height:12px;background:#f0a35c;transform:rotate(45deg);margin-top:14px;flex-shrink:0}
.g-panel{background:radial-gradient(500px 300px at 8% 18%,rgba(150,125,110,.22),transparent 70%),radial-gradient(600px 400px at 95% 70%,rgba(150,125,110,.2),transparent 70%),linear-gradient(#ddd6cf,#d3cbc4);border:4px solid #a89c92;box-shadow:0 0 0 3px #1a0f0c,0 14px 30px rgba(0,0,0,.6)}
.g-bar{height:98px;display:flex;align-items:center;justify-content:center;background:radial-gradient(420px 110px at 100% 60%,rgba(190,110,70,.5),transparent 75%),linear-gradient(#37312f,#231e1d);border-bottom:4px solid #171211}
.g-card{background:linear-gradient(#e6e0da,#ddd6d0);box-shadow:0 5px 7px rgba(60,40,30,.38)}
.g-head{position:relative;overflow:hidden;display:flex;align-items:stretch;height:90px;background:linear-gradient(90deg,#f3ead9,#f6efe4)}
.g-tag{position:relative;width:236px;display:flex;align-items:center;gap:12px;padding-left:20px;box-sizing:border-box;background:repeating-linear-gradient(115deg,rgba(255,255,255,.13) 0 14px,transparent 14px 34px),linear-gradient(#f9b044,#ee9a2a);clip-path:polygon(0 0,100% 0,calc(100% - 28px) 100%,0 100%);flex-shrink:0}
.g-let{font-size:80px;line-height:1;color:#ffd94a;text-shadow:-2px -2px 0 #fff,2px -2px 0 #fff,-2px 2px 0 #fff,2px 2px 0 #fff,0 -3px 0 #fff,0 3px 0 #fff,-4px 4px 0 #7a4312,4px 4px 0 #7a4312,0 6px 0 #7a4312,4px 0 0 #7a4312,-4px 0 0 #7a4312}
.g-sq{font-size:42px;font-weight:800;color:#5a2a12}
.g-ttl{position:relative;display:flex;align-items:center;padding-left:16px;font-size:42px;font-weight:800;color:#3d2115;white-space:nowrap}
.s-row{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;padding:16px 14px 0}
.s-c{display:flex;flex-direction:column;border:3px solid #2a2326;box-shadow:0 4px 5px rgba(40,25,18,.4);min-height:232px}
.s-c>div{padding:8px 9px 10px 11px}.s-g{flex:1}
.s-top{display:flex;justify-content:space-between;align-items:center}
.s-k{font-size:50px;line-height:1.1}.s-r{font-size:35px;font-weight:800}
.s-p{font-size:31.5px;font-weight:800;line-height:1.08;white-space:nowrap}
.s-a{font-size:29px;font-weight:700;line-height:1.1;margin-top:5px;white-space:nowrap}
.s-c>.s-core{background:#f08a1c;color:#241008;border-top:3px solid #2a2326;font-size:31px;font-weight:800;line-height:1;padding:7px 10px 9px;white-space:nowrap}
.s-n{padding:12px 18px 15px;font-size:36px;font-weight:600;line-height:1.22;color:#2b2a3a}.s-n b{font-weight:800;color:#a8400c}
.p-tag{position:relative;width:128px;display:flex;align-items:center;justify-content:center;padding-right:16px;box-sizing:border-box;clip-path:polygon(0 0,100% 0,calc(100% - 26px) 100%,0 100%);flex-shrink:0}
.p-row{display:flex;align-items:center;gap:20px;padding:14px 16px 15px}.p-row+.p-row{border-top:3px solid #b9aea5}
.p-ks{width:196px;display:flex;flex-wrap:wrap;gap:8px;flex-shrink:0}
.p-k{width:94px;height:66px;display:flex;align-items:center;justify-content:center;font-size:44px;line-height:1;border:3px solid #2a2326;box-sizing:border-box}
.p-r{font-size:43px;font-weight:800;line-height:1.05;color:#17264a}.p-t{font-size:37px;font-weight:600;line-height:1.15;color:#2b2a3a}
.p-core{background:#f08a1c;color:#241008;border:3px solid #2a2326;font-size:34px;font-weight:800;line-height:1;padding:9px 12px 11px;white-space:nowrap}
.g-btn{border-bottom:8px solid;box-shadow:0 0 0 3px #1d120e;padding:14px 20px 16px;font-size:34px;font-weight:700;line-height:1.18}
.btn{background:linear-gradient(#ffdc5e,#f29a22);border-top:4px solid #fff3b0;border-bottom:7px solid #b8520f;box-shadow:0 0 0 3px #1d0804;padding:13px 20px 15px;text-align:center;font-size:39px;line-height:1.2;color:#2a0f06}'''


def page(title, time, inner):
    when = f'<div class="ol" style="text-align:center;font-size:42px;font-weight:700;line-height:1.1;color:#fff">{time}</div>' if time else ""
    return f'''<div id="root">
{sky(330 if time else 290, FLAG, TOWER)}
{embers()}
<div style="position:relative;padding:44px 30px 38px;display:flex;flex-direction:column;gap:20px">
{ribbon(title)}
{when}
{wire()}
{inner}
</div>
</div>'''


def hd(c, badge, t, right=""):
    return f'<div class="hd">{header_art(t)}<div class="bg" style="background:{c};color:{fg(c)}">{badge}</div><div class="tt os ol">{t}</div>{right}</div>'


def chip(c, k):
    return f'<div class="k" style="background:{c};color:{fg(c)}">{k}</div>'


def assignments(team, time, names):
    T = {k: html.escape(v) for k, v in names.items()}

    def pl(c, k, r):
        hot = " hot" if r not in ("Defend", "Static") else ""
        return f'<div class="pl">{chip(c, k)}<div class="nm"><span class="fit">{T[k]}</span></div><div class="ro{hot}">{r}</div></div>'

    def base(c, t, d1, d2, x, h, b):
        return f'''<section class="card">{hd(c, svg("shield"), t)}<div class="bd">
{pl(c, d1, "Defend")}{pl(c, d2, "Defend")}{pl(c, x, "Capture + hold")}
<div class="sub" style="padding-right:4px"><b>{T[x]}’s role</b><div style="font-size:30.5px;line-height:1.32;white-space:nowrap"><span class="hot">0–7/8 min:</span> Start at {h}<br><span class="hot">When Bases Open:</span> Move to {b}<br><span class="hot">During Core:</span> Hold {b}</div></div>
</div></section>'''

    def hive(c, t, ds, ss, x):
        return f'''<section class="card">{hd(c, svg("hex"), t)}<div class="bd">
{"".join(pl(c, k, "Defend") for k in ds)}{"".join(pl(c, k, "Static") for k in ss)}
<div class="sub">Control Hospitals and territory.<br><b>0–7/8 min:</b> {T[x]} helps&nbsp;here.</div>
</div></section>'''

    boss = [("C3", "Attack/Rotate"), ("D3", "Attack/Rotate"), ("C4", "Static"), ("D4", "Static"), ("C5", "Static"), ("D5", "Static")]
    core = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px;min-width:0">{chip(O, k)}<div style="font-size:37px;font-weight:700;line-height:1.05;white-space:nowrap;max-width:100%;color:#fff"><span class="fit">{T[k]}</span></div></div>' for k in CORE)
    inner = f'''<div class="two">
{base(R, "LEFT BASE", "A1", "A2", "A3", "Enemy Hive", "Left Base")}
{base(B, "BOTTOM BASE", "B1", "B2", "B3", "Our Hive", "Bottom Base")}
{hive(Y, "ENEMY HIVE", ["C1", "C2"], ["A4", "A5"], "A3")}
{hive(G, "OUR HIVE", ["D1", "D2"], ["B4", "B5"], "B3")}
</div>
<section class="card">{hd(P, svg("skull"), "BOSS AREA")}<div class="bd">
<div class="two" style="gap:10px 40px">{"".join(pl(P, k, r) for k, r in boss)}</div>
<div class="sub"><b>{T["C3"]}</b> and <b>{T["D3"]}</b> lead the boss attack. Everyone else holds the Boss Area and nearby buildings.</div>
</div></section>
<section class="card">{hd(O, svg("people"), "CORE TEAM (10)")}<div class="bd">
<div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px 8px">{core}</div>
<div class="sub" style="text-align:center"><b>{T["A3"]}</b> and <b>{T["B3"]}</b> defend the Military Bases during core.</div>
</div></section>
<div class="btn os">SUBS: take the slot and role of the player you replace</div>'''
    return page(f"CANYON CLASH TEAM {team}", html.escape(time), inner)


def li(t):
    return f'<div class="li"><span>{t}</span></div>'


def how_we_win():
    def phase(n, t, when, items):
        num = f'<span class="os ol" style="font-size:52px;line-height:1;color:#fff">{n}</span>'
        # the gap keeps the time clear of the painting
        right = f'<div class="ol" style="position:relative;font-size:31px;font-weight:700;white-space:nowrap;color:#fff">{when}</div><span style="width:{92 if t == "START" else 62}px;flex-shrink:0"></span>' if when else ""
        return f'<section class="card">{hd("#f08a1c", num, t, right)}<div class="bd" style="gap:6px">{"".join(map(li, items))}</div></section>'

    phases = [
        ("START", "0–7/8 min", ["Control Hives and Hospitals", "A3 goes to Enemy Hive", "B3 goes to Our Hive", "Don’t wait at closed bases"]),
        ("BASES OPEN", "7–8 min", ["Capture right away", "A3 goes to Left Base", "B3 goes to Bottom Base", "<b>Never let them fall</b>"]),
        ("BOSS SPAWNS", "", ["5 min: Boss #1, optional", "<b>15 min: Boss #2, CRITICAL</b><br>+50% points/sec for 5 min", "25 min: Boss #3, optional"]),
        ("POST-BOSS RESET", "", ["Re-secure Hives, Hospitals and Military Bases", "Get into position early", "Use the Boss #2 buff"]),
        ("CORE PREP", "", ["Core Team groups up", "Clear enemy pressure", "Plan the transport route", "Skip unneeded fights"]),
        ("CORE FIGHT", "", ["Stay grouped, don’t split", "Focus enemy tanks", "Destroy enemy HQs", "Protect the Core"]),
        ("CORE TRANSPORT", "", ["Stack on the carrier", "Follow the same route", "Hide and protect the carrier", "Carrier: Tank Power ≥ 6M"]),
        ("FINAL SPRINT", "", ["Hold Military Bases", "Control Hospitals", "Keep pressure on enemy HQs", "Prevent a comeback"]),
    ]
    order = [("#f2bd2a", "Military Bases", "Hold at all costs"), ("#c9ced8", "Boss #2", "+50% points/sec"), ("#d98a4e", "Core + Transport", "Get it home"), ("#7fb4ea", "Hospitals", "And territory"), ("#b79be6", "Boss #1 and #3", "Only if it’s safe")]
    medals = "".join(f'<div style="display:flex;align-items:center;gap:16px"><div class="os" style="width:64px;height:64px;border-radius:32px;background:{c};color:{INK};display:flex;align-items:center;justify-content:center;font-size:38px;flex-shrink:0;box-shadow:inset 0 3px 0 rgba(255,255,255,.4),inset 0 -4px 0 rgba(0,0,0,.25)">{i}</div><div><div style="font-size:41px;font-weight:800;line-height:1;color:#fff">{t}</div><div style="font-size:33px;font-weight:600;line-height:1.05;color:#dccdbf">{s}</div></div></div>' for i, (c, t, s) in enumerate(order, 1))
    rules = ["Destroying an enemy HQ means no enemy teleport for 3 minutes", "You can teleport with troops outside your HQ", "Heal 75–85 soldiers per batch", "Don’t waste Speed-Ups", "Never abandon bases or key Hospitals"]
    inner = f'''<div class="two">{"".join(phase(i, *p) for i, p in enumerate(phases, 1))}</div>
<section class="card">{hd(R, svg("warn"), "BOSS #2: EMERGENCY RULES")}<div class="bd">
<div class="two">
<div class="sub" style="font-size:37px;background:rgba(47,127,214,.28)"><b style="font-size:43px">Base under pressure</b><br>Keep hitting Boss #2.<br>Secure the +50% buff.</div>
<div class="sub" style="font-size:37px;background:rgba(210,50,42,.38)"><b style="font-size:43px">Base about to fall</b><br>Save the base now.<br>Reinforce and secure it.</div>
</div>
<div style="text-align:center;font-size:40px;font-weight:800;line-height:1.1;color:#ffd55a">Never lose a Military Base just to get the boss buff.</div>
</div></section>
<div class="two">
<section class="card">{hd(Y, svg("cup"), "PRIORITY ORDER")}<div class="bd">{medals}</div></section>
<section class="card">{hd(N, svg("star"), "KEY RULES")}<div class="bd">{"".join(map(li, rules))}</div></section>
</div>'''
    return page("CANYON CLASH: HOW WE WIN", "", inner)


def squad_setup():
    """Leader guide, styled like the in-game Squad screen. No player names, so it only changes when the roles do."""
    GT = "#2b8a40"  # darker green, so white text is readable
    LB,BB="Left<br>Military Base","Bottom<br>Military Base"
    def tx(c): return INK if c==Y else "#fff"
    def cell(q,i,c,place,act,then=None):
        k=f"{q}{i+1}"; rank=i*4+"ABCD".index(q)+1
        top=f'<div class="s-top"><span class="os s-k">{k}</span><span class="s-r">#{rank}</span></div><div class="s-p">{place}</div>'
        if then:
            return f'<div class="s-c"><div style="background:{c};color:{tx(c)};padding-bottom:9px">{top}</div><div class="s-g" style="background:{then[0]};color:#fff;padding-top:7px"><div class="s-a" style="margin:0">then</div><div class="s-p">{then[1]}</div></div></div>'
        core='<div class="s-core">CORE TEAM</div>' if k in CORE else ''
        return f'<div class="s-c"><div class="s-g" style="background:{c};color:{tx(c)}">{top}<div class="s-a">{act}</div></div>{core}</div>'
    boss=[(P,"Boss Area","Attack/Rotate"),(P,"Boss Area","Static"),(P,"Boss Area","Static")]
    SQ={"A":("Left Base + Enemy Hive",[(R,LB,"Defend")]*2+[(Y,"Enemy Hive","",(R,LB))]+[(Y,"Enemy Hive","Static")]*2,
         [("When bases open:","A3 moves to Left Military Base."),("When core drops:","A1, A2 go to core. A3 stays at the base.")]),
     "B":("Bottom Base + Our Hive",[(B,BB,"Defend")]*2+[(GT,"Our Hive","",(B,BB))]+[(GT,"Our Hive","Static")]*2,
         [("When bases open:","B3 moves to Bottom Military Base."),("When core drops:","B1, B2 go to core. B3 stays at the base.")]),
     "C":("Enemy Hive + Boss",[(Y,"Enemy Hive","Defend")]*2+boss,[("When core drops:","C1, C2, C3 go to core.")]),
     "D":("Our Hive + Boss",[(GT,"Our Hive","Defend")]*2+boss,[("When core drops:","D1, D2, D3 go to core.")])}
    cards="".join(f'<div class="g-card"><div class="g-head">{header_art(t)}<div class="g-tag"><span class="os g-let">{q}</span><span class="g-sq">Squad</span></div><div class="g-ttl">{t}</div></div><div class="s-row">{"".join(cell(q,i,*c) for i,c in enumerate(cs))}</div><div class="s-n">{"".join(f"<div><b>{a}</b> {b}</div>" for a,b in ns)}</div></div>' for q,(t,cs,ns) in SQ.items())
    return f'''<div id="root">{sky(230, TOWER)}{embers()}
<div style="position:relative;padding:40px 30px;display:flex;flex-direction:column;gap:22px">
<div style="padding-left:6px"><h1 class="os ol" style="margin:0;font-size:80px;line-height:1.1;color:#ffe08a">Canyon Clash</h1>
<div class="ol" style="font-size:38px;font-weight:700;line-height:1.2;color:#fff">Same layout as the in-game Squad screen. # is power rank.</div></div>
<div class="g-panel"><div class="g-bar"><span class="ol" style="font-size:56px;font-weight:800;line-height:1;color:#fff">Squad Setup</span></div>
<div style="padding:22px 20px 24px;display:flex;flex-direction:column;gap:20px">{cards}
<div class="g-btn" style="background:linear-gradient(#ffe06a,#f29a22);border-color:#c76a12;color:#2a0f06;padding:16px 22px 18px"><div style="font-size:50px;font-weight:800;line-height:1.1">Fill by total power, strongest first</div>
<div style="font-size:39px;font-weight:700;line-height:1.25;white-space:nowrap">A1 → B1 → C1 → D1, then A2 → B2 → C2 → D2, and on to D5</div></div>
<div class="g-btn" style="background:linear-gradient(#3f7fd0,#235a9f);border-color:#163f78;color:#fff;font-size:38px;padding:13px 22px 15px">Subs take the slot and role of the starter they replace.</div>
</div></div></div></div>'''


def player_guide():
    """For players: find your slot, read your job. Same look as squad_setup(), no player names."""
    GT = "#2b8a40"

    def row(c, slots, role, text, core):
        fg_ = INK if c == Y else "#fff"
        ks = "".join(f'<span class="os p-k" style="background:{c};color:{fg_}">{k}</span>' for k in slots)
        tag = '<span class="p-core">THEN CORE</span>' if core else ""
        return f'<div class="p-row"><div class="p-ks">{ks}</div><div style="flex:1"><div class="p-r">{role}</div><div class="p-t">{text}</div></div>{tag}</div>'

    def loc(c, icon, t, rows):
        fg_ = INK if c == Y else "#fff"
        return f'<div class="g-card"><div class="g-head" style="height:84px">{header_art(t)}<div class="p-tag" style="background:{c};color:{fg_}">{svg(icon, 50)}</div><div class="g-ttl" style="font-size:46px">{t}</div></div>{"".join(row(c, *x) for x in rows)}</div>'

    cards = "".join([
        loc(R, "shield", "Left Military Base", [(["A1", "A2"], "Defend", "Protect the base until core drops.", 1), (["A3"], "Capture and hold", "Start at Enemy Hive.<br>Move here when bases open. Stay during core.", 0)]),
        loc(B, "shield", "Bottom Military Base", [(["B1", "B2"], "Defend", "Protect the base until core drops.", 1), (["B3"], "Capture and hold", "Start at Our Hive.<br>Move here when bases open. Stay during core.", 0)]),
        loc(Y, "hex", "Enemy Hive", [(["C1", "C2"], "Defend", "Protect the hive until core drops.", 1), (["A4", "A5"], "Static", "Hold the hive. Stay here.", 0)]),
        loc(GT, "hex", "Our Hive", [(["D1", "D2"], "Defend", "Protect the hive until core drops.", 1), (["B4", "B5"], "Static", "Hold the hive. Stay here.", 0)]),
        loc(P, "skull", "Boss Area", [(["C3", "D3"], "Attack/Rotate", "Hit the boss, then help where needed.", 1), (["C4", "C5", "D4", "D5"], "Static", "Hold the boss area. Stay here.", 0)]),
    ])
    return f'''<div id="root">{sky(230, TOWER)}{embers()}
<div style="position:relative;padding:40px 30px;display:flex;flex-direction:column;gap:22px">
<div style="padding-left:6px"><h1 class="os ol" style="margin:0;font-size:80px;line-height:1.1;color:#ffe08a">Canyon Clash</h1>
<div class="ol" style="font-size:38px;font-weight:700;line-height:1.2;color:#fff">Your slot is next to your name in the mail, like [A1].</div></div>
<div class="g-panel"><div class="g-bar"><span class="ol" style="font-size:56px;font-weight:800;line-height:1;color:#fff">Find Your Slot</span></div>
<div style="padding:22px 20px 24px;display:flex;flex-direction:column;gap:20px">{cards}
<div class="g-btn" style="background:linear-gradient(#3f7fd0,#235a9f);border-color:#163f78;color:#fff;padding:14px 22px 16px"><div style="font-size:48px;font-weight:800;line-height:1.1">Subbing in?</div><div style="font-size:38px">Take the slot and role of the player you replace.</div></div>
<div class="g-btn" style="background:linear-gradient(#ffe06a,#f29a22);border-color:#c76a12;color:#2a0f06;padding:14px 22px 16px"><div style="font-size:48px;font-weight:800;line-height:1.1">Boss #2 at 15 min is critical</div><div style="font-size:38px">+50% points/sec for 5 min.<br>Base under pressure: stay on the boss.<br>Base about to fall: save the base.</div></div>
</div></div></div></div>'''


def fonts():
    out = []
    for f in sorted((HERE / "assets/fonts").glob("*.woff2")):
        ext = "latin-ext" in f.name
        family = "Oswald" if f.name.startswith("oswald") else "Barlow Condensed"
        weight, style = f.stem.split("-")[-2:]
        rng = "U+0100-02AF,U+1E00-1EFF" if ext else "U+0000-00FF,U+2000-22FF"
        out.append(f"@font-face{{font-family:'{family}';font-weight:{weight};font-style:{style};src:url(data:font/woff2;base64,{base64.b64encode(f.read_bytes()).decode()}) format('woff2');unicode-range:{rng}}}")
    return "".join(out)


# Shrink any name too long for its row, never below 60%
FIT = """()=>{document.querySelectorAll('.fit').forEach(e=>{const box=e.parentElement,w=box.clientWidth;
 let s=parseFloat(getComputedStyle(e).fontSize),min=s*.6;
 while(e.offsetWidth>w&&s>min){s-=1;e.style.fontSize=s+'px'}
 if(e.offsetWidth>w){e.style.display='block';e.style.overflow='hidden';e.style.textOverflow='ellipsis'}})
 return Math.ceil(document.getElementById('root').getBoundingClientRect().height)}"""


def render(jobs):
    from playwright.sync_api import sync_playwright
    head = '<!doctype html><meta charset="utf-8"><style>' + fonts() + css + "</style>"
    with sync_playwright() as p:
        try:
            br = p.chromium.launch()
        except Exception:
            exe = next(filter(None, map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome"))), None)
            if not exe:
                raise
            br = p.chromium.launch(executable_path=exe)
        for path, body in jobs:
            g = br.new_page(viewport={"width": 1080, "height": 1000}, device_scale_factor=2)
            g.set_content(head + body)
            g.evaluate("document.fonts.ready")
            g.wait_for_timeout(300)
            h = g.evaluate(FIT)
            g.set_viewport_size({"width": 1080, "height": h})
            g.screenshot(path=str(path))
            g.close()
        br.close()


def main():
    if sys.argv[1] == "--setup":
        out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
        render([(out / "canyon-clash-squad-setup.png", squad_setup()), (out / "canyon-clash-player-guide.png", player_guide())])
        print("Wrote: canyon-clash-squad-setup.png, canyon-clash-player-guide.png")
        return
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    jobs, seen = [], {}
    for t in data["teams"]:
        n, time = t["team"], (t.get("time") or "").strip()
        given = {k.upper().strip("[]"): (v or "").strip() for k, v in t["players"].items()}
        bad = sorted(set(given) - set(SLOTS))
        if bad:
            sys.exit(f"Team {n}: unknown slots {bad}")
        names = {k: given.get(k) or "OPEN" for k in SLOTS}
        for k, v in names.items():
            if v == "OPEN":
                print(f"WARNING Team {n}: {k} is open")
            elif v.casefold() in seen:
                print(f"WARNING {v} is in both {seen[v.casefold()]} and Team {n} {k}")
            else:
                seen[v.casefold()] = f"Team {n} {k}"
        if not time:
            print(f"WARNING Team {n}: no match time")
        (out / f"team-{n}-mail.txt").write_text(mail(n, time, names), encoding="utf-8")
        jobs.append((out / f"canyon-clash-team-{n}-assignments.png", assignments(n, time, names)))
    jobs.append((out / "canyon-clash-how-we-win.png", how_we_win()))
    render(jobs)
    print("Wrote:", *sorted(x.name for x in out.iterdir()), sep="\n  ")


if __name__ == "__main__":
    main()
