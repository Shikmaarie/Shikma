#!/usr/bin/env python3
import math, os, textwrap
OUT="build_dna/pages"; os.makedirs(OUT,exist_ok=True)
B=9; TW,TH=432,648; W=TW+2*B; H=TH+2*B
TEAL="#0f4a50"; TEALD="#0a3a3f"; CREAM="#f6efe4"; GOLD="#d3a96a"; GOLDD="#b08850"; GOLDL="#edd4a2"; CORAL="#f5877b"; INK="#12373b"
R=B+TW-54   # right text edge
L=B+54
CW=R-L
def head(bg):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}pt" height="{H}pt">'
     f'<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="{L}" y1="0" x2="{R}" y2="0"><stop offset="0" stop-color="{GOLDD}"/><stop offset=".5" stop-color="{GOLDL}"/><stop offset="1" stop-color="{GOLD}"/></linearGradient></defs>'
     f'<rect width="{W}" height="{H}" fill="{bg}"/>')
def T(x,y,s,size,fill,fam="Assistant",w=400,anchor="start",op=1,ls=0,id_=None):
    i=f' id="{id_}"' if id_ else ''
    return f'<text{i} x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{size}" fill="{fill}" direction="rtl" text-anchor="{anchor}" opacity="{op}" letter-spacing="{ls}">{s}</text>'
def para(s,y,size,fill,lh,width=38,w=400,x=R,anchor="start"):
    o=[]
    for ln in textwrap.wrap(s,width): o.append(T(x,y,ln,size,fill,w=w,anchor=anchor)); y+=lh
    return "".join(o),y
def helix(x0,x1,yc,A,n,turns,done,col_a,col_b,rung,today=None,flip=True):
    # n rungs from right (day1) to left
    o=[]
    def pt(t,ph):
        x=x1-(x1-x0)*t; y=yc+A*math.sin(2*math.pi*turns*t+ph); return x,y
    for ph,c,wd in ((0,col_a,2.4),(math.pi,col_b,2.4)):
        d="M"+" L".join("%.1f %.1f"%pt(i/400,ph) for i in range(401))
        o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{wd}" stroke-linecap="round"/>')
    for k in range(n):
        t=(k+.5)/n; xa,ya=pt(t,0); xb,yb=pt(t,math.pi)
        if today is not None and k==today:
            o.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="{CORAL}" stroke-width="6" opacity=".28"/><line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="{CORAL}" stroke-width="2.2"/>')
        else:
            op=.9 if k<done else .35
            o.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="{rung}" stroke-width="{1.2 if k<done else .8}" opacity="{op}"/>')
    return "".join(o)
def star(cx,cy,r,fill):
    return f'<path d="M{cx} {cy-r} Q{cx} {cy} {cx+r} {cy} Q{cx} {cy} {cx} {cy+r} Q{cx} {cy} {cx-r} {cy} Q{cx} {cy} {cx} {cy-r}Z" fill="{fill}"/>'
def pg(name,body): open(f"{OUT}/{name}.svg","w").write(body+"</svg>")

# ---------- 1. Month opener ----------
s=head(TEAL)
s+=f'<rect width="{W}" height="{H}" fill="{TEALD}" opacity=".35"/>'
s+=T(R,B+78,"חודש ראשון · 31 ימים",13,GOLDL,w=600,ls=0)
s+=star(R-160,B+73,6,GOLD)
s+=T(R,B+222,"ינואר",190,CREAM,"Karantina",700,id_="mon")
s+=T(R,B+290,"חזון ויעדים",64,"url(#g)","Karantina",700,id_="theme")
s+=f'<line x1="{R-4}" y1="{B+318}" x2="{R-64}" y2="{B+318}" stroke="{GOLD}" stroke-width="2"/>'
p,y=para("שנה חדשה. רוב האנשים פותחים אותה עם רשימת החלטות ושוכחים אותה עד פברואר.",B+366,16.5,CREAM,26,31); s+=p
p,y=para("אני פותחת אותה מהסוף. קודם יעד, אחר כך תוכנית, ורק אז פעולות.",y+10,16.5,CREAM,26,31,w=600); s+=p
s+=T(R,B+518,"יאללה, מתחילים.",30,CORAL,"Karantina",700,id_="yalla")
s+=helix(L,R,B+576,20,31,3.1,31,GOLD,CREAM,CREAM,today=0)
s+=T(R,B+620,"יום 1",11,GOLDL,w=600,id_="d1")+T(L,B+620,"יום 31",11,GOLDL,w=600,anchor="end")
pg("1_month_opener",s)

