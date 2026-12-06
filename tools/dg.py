"""Tiny SVG diagram kit in the makingsoftware look: flat pastels, thin black lines, mono caps."""
import os, subprocess, html, math, hashlib, concurrent.futures as cf
PINK='#FF9A9A';PURPLE='#E0B0FF';BLUE='#A0B4FF';CYAN='#4DD8FF';LPINK='#FCE8FC';LBLUE='#C7D2FF'
LCYAN='#B3EAFF';LGREEN='#EAFBF4';LRED='#FFF3F3';GREY='#F3F3F3';YELLOW='#FFF1A8';GREEN='#A8F0C0'
ORANGE='#FFC48A';WHITE='#FFFFFF';BLACK='#000'
def esc(s): return html.escape(str(s),quote=False)
class D:
    def __init__(s,w=1200,h=500,name='d'):
        s.w,s.h,s.name=w,h,name; s.e=[]
        s.defs='<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>'
    def raw(s,x): s.e.append(x); return s
    def rect(s,x,y,w,h,fill=WHITE,stroke=BLACK,sw=1,rx=0,dash=None):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        st=f'stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
        return s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {st}{d}/>')
    def text(s,x,y,t,size=14,anchor='middle',fill=BLACK,weight=400,caps=True,lh=1.25,rot=None):
        lines=str(t).split('\n'); n=len(lines); out=[]
        for i,l in enumerate(lines):
            if caps: l=l.upper()
            yy=y+(i-(n-1)/2)*size*lh+size*0.35
            out.append(f'<text x="{x}" y="{yy:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}">{esc(l)}</text>')
        g=''.join(out)
        if rot: g=f'<g transform="rotate({rot} {x} {y})">{g}</g>'
        return s.raw(g)
    def box(s,x,y,w,h,label='',fill=WHITE,size=14,stroke=BLACK,dash=None,rx=0,tc=BLACK):
        s.rect(x,y,w,h,fill,stroke,1,rx,dash)
        if label!='': s.text(x+w/2,y+h/2,label,size,fill=tc)
        return s
    def line(s,x1,y1,x2,y2,sw=1,dash=None,arrow=False,both=False,stroke=BLACK):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        m=(' marker-end="url(#ar)"' if arrow else '')+(' marker-start="url(#ar)"' if both else '')
        return s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}{m}/>')
    def arrow(s,x1,y1,x2,y2,**k): return s.line(x1,y1,x2,y2,arrow=True,**k)
    def poly(s,pts,fill='none',stroke=BLACK,sw=1,close=True,dash=None):
        p=' '.join(f'{a:.1f},{b:.1f}' for a,b in pts); t='polygon' if close else 'polyline'
        d=f' stroke-dasharray="{dash}"' if dash else ''
        return s.raw(f'<{t} points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def path(s,d,fill='none',stroke=BLACK,sw=1,arrow=False,dash=None):
        m=' marker-end="url(#ar)"' if arrow else ''; da=f' stroke-dasharray="{dash}"' if dash else ''
        return s.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{m}{da}/>')
    def circle(s,x,y,r,fill=WHITE,stroke=BLACK,sw=1,dash=None):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        st=f'stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
        return s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {st}{d}/>')
    def cap(s,x,y,t,size=12,anchor='middle',fill='#000'): return s.text(x,y,t,size,anchor,fill)
    def cells(s,x,y,vals,cw=48,ch=48,fills=None,size=16,gap=0):
        for i,v in enumerate(vals):
            f=fills[i] if isinstance(fills,(list,tuple)) else (fills or WHITE)
            s.box(x+i*(cw+gap),y,cw,ch,v,f,size)
        return s
    def grid(s,x,y,rows,cols,cell,fn=None,stroke=BLACK,label=None,size=11):
        for r in range(rows):
            for c in range(cols):
                f=fn(r,c) if fn else WHITE
                t=''
                if isinstance(f,tuple): f,t=f
                s.rect(x+c*cell,y+r*cell,cell,cell,f,stroke)
                if t!='': s.text(x+c*cell+cell/2,y+r*cell+cell/2,t,size)
        return s
    def table(s,x,y,rows,colw,rowh=34,size=13,header=True,fills=None):
        for r,row in enumerate(rows):
            cx=x
            for c,v in enumerate(row):
                f=GREY if (header and r==0) else (fills(r,c) if fills else WHITE)
                s.box(cx,y+r*rowh,colw[c],rowh,v,f,size); cx+=colw[c]
        return s
    def axes(s,x,y,w,h,xl='',yl='',ticks=None,arrows=True):
        s.arrow(x,y+h,x+w+10,y+h); s.arrow(x,y+h,x,y-10)
        if xl: s.text(x+w/2,y+h+34,xl,12)
        if yl: s.text(x-34,y+h/2,yl,12,rot=-90)
        return s
    def plot(s,x,y,w,h,fn,x0,x1,y0,y1,n=200,stroke=BLACK,sw=2,fill=None):
        pts=[]
        for i in range(n+1):
            t=x0+(x1-x0)*i/n; v=fn(t)
            pts.append((x+w*i/n, y+h-(v-y0)/(y1-y0)*h))
        if fill:
            s.poly([(x,y+h)]+pts+[(x+w,y+h)],fill=fill,stroke='none')
        return s.poly(pts,stroke=stroke,sw=sw,close=False)
    def bars(s,x,y,w,h,vals,vmax=None,fill=BLUE,labels=None,gap=6,size=11):
        vmax=vmax or max(vals); bw=(w-gap*(len(vals)-1))/len(vals)
        for i,v in enumerate(vals):
            bh=h*v/vmax; bx=x+i*(bw+gap)
            s.rect(bx,y+h-bh,bw,bh,fill[i] if isinstance(fill,list) else fill)
            if labels: s.text(bx+bw/2,y+h+16,labels[i],size)
        return s
    def svg(s):
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}">{s.defs}<rect width="100%" height="100%" fill="#fff"/>{"".join(s.e)}</svg>'
HERE=os.path.dirname(os.path.abspath(__file__))
def render_many(items,outdir,scale=2):
    """items: list of (name,D). writes outdir/name.png"""
    os.makedirs(outdir,exist_ok=True); tmp=os.path.join(outdir,'_tmp'); os.makedirs(tmp,exist_ok=True)
    jobs=[]
    only=os.environ.get("ONLY")
    if os.environ.get("RESUME") and not only: items=[i for i in items if not os.path.exists(os.path.join(outdir,i[0]+".png"))]
    if only: items=[i for i in items if i[0] in only.split(",") or not os.path.exists(os.path.join(outdir,i[0]+".png"))]
    for name,d in items:
        hp=os.path.join(tmp,name+'.html'); w,h=d.w,d.h
        open(hp,'w').write(f'<!doctype html><meta charset=utf-8><style>@font-face{{font-family:D;src:url({HERE}/departure.woff2)}}html,body{{margin:0;background:#fff}}svg{{display:block;width:{w*scale}px;height:{h*scale}px}}svg text{{font-family:D,"DejaVu Sans Mono",monospace}}</style>{d.svg()}')
        jobs.append((hp,os.path.join(outdir,name+'.png'),d.w,d.h))
    def run(j):
        hp,png,w,h=j
        subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--force-device-scale-factor=1',f'--window-size={w*scale},{h*scale}',f'--screenshot={png}','--default-background-color=FFFFFFFF','--virtual-time-budget=1500','file://'+hp],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=60)
        return png
    with cf.ThreadPoolExecutor(3) as ex: res=list(ex.map(run,jobs))
    return res

