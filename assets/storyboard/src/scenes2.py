# 小魚 p13 / p14 / p16 storyboard scenes — same characters as scenes.py (chars.py)
import subprocess, os
from chars import *
F = 'font-family="Noto Sans CJK TC" font-weight="900" text-anchor="middle"'
def txt(x, y, s, size, fill): return f'<text x="{x}" y="{y}" {F} font-size="{size}" fill="{fill}">{s}</text>'
def bubble(x, y, w, h, inner, tail=-1):
    if tail < 0: t = f'<path d="M{x+28} {y+h-2} L{x+16} {y+h+22} L{x+52} {y+h-2}Z" fill="#fff" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/><rect x="{x+24}" y="{y+h-7}" width="32" height="9" fill="#fff"/>'
    else: t = f'<path d="M{x+w-52} {y+h-2} L{x+w-16} {y+h+22} L{x+w-28} {y+h-2}Z" fill="#fff" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/><rect x="{x+w-56}" y="{y+h-7}" width="32" height="9" fill="#fff"/>'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#fff" stroke="{OL}" stroke-width="{SW}"/>' + t + inner
def heart(cx, cy, s=1, fill=LG, st=G):
    return f'<path transform="translate({cx},{cy}) scale({s})" d="M0 16 C-30 -4 -20 -24 0 -10 C20 -24 30 -4 0 16Z" fill="{fill}" stroke="{st}" stroke-width="3.4" stroke-linejoin="round"/>'
def timer(cx, cy, r=34):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{RD}" stroke-width="5"/><path d="M{cx} {cy-r-4} v-8 M{cx-10} {cy-r-12} h20" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>'
            + txt(cx, cy + 9, "4:00", 22, RD))
def pen(x, y, r=-38):
    return f'<g transform="translate({x},{y}) rotate({r})"><rect x="-6" y="-42" width="12" height="44" rx="4" fill="{DG}" stroke="{OL}" stroke-width="2.4"/><path d="M-6 2 L0 11 L6 2Z" fill="{OL}"/><rect x="-6" y="-42" width="12" height="10" rx="3" fill="#fff" stroke="{OL}" stroke-width="2"/></g>'
def bag(x, y, r, s=1):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-26" y="-16" width="52" height="40" rx="6" fill="{CREAM}" stroke="{OL}" stroke-width="{SW}"/><path d="M-12 -16 V-28 H12 V-16" fill="none" stroke="{OL}" stroke-width="{SW}"/><rect x="-14" y="0" width="28" height="9" rx="4" fill="{G}"/></g>'
def mug(x, y, s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 0 H40 V36 Q40 46 30 46 H10 Q0 46 0 36Z" fill="{LG}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/><path d="M40 10 Q58 16 40 32" fill="none" stroke="{OL}" stroke-width="{SW}"/><path d="M12 -8 q-5 -8 0 -16 M26 -8 q-5 -8 0 -16" stroke="{OL}" stroke-width="2.6" fill="none" stroke-linecap="round"/></g>'
def clipboard(x, y):
    s = f'<rect x="{x}" y="{y}" width="110" height="140" rx="10" fill="#fff" stroke="{OL}" stroke-width="{SW}"/><rect x="{x+30}" y="{y-10}" width="50" height="20" rx="6" fill="{G}" stroke="{OL}" stroke-width="2.4"/>'
    for i in range(3):
        yy = y + 30 + i * 34
        s += f'<rect x="{x+14}" y="{yy}" width="20" height="20" rx="4" fill="{LG}" stroke="{OL}" stroke-width="2.2"/><path d="M{x+18} {yy+10} l5 5 l8 -10" stroke="{G}" stroke-width="3" fill="none" stroke-linecap="round"/><rect x="{x+42}" y="{yy+6}" width="54" height="8" rx="4" fill="{G}"/>'
    return s
def cloud(cx, cy):
    return (f'<path d="M{cx-50} {cy+18} Q{cx-70} {cy-10} {cx-36} {cy-14} Q{cx-28} {cy-44} {cx} {cy-32} Q{cx+30} {cy-46} {cx+40} {cy-14} Q{cx+70} {cy-8} {cx+52} {cy+18}Z" fill="#cfd5d1" stroke="#7f8a84" stroke-width="3" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{cx+d} {cy+28} l-6 16" stroke="#7f8a84" stroke-width="3.4" stroke-linecap="round"/>' for d in (-24, 0, 24)))