# ---------- 2. Daily page ----------
s=head(CREAM)
s+=T(R,B+52,"ינואר · חזון ויעדים",11.5,GOLDD,w=600,ls=.3)
s+=T(L,B+52,"007",11.5,GOLDD,w=600,anchor="end")
s+=f'<line x1="{L}" y1="{B+62}" x2="{R}" y2="{B+62}" stroke="{GOLD}" stroke-width=".8" opacity=".6"/>'
s+=T(R,B+166,"01",150,TEAL,"Karantina",700,id_="num")
s+=T(R-108,B+166,"בינואר",30,GOLDD,"Karantina",700,id_="bin")
s+=T(R,B+228,"אין לאלוהים תקציב.",54,TEAL,"Karantina",700,id_="h1")
s+=T(R,B+278,"אל תפחדו לבקש.",54,TEAL,"Karantina",700,id_="h2")
p,y=para("זה העמוד הראשון. מכאן מתחילה שנה שלמה, משפט אחד ומשימה אחת בכל יום.",B+318,14.5,INK,23,44); s+=p
p,y=para("ואני רוצה שתתחילו אותה בגדול.",y+6,14.5,INK,23,44,w=600); s+=p
p,y=para("רוב האנשים מבקשים מעט כי הם מפחדים להתאכזב. לאלוהים אין גבולות, אז למה לא לבקש?",y+6,14.5,INK,23,44); s+=p
by=B+486; bh=100
s+=f'<rect x="{L}" y="{by}" width="{CW}" height="{bh}" rx="6" fill="{TEAL}"/>'
s+=f'<rect x="{R-5}" y="{by}" width="5" height="{bh}" rx="2" fill="{GOLD}"/>'
s+=T(R-22,by+27,"המשימה של היום",21,GOLDL,"Karantina",700,id_="task")
s+=f'<rect x="{L+14}" y="{by+12}" width="62" height="20" rx="10" fill="none" stroke="{GOLD}" stroke-width="1"/>'+T(L+45,by+26,"עד 10 דק׳",10.5,GOLDL,w=600,anchor="middle")
p,_=para("תכתבו בראש דף ריק מה אתם באמת רוצים שיקרה עד 31 בדצמבר. בלי לצמצם ובלי להתבייש. תשמרו את הדף בתוך הספר.",by+52,13.2,CREAM,20,50,x=R-22); s+=p
s+=helix(L,R,B+604,13,31,3.1,0,GOLDD,TEAL,TEAL,today=0)
s+=T(R,B+634,"יום 1 מתוך 365",10.5,GOLDD,w=600,id_="foot")
pg("2_daily_page",s)

# ---------- 3. Monthly summary ----------
s=head(CREAM)
s+=T(R,B+52,"ינואר · חזון ויעדים",11.5,GOLDD,w=600,ls=.3)
s+=T(L,B+52,"044",11.5,GOLDD,w=600,anchor="end")
s+=f'<line x1="{L}" y1="{B+62}" x2="{R}" y2="{B+62}" stroke="{GOLD}" stroke-width=".8" opacity=".6"/>'
s+=helix(L,R,B+104,18,31,3.1,31,GOLDD,TEAL,GOLDD)
s+=T(R,B+176,"סיכום חודש ינואר",50,TEAL,"Karantina",700,id_="sum")
s+=T(R,B+206,"לפני שממשיכים לחודש הבא, שלוש שאלות.",14.5,INK,w=400)
qs=["מה התובנה הכי גדולה שלכם מהחודש הזה?","איזו החלטה אתם לוקחים איתכם לחודש הבא?","ואיזו משימה עוד מחכה לכם? תעשו אותה השבוע."]
y=B+246
for i,q in enumerate(qs,1):
    s+=f'<circle cx="{R-13}" cy="{y-5}" r="13" fill="{TEAL}"/>'+T(R-13,y+1,str(i),19,GOLDL,"Karantina",700,"middle")
    s+=T(R-36,y,q,15,TEAL,w=600)
    for k in range(3):
        yy=y+30+k*24
        s+=f'<line x1="{L}" y1="{yy}" x2="{R}" y2="{yy}" stroke="{GOLD}" stroke-width=".7" opacity=".7"/>'
    y+=128
# year strip
s+=T(R,B+630,"12 חודשים. הראשון מאחוריכם.",10.5,GOLDD,w=600)
for m in range(12):
    cx=L+20+m*14; 
    s+=f'<circle cx="{cx}" cy="{B+626}" r="4.2" fill="{TEAL if m==11 else "none"}" stroke="{GOLDD}" stroke-width="1" opacity="{1 if m==11 else .6}"/>'
pg("3_month_summary",s)