# ---- higher level helpers ----
def _flow(s,x,y,labels,w=140,h=60,gap=50,fills=None,size=13,vertical=False,arrows=True,both=False):
    """row (or column) of boxes joined by arrows. returns list of (x,y)"""
    pos=[]
    for i,l in enumerate(labels):
        f=(fills[i] if isinstance(fills,(list,tuple)) else fills) or WHITE
        bx,by=(x,y+i*(h+gap)) if vertical else (x+i*(w+gap),y)
        s.box(bx,by,w,h,l,f,size); pos.append((bx,by))
        if arrows and i<len(labels)-1:
            if vertical: s.line(bx+w/2,by+h+4,bx+w/2,by+h+gap-4,arrow=True,both=both)
            else: s.line(bx+w+4,by+h/2,bx+w+gap-4,by+h/2,arrow=True,both=both)
    return pos
D.flow=_flow
def _stack(s,x,y,labels,w=300,h=50,fills=None,size=13,gap=0):
    for i,l in enumerate(labels):
        f=(fills[i] if isinstance(fills,(list,tuple)) else fills) or WHITE
        s.box(x,y+i*(h+gap),w,h,l,f,size)
    return s
D.stack=_stack
def _pix(s,x,y,art,cell=20,pal=None,stroke=BLACK,sw=1):
    """art: list of strings; each char looks up pal (dict). '.' = white"""
    pal=pal or {'#':'#000','.':WHITE}
    for r,row in enumerate(art):
        for c,ch in enumerate(row):
            if ch==' ': continue
            s.rect(x+c*cell,y+r*cell,cell,cell,pal.get(ch,WHITE),stroke,sw)
    return s
D.pix=_pix
def _brace(s,x1,x2,y,label='',up=False,size=12):
    d=-10 if up else 10
    s.path(f'M{x1},{y} L{x1},{y+d} L{x2},{y+d} L{x2},{y}')
    if label: s.text((x1+x2)/2,y+d+(-14 if up else 16),label,size)
    return s
D.brace=_brace
def _dim(s,x1,y1,x2,y2,label='',size=12,off=0):
    s.line(x1,y1,x2,y2,arrow=True,both=True)
    if label: s.text((x1+x2)/2+off,(y1+y2)/2-12,label,size)
    return s
D.dim=_dim
def _title(s,t,x=None,y=24,size=13):
    return s.text(x if x is not None else s.w/2,y,t,size)
D.title=_title
def _note(s,x,y,t,size=12,anchor='start'): return s.text(x,y,t,size,anchor)
D.note=_note

def lerp_hex(a,b,t):
    a=[int(a[i:i+2],16) for i in (1,3,5)]; b=[int(b[i:i+2],16) for i in (1,3,5)]
    return '#%02x%02x%02x'%tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def _field(s,x,y,w,h,fn,cell=8,band=0.12,rng=1.0,inside=('#A0B4FF','#E8EDFF'),outside=('#FF9A9A','#FFF0F0'),contour=True):
    """sdf heat map. fn(u,v) with u,v in [0,1]x[0,1] (v down) returns signed distance in same units (1 = field width)."""
    nx,ny=int(w/cell),int(h/cell)
    for j in range(ny):
        for i in range(nx):
            u=(i+.5)/nx; v=(j+.5)/ny; d=fn(u,v)
            t=min(1,abs(d)/rng)
            c=lerp_hex(*(inside if d<0 else outside),t) if False else (lerp_hex(inside[0],inside[1],t) if d<0 else lerp_hex(outside[0],outside[1],t))
            if contour and band and int(abs(d)/band)%2==1: c=lerp_hex(c,'#ffffff',0.35)
            s.raw(f'<rect x="{x+i*cell}" y="{y+j*cell}" width="{cell+0.5}" height="{cell+0.5}" fill="{c}"/>')
    return s
D.field=_field
