# 小魚 p16/p17 改善頁 icons — storyboard style (chars.py palette & outlines)
import subprocess, os
from chars import *
F = 'font-family="Noto Sans CJK TC" font-weight="900" text-anchor="middle"'
def txt(x, y, s, size, fill): return f'<text x="{x}" y="{y}" {F} font-size="{size}" fill="{fill}">{s}</text>'
def xbadge(cx, cy):
    return (f'<circle cx="{cx}" cy="{cy}" r="17" fill="{RD}" stroke="{OL}" stroke-width="2.6"/>'
            f'<path d="M{cx-6} {cy-6} L{cx+6} {cy+6} M{cx+6} {cy-6} L{cx-6} {cy+6}" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')
def pen(x, y, r=-38, s=1):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-6" y="-42" width="12" height="44" rx="4" fill="{DG}" stroke="{OL}" stroke-width="2.4"/><path d="M-6 2 L0 11 L6 2Z" fill="{OL}"/><rect x="-6" y="-42" width="12" height="10" rx="3" fill="#fff" stroke="{OL}" stroke-width="2"/></g>'
def heart(cx, cy, s=1, fill=LG, st=G):
    return f'<path transform="translate({cx},{cy}) scale({s})" d="M0 16 C-30 -4 -20 -24 0 -10 C20 -24 30 -4 0 16Z" fill="{fill}" stroke="{st}" stroke-width="3.4" stroke-linejoin="round"/>'
def timer(cx, cy, r, col, label):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{col}" stroke-width="6"/><path d="M{cx} {cy-r-4} v-8 M{cx-10} {cy-r-12} h20" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>'
            + txt(cx, cy + 9, label, 24, col))
def toggle(x, y):
    return (f'<rect x="{x}" y="{y}" width="72" height="38" rx="19" fill="{G}" stroke="{OL}" stroke-width="{SW}"/>'
            f'<circle cx="{x+53}" cy="{y+19}" r="13" fill="#fff" stroke="{OL}" stroke-width="2.6"/>')
def bust(x, y, s=1, eye="happy", mo="smile"):
    # 老丘 upper body only (no legs), small
    return qiu(x, y, s, eye, mo, legs=False)
def clipboard(x, y):
    s = f'<rect x="{x}" y="{y}" width="96" height="124" rx="10" fill="#fff" stroke="{OL}" stroke-width="{SW}"/><rect x="{x+26}" y="{y-10}" width="44" height="20" rx="6" fill="{G}" stroke="{OL}" stroke-width="2.4"/>'
    for i in range(3):
        yy = y + 24 + i * 32
        s += f'<rect x="{x+12}" y="{yy}" width="20" height="20" rx="4" fill="{LG}" stroke="{OL}" stroke-width="2.2"/><path d="M{x+16} {yy+10} l5 5 l8 -10" stroke="{G}" stroke-width="3" fill="none" stroke-linecap="round"/><rect x="{x+40}" y="{yy+6}" width="44" height="8" rx="4" fill="{G}"/>'
    return s
def bars(x, y):
    s = f'<path d="M{x} {y} V{y+120} H{x+130}" stroke="{OL}" stroke-width="{SW}" fill="none" stroke-linecap="round"/>'
    for i, (h, c) in enumerate([(40, LG), (70, LG), (100, G)]):
        s += f'<rect x="{x+14+i*38}" y="{y+116-h}" width="28" height="{h}" rx="4" fill="{c}" stroke="{OL}" stroke-width="2.6"/>'
    return s
def scale(cx, y):
    return (f'<path d="M{cx} {y} V{y+110} M{cx-34} {y+110} H{cx+34} M{cx-50} {y+18} H{cx+50}" stroke="{OL}" stroke-width="{SW}" stroke-linecap="round"/>'
            f'<path d="M{cx-50} {y+18} l-18 40 h36z M{cx+50} {y+18} l-18 40 h36z" fill="{LG}" stroke="{OL}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{y}" r="7" fill="{G}" stroke="{OL}" stroke-width="2.4"/>')

I = {}
# 現在（180x180）：問題狀態，紅色 ✕
I["now_front"] = ("180x180", cup(80, 50, 1.6, "#ffffff") + pen(138, 112, -32, 1.1) + xbadge(146, 36))
I["now_back"]  = ("180x180", timer(84, 100, 54, RD, "4:00") + xbadge(146, 36))
I["now_support"] = ("180x180", clipboard(34, 34) + xbadge(146, 36))
# 改成（320x180）：解法
I["new_front"] = ("320x180", cup(70, 50, 1.6, "#ffffff") + heart(70, 98, 0.9) + toggle(170, 72))
I["new_back"]  = ("320x180", timer(66, 100, 50, G, "4:00") + bust(178, 176, 0.92) + bust(262, 176, 0.92, "happy", "open"))
I["new_support"] = ("320x180", bars(28, 34) + scale(238, 40))

os.makedirs("../p16-17", exist_ok=True)
for k, (vb, body) in I.items():
    w, h = map(int, vb.split("x"))
    open(f"/tmp/{k}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*2}" height="{h*2}">{body}</svg>')
    subprocess.run(["rsvg-convert", f"/tmp/{k}.svg", "-o", f"../p16-17/{k}.png"], check=True)
print("ok")
