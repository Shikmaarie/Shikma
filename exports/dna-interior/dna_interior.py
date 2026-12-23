#!/usr/bin/env python3
"""ה-DNA היומי: interior in the visual system of 'עושר בין דורי' (Rubik, teal, pale-teal bubbles, dashed lines).
Output: build_int/book.html (fixed 441x666pt pages); render with render_int.js."""
import re, html, math, base64, os
OUT="build_int"; os.makedirs(OUT,exist_ok=True)
E=lambda s: html.escape(s,quote=False)
lines=[l.rstrip("\n") for l in open("dna/compact.txt",encoding="utf-8")]
MONTHS=["ינואר","פברואר","מרץ","אפריל","מאי","יוני","יולי","אוגוסט","ספטמבר","אוקטובר","נובמבר","דצמבר"]
MLEN=[31,28,31,30,31,30,31,31,30,31,30,31]
TEAL="#0f4a50"; ACC="#198e99"; INK="#212b2d"; BUB="#e7f0f1"; BORD="#bdd5d8"; DASH="#9fc5c9"; GOLD="#c4a574"; PALE="#c6e1e4"; BEIGE="#e3cfa6"; GRAY="#6e7476"

# ---------- parse ----------
mi=[i for i,l in enumerate(lines) if re.match(r"^[א-ת]+ \| ",l)]
sumi=[i for i,l in enumerate(lines) if l.startswith("סיכום חודש")]
whatnow=lines.index("ומה עכשיו?")
datere=re.compile(r"^(\d+) ב("+"|".join(MONTHS)+r")(?: \(.*\))?$")
months=[]
for k,i in enumerate(mi):
    name,theme=[x.strip() for x in lines[i].split("|")]
    end=sumi[k]
    days=[];intro=[];cur=None
    for l in lines[i+1:end]:
        m=datere.match(l)
        if m:
            cur={"d":int(m.group(1)),"label":l,"body":[]}; days.append(cur)
        elif cur is None: intro.append(l)
        else: cur["body"].append(l)
    for d in days:
        b=d["body"]; d["head"]=b[0]
        t=[x for x in b if x.startswith("המשימה של היום:")]
        d["task"]=t[0].split(":",1)[1].strip() if t else ""
        d["para"]=[x for x in b[1:] if not x.startswith("המשימה של היום:")]
    qs=lines[sumi[k]+2:sumi[k]+5] if True else []
    months.append({"name":name,"theme":theme,"intro":intro,"days":days,"q":qs,"n":k+1})
closing=lines[whatnow+1:]
assert sum(len(m["days"]) for m in months)==366, sum(len(m["days"]) for m in months)

# ---------- art ----------
def star(cx,cy,r,fill):
    return f'<path d="M{cx} {cy-r} Q{cx} {cy} {cx+r} {cy} Q{cx} {cy} {cx} {cy+r} Q{cx} {cy} {cx-r} {cy} Q{cx} {cy} {cx} {cy-r}Z" fill="{fill}"/>'
def star_svg(sz=18,fill=ACC): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 20 20">{star(10,10,10,fill)}</svg>'
def leaf(x,y,ang,s,fill):
    return f'<path transform="translate({x:.1f} {y:.1f}) rotate({ang})" d="M0 0 C{s*.35} {-s*.5} {s*.9} {-s*.45} {s} 0 C{s*.9} {s*.45} {s*.35} {s*.5} 0 0Z" fill="{fill}"/>'
def helix_art(n=None,w=190,h=300):
    """pale-teal DNA 'tree' (same role as the tree in book 1): double helix sprouting leaves; rung n (1..12) is gold."""
    cx=w/2; A=w*0.26; turns=2.0; top=46; bot=h-8
    def pt(t,ph): return cx+A*math.sin(2*math.pi*turns*t+ph), top+(bot-top)*t
    o=[]
    for ph in (0,math.pi):
        d="M"+" L".join("%.1f %.1f"%pt(i/400,ph) for i in range(401))
        o.append(f'<path d="{d}" fill="none" stroke="{PALE}" stroke-width="3.6" stroke-linecap="round"/>')
    for k in range(12):
        t=0.03+0.94*k/11; xa,ya=pt(t,0); xb,yb=pt(t,math.pi); g=(n==k+1)
        if abs(xa-xb)<8: continue
        col=BEIGE if g else PALE
        o.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="{col}" stroke-width="{3.6 if g else 2}" stroke-linecap="round"/>')
        if g: o.append(f'<circle cx="{xa:.1f}" cy="{ya:.1f}" r="4" fill="{col}"/><circle cx="{xb:.1f}" cy="{yb:.1f}" r="4" fill="{col}"/>')
    if n:  # month rung may fall at a crossing: add a gold knot there so progress is always visible
        t=0.03+0.94*(n-1)/11; xa,ya=pt(t,0); xb,yb=pt(t,math.pi)
        if abs(xa-xb)<8: o.append(f'<circle cx="{(xa+xb)/2:.1f}" cy="{ya:.1f}" r="5.5" fill="{BEIGE}"/>')
    # sprouting leaves at the top, like the tree crown
    for ang,s_,dx in ((-90,26,0),(-128,22,-6),(-52,22,6),(-150,17,-10),(-30,17,10)):
        o.append(leaf(cx+dx,top-2,ang,s_,PALE))
    # leaves on the strands' outer crests
    for j in range(4):
        t=(j+.25)/(turns*2)+0.0
        x,y=pt(t,0); o.append(leaf(x+2,y,-30,16,PALE))
        x,y=pt(t+.25/(turns*2)*2,math.pi); o.append(leaf(x-2,y,-150,16,PALE))
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{"".join(o)}</svg>'

