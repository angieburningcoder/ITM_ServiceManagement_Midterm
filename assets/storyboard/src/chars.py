OL="#3b2f2a"; SK="#F7D9BE"; BL="#F2A7A0"; G="#2E7D5B"; DG="#184d3b"; LG="#d0ebd6"
HAIRM="#2e2622"; HAIRF="#7a4a32"; PANTS="#5b4636"; DORIS="#E8846B"; RD="#D9534F"; CREAM="#FFF7EC"; WOOD="#D9B48F"
SW=3.2
def eyes(kind="dot",lash=False):
    if kind=="dot":
        e=f'<ellipse cx="-12" cy="-126" rx="3.4" ry="4.8" fill="{OL}"/><ellipse cx="12" cy="-126" rx="3.4" ry="4.8" fill="{OL}"/>'
    elif kind=="happy":
        e=f'<path d="M-17 -125 Q-12 -131 -7 -125 M7 -125 Q12 -131 17 -125" stroke="{OL}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    elif kind=="worry":
        e=f'<ellipse cx="-12" cy="-125" rx="3.4" ry="4.8" fill="{OL}"/><ellipse cx="12" cy="-125" rx="3.4" ry="4.8" fill="{OL}"/><path d="M-19 -134 L-7 -139 M19 -134 L7 -139" stroke="{OL}" stroke-width="2.6" stroke-linecap="round"/>'
    elif kind=="dizzy":
        e=f'<path d="M-17 -130 L-8 -122 M-8 -130 L-17 -122 M8 -130 L17 -122 M17 -130 L8 -122" stroke="{OL}" stroke-width="3" stroke-linecap="round"/>'
    if lash and kind=="dot": e+=f'<path d="M-15.5 -128 l4 -1 M15.5 -128 l-4 -1" stroke="{OL}" stroke-width="0"/>'
    return e
def mouth(kind):
    return {"smile":f'<path d="M-7 -112 Q0 -105 7 -112" stroke="{OL}" stroke-width="3" fill="none" stroke-linecap="round"/>',
            "open":f'<path d="M-8 -113 Q0 -100 8 -113 Z" fill="#a8473f" stroke="{OL}" stroke-width="2.5" stroke-linejoin="round"/>',
            "flat":f'<path d="M-6 -110 H6" stroke="{OL}" stroke-width="3" stroke-linecap="round"/>',
            "sad":f'<path d="M-7 -107 Q0 -114 7 -107" stroke="{OL}" stroke-width="3" fill="none" stroke-linecap="round"/>',
            "wavy":f'<path d="M-9 -109 q3 -4 6 0 q3 4 6 0 q3 -4 6 0" stroke="{OL}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'}[kind]
def arm(sx,sy,ex,ey,hx,hy,sleeve):
    return (f'<path d="M{sx} {sy} L{ex} {ey}" stroke="{OL}" stroke-width="15" stroke-linecap="round"/>'
            f'<path d="M{sx} {sy} L{ex} {ey}" stroke="{sleeve}" stroke-width="9.5" stroke-linecap="round"/>'
            f'<path d="M{ex} {ey} L{hx} {hy}" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{ex} {ey} L{hx} {hy}" stroke="{SK}" stroke-width="6.5" stroke-linecap="round"/>'
            f'<circle cx="{hx}" cy="{hy}" r="7" fill="{SK}" stroke="{OL}" stroke-width="{SW}"/>')
