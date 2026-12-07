# Re-render every 老丘 storyboard image in a minimal palette that matches the deck
# (deck greens #217659 / #184d3b / #d0ebd6, greys #77867c / #eef1ef, white).
import os, re, subprocess, sys
import chars as C

# ---- minimal theme ----
C.OL = "#2f4a3f"; C.SW = 2.4
C.SK = "#F5E3D3"; C.BL = "#EBC2B8"
C.G = "#217659"; C.DG = "#184d3b"; C.LG = "#d0ebd6"
C.HAIRM = "#2f3b35"; C.HAIRF = "#7d6a5c"; C.PANTS = "#77867c"
C.DORIS = "#9fc8ae"; C.RD = "#c4705f"; C.CREAM = "#ffffff"; C.WOOD = "#e3ebe5"
LIT = {"#8fd0ef": "#b9d7e3", "#a8473f": "#c4705f", "#F4C542": "#d0ebd6", "#a9cdb5": "#a9cdb5",
       "#cfd5d1": "#e3e8e5", "#7f8a84": "#9aa59e", "#eef6f0": "#f2f8f4"}

def load(path, upto=None):
    src = open(path, encoding="utf-8").read()
    if upto: src = src[:src.index(upto)]
    src = src.replace("from chars import *", "")
    src = re.sub(r"\nos\.makedirs.*", "", src, flags=re.S)  # drop render loops
    for a, b in LIT.items(): src = src.replace(a, b)
    g = {k: getattr(C, k) for k in dir(C) if not k.startswith("__")}
    g.update(os=os, subprocess=subprocess)
    exec(src, g)
    return g

out = "../minimal"; os.makedirs(out, exist_ok=True)
def render(name, w, h, body, scale=2):
    for a, b in LIT.items(): body = body.replace(a, b)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*scale}" height="{h*scale}">{body}</svg>'
    open(f"/tmp/{name}.svg", "w").write(svg)
    subprocess.run(["rsvg-convert", f"/tmp/{name}.svg", "-o", f"{out}/{name}.png"], check=True)

g = load("scenes.py", upto="html=")
for i in range(1, 7): render(f"scene{i}", 460, 380, g["S"][i])
g = load("scenes2.py")
for k, (vb, body) in g["S"].items():
    w, h = map(int, vb.split("x")); render(k, w, h, body)
g = load("icons2.py")
for k, (vb, body) in g["I"].items():
    w, h = map(int, vb.split("x")); render(k, w, h, body)
print("ok")
