from dg import *
import math as m, colorsys, random
B='#2244ff'
def clamp(v): return max(0.0,min(1.0,v))
def lum(c): return 0.3*c[0]+0.59*c[1]+0.11*c[2]
def clipc(c):
    l=lum(c); n=min(c); x=max(c)
    if n<0: c=[l+(v-l)*l/(l-n) for v in c]
    if x>1: c=[l+(v-l)*(1-l)/(x-l) for v in c]
    return c
def setlum(c,l):
    d=l-lum(c); return clipc([v+d for v in c])
def sat(c): return max(c)-min(c)
def setsat(c,s):
    idx=sorted(range(3),key=lambda i:c[i]); o=[0,0,0]
    mn,md,mx=idx
    if c[mx]>c[mn]:
        o[md]=(c[md]-c[mn])*s/(c[mx]-c[mn]); o[mx]=s
    return o
def sep(f):
    return lambda b,s:[f(b[i],s[i]) for i in range(3)]
def hardlight(b,s): return b*s*2 if s<=0.5 else 1-(1-b)*(1-(2*s-1))*1 if False else (2*b*s if s<=0.5 else b+(2*s-1)-b*(2*s-1))
def softlight(b,s):
    if s<=0.5: return b-(1-2*s)*b*(1-b)
    d=((16*b-12)*b+4)*b if b<=0.25 else m.sqrt(b)
    return b+(2*s-1)*(d-b)
MODES={
 'NORMAL':lambda b,s:list(s),
 'DARKEN':sep(min),'MULTIPLY':sep(lambda b,s:b*s),
 'COLOR BURN':sep(lambda b,s:1 if b>=1 else (0 if s<=0 else 1-min(1,(1-b)/s))),
 'LIGHTEN':sep(max),'SCREEN':sep(lambda b,s:b+s-b*s),
 'COLOR DODGE':sep(lambda b,s:0 if b<=0 else (1 if s>=1 else min(1,b/(1-s)))),
 'OVERLAY':sep(lambda b,s:hardlight(s,b)),
 'SOFT LIGHT':sep(softlight),'HARD LIGHT':sep(hardlight),
 'DIFFERENCE':sep(lambda b,s:abs(b-s)),'EXCLUSION':sep(lambda b,s:b+s-2*b*s),
 'HUE':lambda b,s:setlum(setsat(s,sat(b)),lum(b)),
 'SATURATION':lambda b,s:setlum(setsat(b,sat(s)),lum(b)),
 'COLOR':lambda b,s:setlum(s,lum(b)),
 'LUMINOSITY':lambda b,s:setlum(b,lum(s)),
}
def hx(c): return '#%02x%02x%02x'%tuple(int(round(clamp(v)*255)) for v in c)
def base_at(u,v): # warm landscape-ish gradient
    return [0.95-0.5*v, 0.55+0.2*u-0.3*v, 0.25+0.5*v*u+0.1]
def blend_at(u,v): # cool vertical-ish gradient
    return [0.2+0.2*u, 0.45+0.1*v, 0.8-0.3*v]
def tile(d,x,y,w,h,fn,n=24,stroke=BLACK):
    cw=w/n; ch=h/(n*h/w)
    rows=int(round(n*h/w))
    for j in range(rows):
        for i in range(n):
            c=fn((i+0.5)/n,(j+0.5)/rows)
            d.rect(x+i*cw,y+j*h/rows,cw+0.6,h/rows+0.6,hx(c),'none',0)
    d.rect(x,y,w,h,'none',stroke,1)
def mode_tile(d,x,y,w,h,mode,n=24):
    f=MODES[mode]; tile(d,x,y,w,h,lambda u,v:f(base_at(u,v),blend_at(u,v)),n)
def swatch(d,x,y,w,h,c,label='',size=11):
    d.rect(x,y,w,h,hx(c),BLACK,1)
    if label: d.text(x+w/2,y+h+16,label,size)
def ramp(d,x,y,w,h,fn,n=32):
    for i in range(n): d.rect(x+i*w/n,y,w/n+0.6,h,hx(fn(i/(n-1))),'none',0)
    d.rect(x,y,w,h,'none',BLACK,1)
def curve(d,x,y,w,h,fn,xl='BASE',yl='RESULT',stroke=B,sw=3,extra=()):
    d.axes(x,y,w,h,xl,yl)
    d.plot(x,y,w,h,fn,0,1,0,1,n=120,stroke=stroke,sw=sw)
    for f,c in extra: d.plot(x,y,w,h,f,0,1,0,1,n=120,stroke=c,sw=2)