def qiu(x,y,s=1,eye="dot",mo="smile",L=None,R=None,sweat=0,legs=True,front=""):
    L=L or (-30,-56,-36,-28); R=R or (30,-56,36,-28)
    sw="".join(f'<path d="M{38+i*10} {-150+i*16} q6 10 0 14 q-6 -4 0 -14z" fill="#8fd0ef" stroke="{OL}" stroke-width="2"/>' for i in range(sweat))
    lg=(f'<path d="M-11 -40 V-8 M11 -40 V-8" stroke="{OL}" stroke-width="15" stroke-linecap="round"/><path d="M-11 -40 V-8 M11 -40 V-8" stroke="{PANTS}" stroke-width="10" stroke-linecap="round"/>'
        f'<ellipse cx="-13" cy="-3" rx="11" ry="6" fill="{OL}"/><ellipse cx="13" cy="-3" rx="11" ry="6" fill="{OL}"/>') if legs else ""
    return f'''<g transform="translate({x},{y}) scale({s})">{lg}
{arm(-22,-88,*L,"#ffffff")}
<path d="M-26 -94 Q-28 -60 -24 -38 H24 Q28 -60 26 -94 Q0 -102 -26 -94Z" fill="#ffffff" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>
<path d="M-18 -84 H18 L22 -36 H-22 Z" fill="{G}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>
<path d="M-10 -84 L-14 -96 M10 -84 L14 -96" stroke="{OL}" stroke-width="2.5"/>
<rect x="-8" y="-66" width="16" height="10" rx="3" fill="{LG}" stroke="{OL}" stroke-width="2"/>
{arm(22,-88,*R,"#ffffff")}
<circle cx="-33" cy="-124" r="7" fill="{SK}" stroke="{OL}" stroke-width="{SW}"/><circle cx="33" cy="-124" r="7" fill="{SK}" stroke="{OL}" stroke-width="{SW}"/>
<ellipse cx="0" cy="-124" rx="33" ry="31" fill="{SK}" stroke="{OL}" stroke-width="{SW}"/>
<path d="M-34 -126 Q-36 -162 0 -160 Q34 -162 34 -128 Q24 -142 8 -140 Q2 -150 -10 -146 Q-24 -144 -34 -126Z" fill="{HAIRM}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>
{eyes(eye)}<ellipse cx="-20" cy="-114" rx="6" ry="3.5" fill="{BL}" opacity=".8"/><ellipse cx="20" cy="-114" rx="6" ry="3.5" fill="{BL}" opacity=".8"/>
{mouth(mo)}{sw}{front}</g>'''
def doris(x,y,s=1,eye="dot",mo="smile",L=None,R=None,sit=False):
    L=L or (-28,-56,-32,-30); R=R or (28,-56,32,-30)
    if sit:
        lg=f'<path d="M-10 -40 H22 V-6 M8 -40 H38 V-6" stroke="{OL}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-10 -40 H22 V-6 M8 -40 H38 V-6" stroke="{SK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/><ellipse cx="26" cy="-2" rx="10" ry="5.5" fill="{RD}" stroke="{OL}" stroke-width="2.5"/><ellipse cx="42" cy="-2" rx="10" ry="5.5" fill="{RD}" stroke="{OL}" stroke-width="2.5"/>'
        dress=f'<path d="M-22 -94 Q0 -102 22 -94 L26 -60 Q30 -40 24 -34 H-24 Q-28 -50 -22 -94Z" fill="{DORIS}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
    else:
        lg=f'<path d="M-9 -30 V-8 M9 -30 V-8" stroke="{OL}" stroke-width="12" stroke-linecap="round"/><path d="M-9 -30 V-8 M9 -30 V-8" stroke="{SK}" stroke-width="7" stroke-linecap="round"/><ellipse cx="-11" cy="-3" rx="10" ry="5.5" fill="{RD}" stroke="{OL}" stroke-width="2.5"/><ellipse cx="11" cy="-3" rx="10" ry="5.5" fill="{RD}" stroke="{OL}" stroke-width="2.5"/>'
        dress=f'<path d="M-22 -94 Q0 -102 22 -94 L32 -28 H-32 Z" fill="{DORIS}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
    return f'''<g transform="translate({x},{y}) scale({s})">
<path d="M-36 -128 Q-44 -80 -30 -70 Q-20 -84 -18 -100 L18 -100 Q20 -84 30 -70 Q44 -80 36 -128Z" fill="{HAIRF}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>
{lg}{arm(-20,-88,*L,DORIS)}{dress}{arm(20,-88,*R,DORIS)}
<ellipse cx="0" cy="-124" rx="32" ry="30" fill="{SK}" stroke="{OL}" stroke-width="{SW}"/>
<path d="M-35 -122 Q-38 -160 0 -158 Q38 -160 35 -122 Q30 -140 14 -144 Q6 -132 -6 -140 Q-20 -136 -35 -122Z" fill="{HAIRF}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>
<circle cx="-31" cy="-110" r="3.5" fill="#F4C542" stroke="{OL}" stroke-width="1.8"/><circle cx="31" cy="-110" r="3.5" fill="#F4C542" stroke="{OL}" stroke-width="1.8"/>
{eyes(eye,True)}<ellipse cx="-19" cy="-114" rx="6" ry="3.5" fill="{BL}" opacity=".9"/><ellipse cx="19" cy="-114" rx="6" ry="3.5" fill="{BL}" opacity=".9"/>
{mouth(mo)}</g>'''
def cup(x,y,s=1,fill="#fff",txt="",sleeve=True):
    t="".join(f'<text x="0" y="{22+i*12}" font-family="Noto Sans CJK TC" font-size="10" font-weight="900" text-anchor="middle" fill="{DG}">{l}</text>' for i,l in enumerate(txt.split("|"))) if txt else ""
    sl=f'<path d="M-19 14 H19 L17.5 32 H-17.5Z" fill="{WOOD}" stroke="{OL}" stroke-width="2.4"/>' if sleeve else ""
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-21 0 H21 L16 54 H-16 Z" fill="{fill}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>{sl}{t}<rect x="-24" y="-9" width="48" height="11" rx="4" fill="#ffffff" stroke="{OL}" stroke-width="{SW}"/></g>'
def counter(y,x0=0,x1=460):
    return f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="22" rx="6" fill="{CREAM}" stroke="{OL}" stroke-width="{SW}"/><rect x="{x0+6}" y="{y+22}" width="{x1-x0-12}" height="{370-y-22}" fill="{WOOD}" stroke="{OL}" stroke-width="{SW}"/>'