# ---------- page builders ----------
pages=[]   # each: dict(kind, html, foot(None|str), toc=None)
def add(kind,body,foot=None,cls=""): pages.append({"kind":kind,"html":body,"foot":foot,"cls":cls}); return len(pages)
def P(t): return f'<p>{E(t)}</p>'
def bubble(t): return f'<div class="bubble"><span>{E(t)}</span></div>'
def sub(t): return f'<h3><i></i>{E(t)}</h3>'
def dropcap_p(t): return f'<div class="dc"><span class="cap">{E(t[0])}</span><p>{E(t[1:])}</p></div>'
def opener(title,subtitle="",n=None):
    return f'<div class="op"><h1>{E(title)}</h1>{f"<div class=opsub>{E(subtitle)}</div>" if subtitle else ""}<div class="art">{helix_art(n)}</div></div>'
def chapter_head(label,title):
    return f'<div class="ch">{star_svg(20,ACC)}<div class="lab">{E(label)}</div><h2>{E(title)}</h2></div>'

# 1 title page
logo64=base64.b64encode(open("build/logo_teal.png","rb").read()).decode()
add("title",f'<div class="tp"><h1>ה-DNA היומי</h1><div class="tps">משפט אחד ומשימה אחת, בכל יום</div><div class="tps2">365 ימים. עד 10 דקות ביום. היום, לא מחר.</div><img class="logo" src="data:image/png;base64,{logo64}"></div>')
# 2 copyright page (verso of the title page; the ISBN must be printed here per the ISBN agency letter)
add("copy",'<div class="cp"><div class="cpt">ה-DNA היומי</div><div class="cpa">רחלי חדד</div>'
    '<p>כל הזכויות שמורות. אין להעתיק, לשכפל או להפיץ חלק כלשהו מהספר ללא אישור בכתב מהמחברת.</p>'
    '<div class="ph">[להשלים לפני ההדפסה: שנת הוצאה, הוצאה לאור, בית דפוס, עריכה ועיצוב]</div>'
    '<div class="isbn">ISBN 978-965-596-771-5</div></div>')
# 3 TOC placeholder (filled later)
toc_idx=add("toc","__TOC__")
# intro
front_open=add("opener",opener("לפני שמתחילים",""),)
fl=lines
a=[fl[2],fl[3],fl[4]]
add("text",chapter_head("הקדמה","לפני שמתחילים")+dropcap_p(a[0])+P(a[1])+P(a[2])+bubble(fl[5]),"לפני שמתחילים")
add("text",sub(fl[6])+f'<p class="lead">{E(fl[7])}</p>'+P(fl[8])+P(fl[9])+sub(fl[10])+P(fl[11])+P(fl[12])+P(fl[13]),"לפני שמתחילים")
add("text",sub(fl[14])+bubble(fl[15])+f'<p class="yalla">{E(fl[16])}</p><p class="sig">{E(fl[17])}</p>',"לפני שמתחילים")