def svgcircles(d,x,y,r,gap,tag,A,Bc,regs,both=None):
    ax,bx=x,x+gap; cy=y
    d.defs=d.defs.replace('</defs>','<clipPath id="ca%s"><circle cx="%d" cy="%d" r="%d"/></clipPath><clipPath id="cb%s"><circle cx="%d" cy="%d" r="%d"/></clipPath><clipPath id="na%s" clip-rule="evenodd"><path clip-rule="evenodd" d="M%d %dh%dv%dh-%dz M%d %da%d %d 0 1 0 %d 0a%d %d 0 1 0 -%d 0z"/></clipPath><clipPath id="nb%s" clip-rule="evenodd"><path clip-rule="evenodd" d="M%d %dh%dv%dh-%dz M%d %da%d %d 0 1 0 %d 0a%d %d 0 1 0 -%d 0z"/></clipPath></defs>'%(tag,ax,cy,r,tag,bx,cy,r,tag,ax-300,cy-300,1000,1000,1000,ax-r,cy,r,r,2*r,r,r,2*r,tag,ax-300,cy-300,1000,1000,1000,bx-r,cy,r,r,2*r,r,r,2*r))
    # regions: 'a' A-only,'b' B-only,'ab' both. regs maps region->color or None
    ca=A; cb=Bc
    if regs.get('a'): d.raw('<g clip-path="url(#nb%s)"><circle cx="%d" cy="%d" r="%d" fill="%s"/></g>'%(tag,ax,cy,r,regs['a']))
    if regs.get('b'): d.raw('<g clip-path="url(#na%s)"><circle cx="%d" cy="%d" r="%d" fill="%s"/></g>'%(tag,bx,cy,r,regs['b']))
    if regs.get('ab'): d.raw('<g clip-path="url(#ca%s)"><circle cx="%d" cy="%d" r="%d" fill="%s"/></g>'%(tag,bx,cy,r,regs['ab']))
    d.raw('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#000" stroke-dasharray="3 3"/><circle cx="%d" cy="%d" r="%d" fill="none" stroke="#000" stroke-dasharray="3 3"/>'%(ax,cy,r,bx,cy,r))