S = {}
# p13 ① 速度 vs 溫度：一手拿杯一手拿筆，頭上 4:00 對上 愛心
S["p13_s1"] = ("460x380",
    bubble(40, 24, 108, 92, timer(94, 72), -1) + txt(230, 86, "VS.", 30, G) + bubble(312, 24, 108, 92, heart(366, 68, 1.2), 1)
    + qiu(230, 352, 1.2, "worry", "sad", L=(-36, -64, -62, -84), R=(36, -64, 62, -86), sweat=1)
    + counter(300) + cup(150, 238, 1.15, "#ffffff") + pen(312, 262))
# p13 ② 第三空間 vs 外送：左邊內用 Doris＋馬克杯，右邊外送袋爆量
S["p13_s2"] = ("460x380",
    f'<rect x="20" y="268" width="120" height="12" rx="5" fill="{WOOD}" stroke="{OL}" stroke-width="{SW}"/><path d="M80 280 V372" stroke="{OL}" stroke-width="6"/>'
    + doris(52, 372, 0.95, "happy", "open", R=(30, -72, 44, -96), sit=True) + mug(92, 222, 0.9)
    + bag(330, 70, -14, .85) + bag(398, 60, 12, .85) + bag(420, 130, -8, .8) + bag(350, 140, 8, .85) + bag(400, 200, 14, .8)
    + f'<rect x="352" y="244" width="72" height="38" rx="19" fill="{RD}" stroke="{OL}" stroke-width="2.6"/>' + txt(388, 272, "×N", 24, "#fff")
    + qiu(232, 352, 1.2, "worry", "wavy", L=(-36, -66, -64, -84), R=(36, -66, 66, -90), sweat=2) + counter(300, 160, 460))
# p13 ③ 真心 vs 規定：面無表情地寫杯，旁邊規定板「必寫！」
S["p13_s3"] = ("460x380",
    heart(92, 70, 1.5, "#eef6f0", "#a9cdb5") + clipboard(320, 24)
    + f'<rect x="300" y="168" width="150" height="44" rx="22" fill="{RD}" stroke="{OL}" stroke-width="2.6"/>' + txt(375, 199, "必寫！", 24, "#fff")
    + qiu(180, 352, 1.2, "dot", "flat", L=(-36, -60, -70, -66), R=(34, -62, 60, -88))
    + counter(300, 0, 460) + cup(88, 246, 1.1, "#ffffff") + pen(254, 268, -30))
# p14 四個狀態（站姿全身）
S["p14_a"] = ("240x380", qiu(110, 370, 1.5, "happy", "smile", R=(34, -64, 52, -80)) + cup(190, 238, 1.1, "#ffffff"))
S["p14_b"] = ("240x380",
    cup(40, 96, .85) + cup(88, 52, .85) + cup(152, 48, .85) + cup(202, 92, .85) + cup(120, 20, .75)
    + qiu(120, 370, 1.5, "dizzy", "wavy", L=(-36, -110, -40, -142), R=(36, -110, 40, -142), sweat=2))
S["p14_c"] = ("240x380", cloud(120, 66) + qiu(120, 370, 1.5, "worry", "sad", L=(-30, -50, -32, -20), R=(30, -50, 32, -20)))
S["p14_d"] = ("240x380",
    f'<path d="M170 70 V300" stroke="{OL}" stroke-width="12" stroke-linecap="round"/><path d="M170 70 V300" stroke="{WOOD}" stroke-width="6" stroke-linecap="round"/>'
    + f'<rect x="104" y="18" width="128" height="74" rx="10" fill="#fff" stroke="{OL}" stroke-width="4"/>' + txt(168, 70, "罷工", 38, RD)
    + qiu(96, 370, 1.5, "dot", "flat", L=(-34, -64, -44, -36), R=(34, -96, 49, -120)))
# p16 撐得住的咖啡師：雙手舉高、開心
S["p16_happy"] = ("240x380",
    heart(56, 56, 0.9) + f'<path d="M196 50 l0 -18 M187 41 h18 M30 120 l0 -14 M23 113 h14" stroke="{G}" stroke-width="4" stroke-linecap="round"/>'
    + qiu(120, 370, 1.5, "happy", "open", L=(-38, -112, -46, -142), R=(38, -112, 46, -142)))

os.makedirs("../p13-16", exist_ok=True)
for k, (vb, body) in S.items():
    w, h = map(int, vb.split("x"))
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*2}" height="{h*2}">{body}</svg>'
    open(f"/tmp/{k}.svg", "w").write(svg)
    subprocess.run(["rsvg-convert", f"/tmp/{k}.svg", "-o", f"../p13-16/{k}.png"], check=True)
print("ok")