# months
mpage={}
doy=0
for m in months:
    name,theme=m["name"],m["theme"]; k=m["n"]
    mpage[k]=add("opener",opener(name,theme,k))
    intro=m["intro"]; chips=[x for x in intro if re.match(r"^\d+ ימים",x) and len(x)<32]
    paras=[x for x in intro if x not in chips and x!="יאללה, מתחילים."]
    body=chapter_head(f"חודש {k}",theme)
    body+=dropcap_p(paras[0])+"".join(P(x) for x in paras[1:])
    body+=f'<div class="chip">{E(chips[0]) if chips else ""}</div>' if chips else ""
    if "יאללה, מתחילים." in intro: body+=bubble("יאללה, מתחילים.")
    add("text",body,f"{name} · {theme}")
    for d in m["days"]:
        bonus="בונוס" in d["label"]
        if not bonus: doy+=1
        lab=d["label"] if not bonus else f'{d["d"]} ב{name} · עמוד בונוס'
        sm=f'יום {doy} מתוך 365' if not bonus else "שנה מעוברת"
        paras="".join(P(x) for x in d["para"])
        task=E(d["task"])
        body=(f'<div class="dh"><span class="dd">{star_svg(13,ACC)}<b>{E(lab if not bonus else lab)}</b></span><span class="dn">{sm}</span></div>'
              f'<div class="bubble big"><span>{E(d["head"])}</span></div>'
              f'<div class="dbody">{paras}</div>'
              f'<div class="task"><div class="tk"><span class="tn">{star_svg(15,"#f6efe4")}</span><b>המשימה של היום</b><em>עד 10 דקות</em></div>'
              f'<div class="tt">{task}</div><div class="lines"></div></div>')
        add("day",body,f"{name} · {theme}")
    q=m["q"]
    sb=(f'<div class="sh"><div class="sl">סיכום חודש</div><div class="row"><span class="num">{k}</span><h2>{E(name)} · {E(theme)}</h2></div></div>'
        f'<div class="dash"></div><div class="intro2">לפני שממשיכים לחודש הבא, שלוש שאלות:</div>'
        +"".join(f'<div class="qbox"><span class="qn">{i+1}</span><div class="qq">{E(qq)}</div><div class="lines"></div></div>' for i,qq in enumerate(q)))
    add("sum",sb,f"{name} · {theme}")

# closing
cl=closing
sig_i=cl.index("רחלי")
closing_idx=len(pages)+1
body=chapter_head("סיום","ומה עכשיו?")
rest=[x for x in cl[:sig_i]]
first=rest[0]; others=rest[1:]
body+=dropcap_p(first)
for x in others:
    if x.startswith("["): body+=f'<div class="ph">{E(x)}</div>'
    elif x=="נתראה שם.": body+=f'<p class="yalla">{E(x)}</p>'
    else: body+=P(x)
body+=f'<p class="sig">{E(cl[sig_i])}</p>'
add("text",body,"ומה עכשיו?")
add("text",'<div class="ch">'+star_svg(20,ACC)+'<div class="lab">אודות המחברת</div><h2>רחלי חדד</h2></div>'
    +'<p>מאסטרית בעסקים וחופש כלכלי. התחילה בגיל 20 בלי רקע ובלי עורף פיננסי, ובנתה שלושה עסקים שמכניסים שש ספרות בחודש.</p>'
    +'<p>לימדה למעלה מ-1,000 בעלי עסקים ומשפחות להכפיל הכנסות, לבנות עסק שעובד בלעדיה ולהעביר עושר הלאה.</p>'
    +'<div class="ph">[טיוטה: נוסח אודות המחברת ממתין לאישור של רחלי]</div>',"אודות המחברת")
add("end",f'<div class="tp end"><img class="logo" src="data:image/png;base64,{logo64}"></div>')
if len(pages)%2: add("blank","")

# TOC
rows=[("הקדמה","לפני שמתחילים",front_open)]+[(f"חודש {m['n']}",f"{m['name']} · {m['theme']}",mpage[m['n']]) for m in months]+[("סיום","ומה עכשיו?",closing_idx)]
toc='<h1 class="tt1">תוכן העניינים</h1><div class="toc">'+"".join(f'<div class="tr"><span class="tl">{E(a)}</span><span class="tm">{E(b)}</span><span class="tp2">{n}</span></div>' for a,b,n in rows)+'</div>'
pages[toc_idx-1]["html"]=toc

CSS=open("interior.css",encoding="utf-8").read().replace("__TEAL__",TEAL).replace("__ACC__",ACC).replace("__INK__",INK).replace("__BUB__",BUB).replace("__BORD__",BORD).replace("__DASH__",DASH).replace("__GOLD__",GOLD).replace("__GRAY__",GRAY)
out=['<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>ה-DNA היומי</title><style>'+CSS+'</style></head><body>']
for i,p in enumerate(pages,1):
    foot=""
    if p["foot"]:
        side="l" if i%2 else "r"
        foot=f'<div class="foot {side}"><b>{i}</b><s></s><span>{E(p["foot"])}</span></div>'
    out.append(f'<section class="pg {p["kind"]}" data-n="{i}"><div class="wrap">{p["html"]}</div>{foot}</section>')
out.append("</body></html>")
open(f"{OUT}/book.html","w",encoding="utf-8").write("\n".join(out))
print("pages",len(pages), "days",doy)