def figs():
    F={}
    # 1 blend concept
    d=D(1200,400); d.title('A BLEND MODE MIXES TWO COLORS INTO A THIRD')
    base=[0.9,0.5,0.2]; sc=[0.3,0.5,0.9]
    swatch(d,100,100,200,160,base,'BASE (BOTTOM LAYER)',12); d.text(340,190,'+',32); swatch(d,380,100,200,160,sc,'BLEND / SOURCE (TOP LAYER)',12)
    d.arrow(620,180,720,180); d.box(730,150,160,60,'BLEND MODE',YELLOW,13); d.arrow(895,180,985,180); swatch(d,990,100,160,160,MODES['MULTIPLY'](base,sc),'RESULT',12)
    d.text(600,350,'THE MODE IS THE FUNCTION THAT TURNS (BASE, BLEND) INTO ONE NEW COLOR, PIXEL BY PIXEL.',12)
    F['concept']=d
    # 2 per channel
    d=D(1200,480); d.title('IT HAPPENS ONE CHANNEL AT A TIME')
    rows=[['','RED','GREEN','BLUE'],['BASE','0.90','0.50','0.20'],['BLEND','0.30','0.50','0.90'],['MULTIPLY','0.27','0.25','0.18']]
    d.table(100,80,rows,[200,200,200,200],64,15,fills=lambda r,c:YELLOW if r==3 and c>0 else WHITE)
    d.text(600,390,'0.90 x 0.30 = 0.27     0.50 x 0.50 = 0.25     0.20 x 0.90 = 0.18',13)
    d.text(600,430,'CHANNEL VALUES ARE TREATED AS NUMBERS FROM 0 TO 1 (0 TO 255 DIVIDED BY 255).',12)
    swatch(d,980,110,140,100,MODES['MULTIPLY'](base,sc),'RESULT')
    F['perchannel']=d
    # 3 normal with opacity
    d=D(1200,420); d.title('NORMAL MODE AND OPACITY')
    for k,a in enumerate([1.0,0.6,0.3,0.0]):
        x=60+k*280; swatch(d,x,90,200,150,[base[i]*(1-a)+sc[i]*a for i in range(3)],'OPACITY %d%%'%int(a*100),13)
    d.text(600,330,'result = base x (1 - opacity) + blend x opacity',15)
    d.text(600,370,'EVERY MODE USES THE SAME OPACITY MIX ON TOP OF ITS OWN RESULT.',12)
    F['normal']=d
    # 4 Porter-Duff regions
    d=D(1200,440); d.title('PORTER AND DUFF: FOUR POSSIBLE STATES FOR A PIXEL')
    svgcircles(d,330,220,110,170,'r',None,None,{'a':'#FF9A9A','b':'#A0B4FF','ab':'#D9B3F5'})
    d.text(250,220,'A ONLY',12); d.text(415,220,'BOTH',12); d.text(580,220,'B ONLY',12); d.text(415,380,'AND NEITHER: OUTSIDE BOTH',12)
    d.text(900,160,'EVERY OPERATION DECIDES,\nFOR EACH OF THESE REGIONS,\nWHETHER TO KEEP A, KEEP B\nOR KEEP NOTHING.',13,'start')
    F['pdregions']=d
    # 5 PD operators
    d=D(1200,720); d.title('THE 12 PORTER-DUFF OPERATORS')
    RA='#FF9A9A'; RB='#A0B4FF'
    ops=[('CLEAR',{}),('A',{'a':RA,'ab':RA}),('B',{'b':RB,'ab':RB}),('A OVER B',{'a':RA,'b':RB,'ab':RA}),('B OVER A',{'a':RA,'b':RB,'ab':RB}),('A IN B',{'ab':RA}),('B IN A',{'ab':RB}),('A OUT B',{'a':RA}),('B OUT A',{'b':RB}),('A ATOP B',{'b':RB,'ab':RA}),('B ATOP A',{'a':RA,'ab':RB}),('XOR',{'a':RA,'b':RB})]
    for i,(nm,rg) in enumerate(ops):
        cx=60+(i%4)*290; cy=100+(i//4)*210
        svgcircles(d,cx+45,cy+45,40,60,'o%d'%i,None,None,rg)
        d.text(cx+75,cy+130,nm,13)
    F['pdops']=d
    # 6 PD formula
    d=D(1200,380); d.title('COMPOSITING WITH ALPHA')
    d.box(100,90,1000,60,'A OVER B:   result = A + B x (1 - alpha_A)',YELLOW,17)
    d.text(600,210,'WHERE A IS OPAQUE, A WINS. WHERE A IS TRANSPARENT, B SHOWS THROUGH.',13)
    d.text(600,250,'IN BETWEEN, THEY MIX IN PROPORTION TO A\'S ALPHA.',13)
    d.text(600,310,'BLEND MODES ARE APPLIED FIRST; THIS "OVER" STEP THEN PUTS THE RESULT ON THE PAGE.',12)
    F['alpha']=d
    # 7 Photoshop 3.0 modes
    names=['NORMAL','DISSOLVE','MULTIPLY','SCREEN','OVERLAY','DIFFERENCE','DARKEN','LIGHTEN','HUE','SATURATION','COLOR','LUMINOSITY']
    d=D(1200,720); d.title('THE 12 MODES OF PHOTOSHOP 3.0 (1994), COMPUTED')
    for i,nm in enumerate(names):
        x=60+(i%4)*285; y=70+(i//4)*210
        if nm=='DISSOLVE':
            random.seed(4); 
            tile(d,x,y,240,150,lambda u,v:(blend_at(u,v) if random.random()<0.5 else base_at(u,v)),24)
        else: mode_tile(d,x,y,240,150,nm)
        d.text(x+120,y+172,nm,13)
    F['ps3']=d
    # 8 base and blend sources
    d=D(1200,380); d.title('THE TWO INPUT LAYERS USED FOR EVERY TILE')
    tile(d,160,100,300,180,base_at,30); d.text(310,310,'BASE',14); d.text(560,200,'+',34); tile(d,640,100,300,180,blend_at,30); d.text(790,310,'BLEND',14)
    F['inputs']=d
    # 9 groups
    d=D(1200,520); d.title('DARKROOM GROUPS')
    groups=[('DARKEN',['DARKEN','MULTIPLY','COLOR BURN'],LBLUE),('LIGHTEN',['LIGHTEN','SCREEN','COLOR DODGE'],YELLOW),('CONTRAST',['OVERLAY','SOFT LIGHT','HARD LIGHT'],LPINK),('INVERSION',['DIFFERENCE','EXCLUSION'],LGREEN),('COMPONENT',['HUE','SATURATION','COLOR','LUMINOSITY'],LCYAN)]
    for i,(g,ms,c) in enumerate(groups):
        x=40+i*230; d.box(x,70,210,50,g,c,14)
        for j,mn in enumerate(ms): d.box(x,135+j*55,210,45,mn,WHITE,12)
    d.text(600,450,'SAME CATEGORIES SINCE 1994. NEW MODES JUST JOIN A GROUP.',12)
    F['groups']=d
    # 10 darken/lighten curves
    d=D(1200,460); d.title('DARKEN AND LIGHTEN: MIN AND MAX')
    for k,(nm,fn) in enumerate([('DARKEN',min),('LIGHTEN',max)]):
        x=80+k*580; d.axes(x,80,420,260,'BASE','RESULT')
        d.plot(x,80,420,260,lambda t:fn(t,0.5),0,1,0,1,n=100,stroke=B,sw=3); d.plot(x,80,420,260,lambda t:t,0,1,0,1,stroke='#bbb',sw=1)
        d.text(x+210,402,nm+' WITH BLEND = 0.5',13)
    F['dlcurve']=d
    # 11 darken channelwise
    d=D(1200,500); d.title('DARKEN KEEPS THE SMALLER VALUE OF EACH CHANNEL')
    b2=[0.8,0.3,0.6]; s2=[0.4,0.7,0.5]
    rows=[['','R','G','B'],['BASE','0.80','0.30','0.60'],['BLEND','0.40','0.70','0.50'],['DARKEN','0.40','0.30','0.50']]
    d.table(80,80,rows,[160,120,120,120],56,14,fills=lambda r,c:YELLOW if r==3 and c>0 else WHITE)
    swatch(d,700,90,130,100,b2,'BASE'); swatch(d,860,90,130,100,s2,'BLEND'); swatch(d,1020,90,130,100,MODES['DARKEN'](b2,s2),'DARKEN')
    d.text(600,400,'RED COMES FROM THE BLEND, GREEN FROM THE BASE, BLUE FROM THE BLEND.',12)
    d.text(600,430,'THE RESULT CAN BE A COLOR NEITHER LAYER CONTAINS.',12)
    F['darkenchan']=d
    # 12 darken/lighten tiles
    d=D(1200,380); d.title('DARKEN AND LIGHTEN ON THE SAMPLE LAYERS')
    for k,nm in enumerate(['DARKEN','LIGHTEN']): mode_tile(d,160+k*500,90,380,200,nm,30); d.text(350+k*500,325,nm,14)
    F['dltile']=d
    # 13 multiply curves
    d=D(1200,460); d.title('MULTIPLY: THE RESULT IS NEVER BRIGHTER')
    curve(d,100,80,420,260,lambda t:t*0.5,extra=[(lambda t:t*0.25,'#118811'),(lambda t:t*0.75,'#d33'),(lambda t:t*1.0,'#bbb')])
    d.text(600,130,'BLEND 1.0 (WHITE): UNCHANGED',12,'start',fill='#666'); d.text(600,180,'BLEND 0.75',12,'start',fill='#d33'); d.text(600,230,'BLEND 0.5',12,'start',fill=B); d.text(600,280,'BLEND 0.25',12,'start',fill='#118811'); d.text(600,330,'BLEND 0.0 (BLACK): ALWAYS BLACK',12,'start')
    F['mulcurve']=d
    # 14 multiply as transparencies
    d=D(1200,420); d.title('MULTIPLY: LIGHT PASSING THROUGH TWO FILTERS')
    d.rect(80,150,120,120,'#FFF1A8'); d.text(140,300,'LIGHT',12)
    d.arrow(210,210,320,210); d.rect(330,130,80,160,'#ffb0b0'); d.text(370,320,'FILTER 1\n60% PASSES',11); d.arrow(420,210,530,210); d.rect(540,130,80,160,'#b0c4ff'); d.text(580,320,'FILTER 2\n50% PASSES',11); d.arrow(630,210,740,210)
    d.rect(750,150,120,120,'#e5d0c8'); d.text(810,300,'0.6 x 0.5 = 30%',12)
    d.text(1000,200,'EVERY LAYER CAN ONLY\nTAKE LIGHT AWAY.',13)
    F['multrans']=d
    # 15 multiply tile
    d=D(1200,400); d.title('MULTIPLY')
    mode_tile(d,80,90,300,190,'MULTIPLY',30); d.text(230,310,'RESULT',12)
    ramp(d,480,100,300,60,lambda t:[t]*3); d.text(630,185,'BASE RAMP',11); ramp(d,480,200,300,60,lambda t:[t*0.5]*3); d.text(630,285,'x 50% GREY = HALF AS BRIGHT',11)
    d.text(950,160,'x WHITE = SAME\nx BLACK = BLACK',13,'start')
    F['multile']=d
    # 16 screen chain
    d=D(1200,420); d.title('SCREEN = INVERT, MULTIPLY, INVERT')
    d.flow(40,120,['b = 0.4\ns = 0.5','INVERT\n0.6 and 0.5','MULTIPLY\n0.30','INVERT\n0.70'],250,100,50,[LBLUE,LCYAN,YELLOW,LGREEN],13)
    d.text(600,300,'screen(b, s) = 1 - (1 - b)(1 - s) = b + s - b s',16)
    d.text(600,340,'THE RESULT IS NEVER DARKER THAN EITHER INPUT.',12)
    F['screenchain']=d
    # 17 screen vs multiply curves
    d=D(1200,460); d.title('MULTIPLY AND SCREEN ARE MIRRORS')
    for k,(nm,fn) in enumerate([('MULTIPLY',lambda t:t*0.5),('SCREEN',lambda t:t+0.5-t*0.5)]):
        x=80+k*580; curve(d,x,80,420,260,fn,extra=[(lambda t:t,'#bbb')]); d.text(x+210,402,nm+' WITH BLEND = 0.5',13)
    F['mirror']=d
    # 18 screen tile
    d=D(1200,400); d.title('SCREEN: BLACK DROPS OUT')
    gl=lambda u,v:[0.0]*3 if (u-0.5)**2+(v-0.5)**2>0.12 else [1,0.8,0.3]
    ph=lambda u,v:[0.25,0.45+0.4*u,0.8-0.3*v]
    tile(d,60,90,300,190,gl,20); d.text(210,310,'GLOW ON BLACK',11); d.text(405,190,'+',30)
    tile(d,450,90,300,190,ph,20); d.text(600,310,'PHOTO',11); d.text(795,190,'=',30)
    tile(d,840,90,300,190,lambda u,v:MODES['SCREEN'](ph(u,v),gl(u,v)),20); d.text(990,310,'SCREEN: THE BLACK VANISHES',11)
    F['screentile']=d
    # 19 burn and dodge curves
    d=D(1200,460); d.title('COLOR BURN AND COLOR DODGE (BLEND = 0.5)')
    for k,(nm,fn) in enumerate([('COLOR BURN',lambda t:MODES['COLOR BURN']([t]*3,[0.5]*3)[0]),('COLOR DODGE',lambda t:MODES['COLOR DODGE']([t]*3,[0.5]*3)[0])]):
        x=80+k*580; curve(d,x,80,420,260,fn,extra=[(lambda t:t,'#bbb')]); d.text(x+210,402,nm,13)
    d.text(600,430,'BURN DIVIDES THE DARK AWAY. DODGE DIVIDES BY WHAT IS LEFT OF THE LIGHT. BOTH BOOST CONTRAST.',12)
    F['burndodge']=d
    # 20 burn/dodge tiles
    d=D(1200,400); d.title('BURN AND DODGE ON THE SAMPLE LAYERS')
    for k,nm in enumerate(['COLOR BURN','COLOR DODGE']): mode_tile(d,160+k*500,90,380,200,nm,30); d.text(350+k*500,325,nm,14)
    F['burntile']=d
    # 21 overlay logic
    d=D(1200,420); d.title('OVERLAY: DARK BASE MULTIPLIES, LIGHT BASE SCREENS')
    d.box(80,100,500,120,'BASE < 0.5\nMULTIPLY, DOUBLED',LBLUE,15); d.box(620,100,500,120,'BASE >= 0.5\nSCREEN, DOUBLED',YELLOW,15)
    d.text(600,290,'overlay = hard light with the two layers swapped',14); d.text(600,330,'MID-GREY (50%) LEAVES THE BASE UNCHANGED.',13)
    F['overlaylogic']=d
    # 22 overlay curves
    d=D(1200,460); d.title('OVERLAY CURVES')
    curve(d,100,80,500,300,lambda t:MODES['OVERLAY']([t]*3,[0.25]*3)[0],extra=[(lambda t:MODES['OVERLAY']([t]*3,[0.5]*3)[0],'#bbb'),(lambda t:MODES['OVERLAY']([t]*3,[0.75]*3)[0],'#d33')])
    d.text(700,150,'BLEND 0.75: BRIGHTER,\nMORE CONTRAST',13,'start',fill='#d33'); d.text(700,230,'BLEND 0.5: NO CHANGE',13,'start',fill='#666'); d.text(700,300,'BLEND 0.25: DARKER',13,'start',fill=B)
    F['overlaycurve']=d
    # 23 overlay tile
    d=D(1200,400); d.title('OVERLAY')
    mode_tile(d,80,90,300,190,'OVERLAY',30); d.text(230,310,'RESULT',12)
    ramp(d,520,100,300,60,lambda t:[t]*3); d.text(670,185,'GREY RAMP BASE',11); ramp(d,520,200,300,60,lambda t:MODES['OVERLAY']([t]*3,[0.8]*3)); d.text(670,285,'OVERLAY WITH LIGHT GREY: SHADOWS STAY, MIDS LIFT',11)
    F['overlaytile']=d
    # 24 soft / hard
    d=D(1200,460); d.title('SOFT LIGHT AND HARD LIGHT (BLEND = 0.75)')
    for k,(nm,fn) in enumerate([('SOFT LIGHT',lambda t:MODES['SOFT LIGHT']([t]*3,[0.75]*3)[0]),('HARD LIGHT',lambda t:MODES['HARD LIGHT']([t]*3,[0.75]*3)[0])]):
        x=80+k*580; curve(d,x,80,420,260,fn,extra=[(lambda t:t,'#bbb')]); d.text(x+210,402,nm,13)
    d.text(600,425,'SAME IDEA AS OVERLAY, GENTLER (SOFT) OR DRIVEN BY THE TOP LAYER (HARD).',12)
    F['softhard']=d
    # 25 contrast group tiles
    d=D(1200,680); d.title('THE CONTRAST GROUP SIDE BY SIDE')
    for k,nm in enumerate(['OVERLAY','SOFT LIGHT','HARD LIGHT']): mode_tile(d,60+k*385,90,340,200,nm,26); d.text(230+k*385,320,nm,14)
    ramp(d,60,420,1080,50,lambda t:[t]*3); d.text(600,500,'BASE: A GREY RAMP',11)
    for k,nm in enumerate(['OVERLAY','SOFT LIGHT','HARD LIGHT']): ramp(d,60+k*385,520,340,50,lambda t,nm=nm:MODES[nm]([t]*3,[0.7]*3)); d.text(230+k*385,595,nm+' WITH 70% GREY',11)
    F['contrastall']=d
    # 26 difference
    d=D(1200,420); d.title('DIFFERENCE: |BASE - BLEND|')
    curve(d,80,80,300,240,lambda t:abs(t-0.5),extra=[(lambda t:t,'#bbb')]); d.text(230,385,'BLEND = 0.5',12)
    d.text(560,140,'SAME PIXEL: 0 = BLACK',13,'start'); d.text(560,200,'DIFFERENT: THE GAP',13,'start'); d.text(560,260,'WHITE ON BLACK: INVERTS',13,'start')
    F['diffcurve']=d
    # 27 change detector
    d=D(1200,460); d.title('DIFFERENCE AS A CHANGE DETECTOR')
    def img1(u,v): return [0.3+0.4*u,0.6,0.8-0.3*v]
    def img2(u,v): return [0.9,0.3,0.3] if (u-0.62)**2+(v-0.45)**2<0.02 else img1(u,v)
    tile(d,60,100,300,200,img1,30); d.text(210,330,'EXPORT 1',12); d.text(400,200,'-',34); tile(d,440,100,300,200,img2,30); d.text(590,330,'EXPORT 2',12); d.text(790,200,'=',34)
    tile(d,830,100,300,200,lambda u,v:[abs(a-b) for a,b in zip(img1(u,v),img2(u,v))],30); d.text(980,330,'DIFFERENCE',12)
    d.text(600,400,'EVERYTHING THAT DID NOT CHANGE IS BLACK. THE EDIT LIGHTS UP.',12)
    F['diffdetect']=d
    # 28 exclusion
    d=D(1200,440); d.title('EXCLUSION: DIFFERENCE, SOFTENED')
    for k,(nm,fn) in enumerate([('DIFFERENCE',lambda t:abs(t-0.5)),('EXCLUSION',lambda t:t+0.5-2*t*0.5)]):
        x=80+k*580; curve(d,x,80,420,260,fn,extra=[(lambda t:t,'#bbb')]); d.text(x+210,402,nm+' (BLEND 0.5)',13)
    d.text(600,415,'EXCLUSION NEVER REACHES BLACK AGAINST MID-GREY: LOWER CONTRAST, SAME IDEA.',12)
    F['exclusion']=d
    # 29 difference/exclusion tiles
    d=D(1200,400); d.title('DIFFERENCE AND EXCLUSION ON THE SAMPLE LAYERS')
    for k,nm in enumerate(['DIFFERENCE','EXCLUSION']): mode_tile(d,160+k*500,90,380,200,nm,30); d.text(350+k*500,325,nm,14)
    F['dxtile']=d
    # 30 HSL decomposition
    d=D(1200,420); d.title('COMPONENT MODES: SPLIT EACH COLOR INTO PARTS')
    for k,(nm,c) in enumerate([('BASE',[0.9,0.5,0.2]),('BLEND',[0.3,0.5,0.9])]):
        y=80+k*150; swatch(d,60,y,100,80,c); d.text(110,y+110,nm,12)
        for j,pt in enumerate(['HUE','SATURATION','LUMINOSITY']): d.box(260+j*260,y+10,220,60,pt,[LPINK,LGREEN,YELLOW][j],13)
        d.arrow(170,y+40,250,y+40)
    d.text(600,400,'EACH MODE TAKES SOME PARTS FROM THE BLEND AND THE REST FROM THE BASE.',12)
    F['hsl']=d
    # 31 component table
    d=D(1200,460); d.title('WHICH PARTS COME FROM WHERE')
    rows=[['MODE','HUE','SATURATION','LUMINOSITY'],['HUE','BLEND','BASE','BASE'],['SATURATION','BASE','BLEND','BASE'],['COLOR','BLEND','BLEND','BASE'],['LUMINOSITY','BASE','BASE','BLEND']]
    d.table(100,80,rows,[260,230,260,250],64,14,fills=lambda r,c:YELLOW if r>0 and c>0 and rows[r][c]=='BLEND' else WHITE)
    F['comptable']=d
    # 32 component tiles
    d=D(1200,640); d.title('HUE, SATURATION, COLOR, LUMINOSITY ON THE SAMPLE LAYERS')
    for i,nm in enumerate(['HUE','SATURATION','COLOR','LUMINOSITY']): mode_tile(d,60+(i%2)*580,80+(i//2)*270,500,200,nm,30); d.text(310+(i%2)*580,310+(i//2)*270,nm,14)
    F['comptiles']=d
    # 33 colorize
    d=D(1200,420); d.title('COLORIZING A BLACK AND WHITE PHOTO WITH COLOR MODE')
    g=lambda u,v:[0.2+0.6*u*(1-v*0.5)]*3
    paint=lambda u,v:[0.9,0.4,0.3] if u<0.5 else [0.3,0.5,0.9]
    tile(d,60,100,300,200,g,30); d.text(210,330,'B&W BASE',12); d.text(400,200,'+',34); tile(d,440,100,300,200,paint,30); d.text(590,330,'FLAT PAINT',12); d.text(790,200,'=',34)
    tile(d,830,100,300,200,lambda u,v:MODES['COLOR'](g(u,v),paint(u,v)),30); d.text(980,330,'COLOR MODE',12)
    d.text(600,390,'THE SHADING SURVIVES BECAUSE LUMINOSITY STILL COMES FROM THE PHOTO.',12)
    F['colorize']=d
    # 34 dissolve
    d=D(1200,380); d.title('DISSOLVE: RANDOM PIXELS INSTEAD OF A MIX')
    for k,a in enumerate([0.2,0.5,0.8]):
        random.seed(k+3); tile(d,60+k*385,90,340,170,lambda u,v,a=a:(blend_at(u,v) if random.random()<a else base_at(u,v)),60); d.text(230+k*385,290,'%d%% OPACITY'%int(a*100),12)
    d.text(600,340,'EACH PIXEL IS EITHER ENTIRELY BASE OR ENTIRELY BLEND. NO IN-BETWEEN COLORS.',12)
    F['dissolve']=d
    # 35 timeline
    d=D(1200,380); d.title('A SHORT HISTORY OF BLENDING')
    ev=[('1984','PORTER + DUFF:\n12 COMPOSITING\nOPERATIONS'),('1994','PHOTOSHOP 3.0:\nLAYERS + 12\nBLEND MODES'),('2000s','NEW MODES JOIN\nSAME GROUPS'),('TODAY','EVERY DESIGN\nTOOL COPIES\nTHE LIST')]
    d.line(80,170,1120,170,sw=2)
    for i,(y,n) in enumerate(ev):
        x=180+i*280; d.circle(x,170,10,YELLOW); d.text(x,140,y,14); d.text(x,215,n,11)
    F['timeline']=d
    # 36 formula table
    d=D(1200,720); d.title('FORMULAS FOR EVERY SEPARABLE MODE (b = BASE, s = BLEND)')
    rows=[['MODE','FORMULA'],['DARKEN','min(b, s)'],['MULTIPLY','b x s'],['COLOR BURN','1 - (1 - b) / s'],['LIGHTEN','max(b, s)'],['SCREEN','b + s - b x s'],['COLOR DODGE','b / (1 - s)'],['OVERLAY','HARD LIGHT WITH b AND s SWAPPED'],['HARD LIGHT','s < 0.5: 2 b s     ELSE: SCREEN(b, 2s - 1)'],['DIFFERENCE','|b - s|'],['EXCLUSION','b + s - 2 b s']]
    d.table(100,70,rows,[260,740],56,14)
    F['formulas']=d
    # 37 swap
    d=D(1200,460); d.title('ORDER MATTERS FOR SOME MODES')
    for k,(nm,mode) in enumerate([('MULTIPLY',1),('OVERLAY',1)]):
        pass
    A=[0.8,0.4,0.3]; Bc=[0.3,0.5,0.8]
    rows=[('MULTIPLY','A over B','B over A',MODES['MULTIPLY'](B_:=Bc,A) ,MODES['MULTIPLY'](A,Bc)),('OVERLAY','','',MODES['OVERLAY'](Bc,A),MODES['OVERLAY'](A,Bc)),('SOFT LIGHT','','',MODES['SOFT LIGHT'](Bc,A),MODES['SOFT LIGHT'](A,Bc))]
    d.text(400,90,'A ON TOP OF B',13); d.text(800,90,'B ON TOP OF A',13)
    swatch(d,60,110,100,60,A); d.text(110,195,'A',12); swatch(d,180,110,100,60,Bc); d.text(230,195,'B',12)
    for i,(nm,_,__,r1,r2) in enumerate(rows):
        y=120+i*100; d.text(520-210,y+30,nm,13,'end') if False else None
        d.box(330,y+20,130,50,nm,WHITE,12); swatch(d,500,y+10,120,70,r1); swatch(d,740,y+10,120,70,r2)
    d.text(600,440,'MULTIPLY GIVES THE SAME COLOR BOTH WAYS. OVERLAY AND SOFT LIGHT DO NOT.',12)
    F['order']=d
    # 38 when to use
    d=D(1200,520); d.title('WHEN TO REACH FOR WHICH')
    rows=[['JOB','MODE'],['SHADOWS, INK LINES OVER COLOR','MULTIPLY'],['LIGHT LEAKS, SMOKE, STARFIELDS','SCREEN'],['ADD CONTRAST OR TEXTURE','OVERLAY / SOFT LIGHT'],['FIND WHAT CHANGED BETWEEN TWO IMAGES','DIFFERENCE'],['COLORIZE A GREYSCALE IMAGE','COLOR'],['CHANGE TONE, KEEP THE COLORS','LUMINOSITY']]
    d.table(100,70,rows,[620,380],62,14)
    F['when']=d
    # 39 grid of all 16 incl.
    names=['NORMAL','DARKEN','MULTIPLY','COLOR BURN','LIGHTEN','SCREEN','COLOR DODGE','OVERLAY','SOFT LIGHT','HARD LIGHT','DIFFERENCE','EXCLUSION','HUE','SATURATION','COLOR','LUMINOSITY']
    d=D(1200,980); d.title('ALL 16 MODES, ONE IMAGE PAIR')
    for i,nm in enumerate(names):
        x=50+(i%4)*290; y=70+(i//4)*225; mode_tile(d,x,y,260,160,nm,24); d.text(x+130,y+182,nm,12)
    F['all']=d
    return F
