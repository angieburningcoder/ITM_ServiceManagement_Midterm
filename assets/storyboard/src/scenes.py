from chars import *
S={}
S[1]=(qiu(125,352,1.2,"happy","open",R=(32,-100,48,-138))+counter(300,0,250)+doris(365,375,1.2,"dot","smile",L=(-30,-82,-46,-108))+
 f'<g><rect x="168" y="38" width="128" height="54" rx="20" fill="#ffffff" stroke="{OL}" stroke-width="{SW}"/><path d="M186 90 l-12 22 l30 -22z" fill="#fff" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/><rect x="180" y="86" width="30" height="8" fill="#fff"/><text x="232" y="74" font-family="Noto Sans CJK TC" font-size="25" font-weight="900" text-anchor="middle" fill="{G}">Hi～！</text></g>'+
 f'<path d="M318 120 l8 -14 M338 116 l2 -16 M356 122 l-6 -14" stroke="{OL}" stroke-width="3" stroke-linecap="round"/>')
S[2]=(qiu(130,355,1.2,"dot","flat",R=(34,-74,62,-96))+counter(305)+cup(262,192,1.75,LG,"Doris|美女",False)+
 f'<g transform="translate(212,250) rotate(-38)"><rect x="-7" y="-50" width="14" height="52" rx="4" fill="{DG}" stroke="{OL}" stroke-width="2.6"/><path d="M-7 2 L0 13 L7 2Z" fill="{OL}"/><rect x="-7" y="-50" width="14" height="12" rx="3" fill="#ffffff" stroke="{OL}" stroke-width="2.2"/></g>'+
 cup(360,240,1.05)+cup(405,246,1.0)+cup(447,252,0.95)+
 f'<text x="404" y="226" font-family="Noto Sans CJK TC" font-size="30" font-weight="900" text-anchor="middle" fill="{G}">…</text>')
mug=f'<g transform="translate(184,210)"><path d="M0 0 H40 V36 Q40 46 30 46 H10 Q0 46 0 36Z" fill="{LG}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/><path d="M40 10 Q58 16 40 32" fill="none" stroke="{OL}" stroke-width="{SW}"/><path d="M12 -8 q-5 -8 0 -16 M26 -8 q-5 -8 0 -16" stroke="{OL}" stroke-width="2.6" fill="none" stroke-linecap="round"/></g>'
S[3]=(qiu(105,352,1.2,"happy","smile",R=(36,-86,66,-100))+counter(300,0,240)+mug+
 doris(355,375,1.2,"happy","open",L=(-30,-86,-66,-102)))
def row(y,c,icon,fill,tc):
    return f'<rect x="52" y="{y}" width="200" height="34" rx="9" fill="{fill}" stroke="{OL}" stroke-width="2.4"/><circle cx="74" cy="{y+17}" r="11" fill="#fff" stroke="{OL}" stroke-width="2.2"/>{icon(74,y+17)}<rect x="96" y="{y+12}" width="{c}" height="10" rx="5" fill="{tc}"/>'
person=lambda x,y: f'<circle cx="{x}" cy="{y-4}" r="3.5" fill="{OL}"/><path d="M{x-6} {y+7} Q{x} {y-2} {x+6} {y+7}" fill="{OL}"/>'
car=lambda x,y: f'<rect x="{x-7}" y="{y-3}" width="14" height="7" rx="2" fill="{OL}"/><circle cx="{x-4}" cy="{y+5}" r="2" fill="{OL}"/><circle cx="{x+4}" cy="{y+5}" r="2" fill="{OL}"/>'
bagi=lambda x,y: f'<rect x="{x-6}" y="{y-3}" width="12" height="10" rx="2" fill="{OL}"/><path d="M{x-3} {y-3} V{y-7} H{x+3} V{y-3}" stroke="{OL}" stroke-width="2" fill="none"/>'
S[4]=(f'<rect x="30" y="36" width="240" height="176" rx="16" fill="#ffffff" stroke="{OL}" stroke-width="{SW}"/><rect x="42" y="48" width="216" height="152" rx="8" fill="#f2f8f4"/>'+
 row(58,120,person,G,"#ffffff")+row(102,96,car,LG,DG)+row(146,70,bagi,"#e9ecea","#9aa59e")+
 f'<path d="M132 212 L118 252 H182 L168 212" fill="#ffffff" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/><rect x="100" y="250" width="100" height="12" rx="5" fill="#ffffff" stroke="{OL}" stroke-width="{SW}"/>'+
 f'<circle cx="352" cy="92" r="54" fill="#ffffff" stroke="{RD}" stroke-width="6"/><path d="M352 30 v-10 M338 20 h28" stroke="{OL}" stroke-width="5" stroke-linecap="round"/><text x="352" y="104" font-family="Noto Sans CJK TC" font-size="34" font-weight="900" text-anchor="middle" fill="{RD}">4:00</text>'+
 qiu(365,375,1.05,"worry","flat",L=(-34,-84,-60,-100),sweat=1))
def bag(x,y,r,s=1):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-26" y="-16" width="52" height="40" rx="6" fill="{CREAM}" stroke="{OL}" stroke-width="{SW}"/><path d="M-12 -16 V-28 H12 V-16" fill="none" stroke="{OL}" stroke-width="{SW}"/><rect x="-14" y="0" width="28" height="9" rx="4" fill="{G}"/></g>'
S[5]=(bag(300,70,-14)+bag(372,58,12)+bag(420,128,-8,.9)+bag(330,150,8)+bag(262,128,-20,.85)+bag(400,200,16,.9)+
 bag(310,300,10)+bag(380,290,-12)+bag(430,330,6,.85)+
 f'<rect x="196" y="226" width="78" height="40" rx="20" fill="{RD}" stroke="{OL}" stroke-width="2.6"/><text x="235" y="255" font-family="Noto Sans CJK TC" font-size="25" font-weight="900" text-anchor="middle" fill="#ffffff">×N</text>'+
 qiu(130,372,1.15,"dizzy","wavy",L=(-36,-110,-30,-142),R=(36,-110,30,-142),sweat=2))
S[6]=(qiu(130,355,1.2,"worry","sad",sweat=1)+counter(305)+cup(300,215,1.6,"#ffffff")+
 f'<circle cx="352" cy="200" r="22" fill="{RD}" stroke="{OL}" stroke-width="2.6"/><text x="352" y="212" font-family="Noto Sans CJK TC" font-size="32" font-weight="900" text-anchor="middle" fill="#ffffff">!</text>'+
 f'<g transform="translate(372,40) rotate(14)"><rect x="0" y="0" width="54" height="76" rx="7" fill="#F4C542" stroke="{OL}" stroke-width="{SW}"/><text x="27" y="54" font-family="Noto Sans CJK TC" font-size="42" font-weight="900" text-anchor="middle" fill="{OL}">!</text></g>'+
 f'<path d="M344 122 l-10 -8 M352 112 l-4 -12" stroke="{OL}" stroke-width="3" stroke-linecap="round"/>')
html='<html><body style="margin:0;background:transparent">'+"".join(f'<svg id="s{i}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 380" width="460" height="380" style="display:block">{S[i]}</svg>' for i in range(1,7))+'</body></html>'
open("scenes.html","w").write(html)
