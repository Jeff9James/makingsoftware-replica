from dg import *
import math, numpy as np

def G(v):
    v=max(0.0,min(1.0,float(v))); g=int(round(v*255)); return '#%02x%02x%02x'%(g,g,g)
def gridp(d,x,y,cov,cell=32,labelpct=False,stroke='#000'):
    H,W=cov.shape
    for r in range(H):
        for c in range(W):
            v=cov[r,c]
            d.rect(x+c*cell,y+r*cell,cell,cell,G(1-v),stroke,1)
            if labelpct and 0.02<v<0.98:
                d.text(x+c*cell+cell/2,y+r*cell+cell/2,'%d'%round(v*100),10)
    d.rect(x,y,W*cell,H*cell,'none',BLACK,1.5)

def star(cx,cy,R,r=None,n=5,rot=-math.pi/2):
    # pentagram {5/2}: self-intersecting, so even-odd and winding disagree in the center
    v=[(cx+R*math.cos(rot+2*math.pi*k/n),cy+R*math.sin(rot+2*math.pi*k/n)) for k in range(n)]
    return [v[0],v[2],v[4],v[1],v[3]]
def inside_grid(pts,H,W,rule='evenodd'):
    yy,xx=np.mgrid[0:H,0:W]; px=xx+0.5; py=yy+0.5
    wn=np.zeros((H,W)); cr=np.zeros((H,W))
    n=len(pts)
    for i in range(n):
        x1,y1=pts[i]; x2,y2=pts[(i+1)%n]
        between=((y1<=py)!=(y2<=py))
        xint=x1+(py-y1)*(x2-x1)/(y2-y1)
        hit=between&(xint>px)
        cr+=hit
        wn+=np.where(hit,np.where(y2>y1,1,-1),0)
    if rule=='evenodd': return (cr%2==1).astype(float)
    return (wn!=0).astype(float)

def figs_a():
    F={}
    # --- scanline: one sweep across an arrow-ish polygon
    H,W=14,20
    poly=[(3,2),(14,2),(14,5),(18,5),(10,12),(7,9),(3,9)]
    cov=inside_grid(poly,H,W)
    d=D(1200,480,'scanline'); d.text(600,26,'THE SCANLINE ALGORITHM: FILL BETWEEN CROSSINGS',15)
    gridp(d,60,60,cov,26)
    sy=60+int(7.5)*26-13+13  # scanline through row 7
    row=7; yl=60+row*26+13
    d.line(40,yl,60+20*26+20,yl,sw=2,stroke='#D33')
    d.text(50,yl,'SCANLINE',10,'end',fill='#D33')
    xs=[]
    for i in range(len(poly)):
        x1,y1=poly[i]; x2,y2=poly[(i+1)%len(poly)]
        if (y1<=row+0.5)!=(y2<=row+0.5):
            t=(row+0.5-y1)/(y2-y1); xs.append(x1+t*(x2-x1))
    for xx in sorted(xs): d.circle(60+xx*26,yl,5,'#D33')
    d.text(660,120,'SWEEP ONE ROW AT A TIME.',13,'start')
    d.text(660,160,'MARK EVERY EDGE THE ROW CROSSES.',13,'start')
    d.text(660,200,'CROSSINGS COME IN PAIRS:',13,'start')
    d.text(660,228,'ENTER, LEAVE, ENTER, LEAVE...',13,'start')
    d.text(660,268,'FILL BETWEEN EACH PAIR.',13,'start')
    d.text(660,330,'THIS ROW CROSSES 2 EDGES,',12,'start')
    d.text(660,352,'SO THE SPAN BETWEEN THEM FILLS.',12,'start')
    F['scanline']=d

    # --- even-odd vs winding on a star
    H2,W2=22,22; pts=star(11,11,10,4.2)
    eo=inside_grid(pts,H2,W2,'evenodd'); wn=inside_grid(pts,H2,W2,'winding')
    d=D(1200,480,'evenodd'); d.text(600,26,'SAME STAR, TWO RULES',15)
    gridp(d,120,60,eo,15); d.text(120+11*15,60+22*15+28,'EVEN-ODD: CROSSINGS 1, 2, 1... THE CENTER IS "OUTSIDE"',11)
    gridp(d,680,60,wn,15); d.text(680+11*15,60+22*15+28,'WINDING: THE CENTER IS WOUND TWICE - NON-ZERO, SO "INSIDE"',11)
    d.text(600,458,'THE FILL TOOL THAT FLOODS A REGION YOU THOUGHT WAS OUTSIDE? IT IS USING THE OTHER RULE.',11)
    F['evenodd']=d

    # --- winding number explained
    d=D(1200,400,'winddir'); d.text(600,26,'THE WINDING NUMBER: COUNT LOOPS AROUND A POINT, WITH DIRECTION',15)
    cx,cy=380,190
    d.circle(cx,cy,110,'none',BLACK,2)
    for a in np.linspace(0,2*np.pi,9)[:-1]:
        x1,y1=cx+110*math.cos(a),cy+110*math.sin(a)
        x2,y2=cx+110*math.cos(a+0.35),cy+110*math.sin(a+0.35)
        d.arrow(x1,y1,x2,y2,sw=2)
    d.circle(cx,cy,6,PINK); d.text(cx,cy+34,'WINDING = +1',12)
    cx2,cy2=860,190
    d.circle(cx2,cy2,110,'none',BLACK,2)
    for a in np.linspace(0,2*np.pi,9)[:-1]:
        x1,y1=cx2+110*math.cos(-a),cy2+110*math.sin(-a)
        x2,y2=cx2+110*math.cos(-a-0.35),cy2+110*math.sin(-a-0.35)
        d.arrow(x1,y1,x2,y2,sw=2)
    d.circle(cx2,cy2,6,BLUE); d.text(cx2,cy2+34,'WINDING = -1',12)
    d.text(600,330,'CLOCKWISE AND ANTI-CLOCKWISE CANCEL: +1 + -1 = 0, OUTSIDE.',12)
    d.text(600,360,'THIS IS HOW OVERLAPPING PATHS CUT HOLES IN EACH OTHER.',12)
    F['winddir']=d

    # --- jaggies: ideal line vs bresenham staircase
    d=D(1200,420,'jaggies'); d.text(600,26,'ALIASING: THE GRID CANNOT DRAW A DIAGONAL',15)
    H3,W3=10,26; cell=30; x0,y0=120,60
    for r in range(H3):
        for c in range(W3): d.rect(x0+c*cell,y0+r*cell,cell,cell,WHITE,'#999',1)
    # ideal line
    d.line(x0,y0+H3*cell,x0+W3*cell,y0,sw=2,stroke='#D33')
    # bresenham
    x,y=0,H3-1; dx,dy=W3-1,H3-1; p=2*dy-dx; yy=y
    px=[]
    for xx in range(W3):
        px.append((xx,yy))
        if p>=0: yy-=1; p+=2*(dy-dx)
        else: p+=2*dy
    for xx,yy2 in px: d.rect(x0+xx*cell,y0+yy2*cell,cell,cell,'#222','#999',1)
    d.text(760,150,'THE IDEAL LINE (RED) HAS DETAIL',13,'start')
    d.text(760,180,'FINER THAN ONE PIXEL.',13,'start')
    d.text(760,230,'THE GRID MUST CHOOSE: ON OR OFF.',13,'start')
    d.text(760,280,'THE RESULT IS A STAIRCASE -',13,'start')
    d.text(760,308,'THE "JAGGIES".',13,'start')
    F['jaggies']=d

    # --- coverage: partial pixels as partial color
    d=D(1200,440,'coverage'); d.text(600,26,'AREA COVERAGE: A 40%-COVERED PIXEL GETS 40% OF THE COLOR',15)
    H4,W4=8,14; yy4,xx4=np.mgrid[0:H4,0:W4]
    sub=24
    sy=(yy4[:,:,None,None]*sub+np.arange(sub)[None,None,:,None]+0.5)/sub
    sx=(xx4[:,:,None,None]*sub+np.arange(sub)[None,None,None,:]+0.5)/sub
    cov=((sx*0.45+1.2)>sy).mean(axis=(2,3))
    gridp(d,90,60,cov,42,labelpct=True)
    # show the ideal edge
    d.line(90,60+1.2*42,90+W4*42,60+(1.2+W4*0.45)*42,sw=2,stroke='#D33')
    d.text(760,140,'THE RED EDGE IS THE REAL SHAPE.',13,'start')
    d.text(760,180,'EACH PIXEL REPORTS HOW MUCH',13,'start')
    d.text(760,208,'OF IT THE SHAPE COVERS.',13,'start')
    d.text(760,258,'YOUR EYE BLENDS THE GRAYS',13,'start')
    d.text(760,286,'INTO A SMOOTH EDGE.',13,'start')
    d.text(600,420,'NO MORE ALL-OR-NOTHING.',11)
    F['coverage']=d

    # --- binary vs coverage strip
    d=D(1200,580,'coveragerow'); d.text(600,26,'THE SAME EDGE, TWO WAYS',15)
    H5,W5=6,20
    edge=(xx4[:H5,:W5]*0.45+1.0)>yy4[:H5,:W5]
    binv=edge.astype(float)
    covv=(((xx4[:H5,:W5][:,:,None,None]*sub+np.arange(sub)[None,None,:,None]+0.5)/sub*0.45+1.0)>
          ((yy4[:H5,:W5][:,:,None,None]*sub+np.arange(sub)[None,None,None,:]+0.5)/sub)).mean(axis=(2,3))
    gridp(d,300,60,binv,30); d.text(300+W5*30/2,60+H5*30+24,'ON OR OFF: STAIRCASE',12)
    gridp(d,300,320,covv,30); d.text(300+W5*30/2,320+H5*30+24,'COVERAGE: THE STAIRCASE BECOMES A SLOPE',12)
    F['coveragerow']=d

    # --- supersampling
    d=D(1200,420,'supersample'); d.text(600,26,'SUPERSAMPLING: RENDER BIG, SHRINK SMALL',15)
    # one pixel at 4x4
    for r in range(4):
        for c in range(4):
            covered=(c+0.5)*0.45+1.0>(r+0.5)
            d.rect(120+c*60,60+r*60,60,60,'#222' if covered else WHITE,BLACK,1)
    d.text(360,60+4*60+24,'ONE PIXEL, RENDERED AS 4x4 = 16 SAMPLES',11)
    d.arrow(660,180,720,180,sw=2); d.text(690,160,'AVERAGE',10)
    d.rect(760,120,120,120,G(0.4),BLACK,2)
    d.text(820,120+150,'10/16 COVERED = 62% INK',11)
    d.text(600,320,'BEAUTIFUL EDGES - AT 16X THE PIXELS, 16X THE WORK (AT 4X4).',12)
    d.text(600,350,'4X RESOLUTION EACH WAY IS THE CLASSIC "SSAA 4X".',11)
    F['supersample']=d

    # --- msaa
    d=D(1200,400,'msaa'); d.text(600,26,'MSAA: MANY COVERAGE SAMPLES, ONE COLOR COMPUTATION',15)
    for i,(cx,cy) in enumerate([(0.3,0.3),(0.7,0.3),(0.3,0.7),(0.7,0.7)]):
        pass
    d.rect(150,80,200,200,GREY,BLACK,2)
    for cx,cy in [(0.3,0.3),(0.7,0.3),(0.3,0.7),(0.7,0.7)]:
        inside=(cx*2)*0.9+0.4>cy*2
        d.circle(150+cx*200,80+cy*200,8,'#222' if inside else WHITE,BLACK,1.5)
    d.line(150+30,80+200,150+200,80+45,sw=2,stroke='#D33')
    d.text(250,310,'2 OF 4 SAMPLE POINTS COVERED',11)
    d.text(620,110,'SSAA: SHADE EVERY SAMPLE - EXPENSIVE.',12,'start')
    d.text(620,150,'MSAA: ASK "WHICH SAMPLES ARE COVERED?" (CHEAP),',12,'start')
    d.text(620,178,'COMPUTE THE COLOR ONCE (EXPENSIVE PART),',12,'start')
    d.text(620,206,'THEN BLEND BY COVERAGE: 2/4 = HALF.',12,'start')
    d.text(620,256,'MOST OF THE SMOOTHNESS,',13,'start')
    d.text(620,284,'A FRACTION OF THE COST.',13,'start')
    F['msaa']=d

    # --- subpixel layout
    d=D(1200,380,'subpixels'); d.text(600,26,'A "PIXEL" IS REALLY THREE STRIPES: R, G, B',15)
    for r in range(2):
        for c in range(4):
            x=300+c*150; y=70+r*130
            for k,col in enumerate(['#E33','#3B3','#36C']):
                d.rect(x+k*50,y,50,130,col,BLACK,1)
    d.text(600,345,'EVERY PIXEL ON YOUR SCREEN: THREE VERTICAL STRIPES, SIDE BY SIDE, ALWAYS IN THE SAME ORDER.',11)
    F['subpixels']=d

    # --- subpixel rendering: mono vs stripe edge
    d=D(1200,420,'subpixeltext'); d.text(600,26,'SUBPIXEL RENDERING: TRIPLE THE HORIZONTAL RESOLUTION',15)
    # mono: vertical stem of a letter covering pixel cols 2-3 of 6
    for mode,x0 in [('mono',120),('sub',680)]:
        for r in range(5):
            for c in range(6):
                x=x0+c*60; y=70+r*44
                for k in range(3):
                    lit = (c in (2,3)) if mode=='mono' else (c*3+k in range(6,16))
                    col='#222' if lit else WHITE
                    d.rect(x+k*20,y,20,44,col,'#BBB',1)
        d.text(x0+3*60,70+5*44+28,'MONOCHROME: WHOLE PIXELS' if mode=='mono' else 'SUBPIXEL: INDIVIDUAL STRIPES',11)
    d.text(600,390,'THE STEM SITS ON STRIPE BOUNDARIES - THREE TIMES AS MANY POSITIONS TO CHOOSE FROM.',11)
    F['subpixeltext']=d

    # --- fringes and the fix
    d=D(1200,400,'fringes'); d.text(600,26,'THE CATCH: COLOR FRINGES - AND THE FIX',15)
    def edge(x0,y0,mode):
        for c in range(8):
            for k in range(3):
                v=c*3+k
                if mode=='raw': lit=v>=12
                else:
                    w={-1:0.25,0:0.5,1:0.25}; lit=0
                    for off,wt in w.items(): lit+=wt*(1 if v+off>=12 else 0)
                    lit=lit
                if mode=='raw':
                    col=['#EE3333','#33BB33','#3366CC'][k] if lit else WHITE
                else:
                    base=['#EE3333','#33BB33','#3366CC'][k]
                    col=lerp_hex('#FFFFFF',base,lit)
                d.rect(x0+c*45+k*15,y0,15,90,col,'#CCC',0.5)
    edge(120,70,'raw'); d.text(120+8*45/2,70+110,'LIT DIRECTLY: RED AND BLUE FRINGES AT THE EDGES',11)
    edge(680,70,'filt'); d.text(680+8*45/2,70+110,'FILTERED: THE COLOR ERROR SPREADS OUT AND DISAPPEARS',11)
    d.text(600,240,'CLEARTYPE FILTERS THE FRINGE INTO NEIGHBORING STRIPES.',12)
    d.text(600,270,'A BARELY-PERCEPTIBLE HUE SHIFT BUYS DRAMATICALLY SHARPER TEXT.',12)
    d.text(600,320,'AND WHY SCREENSHOTS LOOK WRONG RESIZED: THE STRIPES MOVED.',11)
    F['fringes']=d

    # --- recap table
    d=D(1200,420,'recap'); d.text(600,26,'ANCIENT ALGORITHMS, STILL ON THE HOT PATH',15)
    rows=[['ALGORITHM','INVENTED FOR','AVOIDS','STILL USED IN'],
          ['BRESENHAM LINE (1962)','PLOTTERS','FLOATING POINT, MULTIPLIES','GPUS, PRINTERS'],
          ['MIDPOINT CIRCLE (1967)','PLOTTERS','SQUARE ROOTS, TRIG','FONTS, CAD'],
          ['SCANLINE FILL (1967)','EARLY GRAPHICS','PER-PIXEL INSIDE TESTS','CANVAS, PDF'],
          ['COVERAGE + SSAA/MSAA','SLOW MEMORY','EXACT AREA MATH','EVERY 3D FRAME'],
          ['SUBPIXEL (CLEARTYPE, 1998)','EARLY LCDS','LOW DPI','TEXT ON YOUR SCREEN NOW']]
    d.table(60,60,rows,[300,230,300,290],44,12)
    d.text(600,395,'EVERY LETTER ON YOUR SCREEN, ~50,000 TIMES A SECOND, WITH NO STAIRCASE IN SIGHT.',11)
    F['recap']=d

    return F


def figs():
    F=figs_a(); F.update(figs_b()); return F

def figs_b():
    F={}
    d=D(1200,420,'bresenham'); d.text(600,26,'A LINE FROM (0,0) TO (10,4): WHICH PIXELS TURN ON',15)
    x0,y0,x1,y1=0,0,10,4; dx,dy=x1-x0,y1-y0; p=2*dy-dx; y=0; on=[]
    for x in range(x0,x1+1):
        on.append((x,y))
        if p>0: y+=1; p-=2*dx
        p+=2*dy
    cell=44
    for gy in range(5):
        for gx in range(11):
            f=PINK if (gx,gy) in on else WHITE
            d.rect(100+gx*cell,60+(4-gy)*cell,cell,cell,f,'#bbb',1)
    d.line(100,60+4*cell+cell/2-0,100+10*cell+cell,60+0*cell+cell/2,stroke='#2d5bd8',sw=2,dash='6 4')
    d.text(900,110,'ERROR TERM p DECIDES:\np <= 0: STEP RIGHT\np > 0: STEP RIGHT AND UP',12,'start')
    d.text(900,200,'ONLY INTEGER ADDS AND\nCOMPARES. NO DIVISION,\nNO FLOATING POINT.',12,'start')
    d.text(600,395,'THE DASHED BLUE LINE IS THE IDEAL LINE. PINK PIXELS ARE THE ONES THE ALGORITHM CHOSE.',11)
    F['bresenham']=d
    d=D(1200,460,'midcircle'); d.text(600,26,'A CIRCLE OF RADIUS 8: COMPUTE ONE EIGHTH, MIRROR THE REST',15)
    r=8; pix=set(); x=0; yy=r; pp=1-r
    while x<=yy:
        for a,b in [(x,yy),(yy,x),(-x,yy),(-yy,x),(x,-yy),(yy,-x),(-x,-yy),(-yy,-x)]: pix.add((a,b))
        x+=1
        if pp<0: pp+=2*x+1
        else: yy-=1; pp+=2*(x-yy)+1
    cell=22; ox,oy=300,250
    base=set()
    x=0;yy=r;pp=1-r
    while x<=yy:
        base.add((x,yy)); x+=1
        if pp<0: pp+=2*x+1
        else: yy-=1; pp+=2*(x-yy)+1
    for (a,b) in pix:
        d.rect(ox+a*cell-cell/2,oy-b*cell-cell/2,cell,cell,YELLOW if (a,b) in base else PINK,BLACK,1)
    d.circle(ox,oy,r*cell,'none','#2d5bd8',1.5,'5 4')
    d.text(750,150,'YELLOW: THE EIGHTH THE\nALGORITHM WALKS',12,'start'); d.text(750,230,'PINK: THE SAME PIXELS FLIPPED\nINTO THE OTHER SEVEN EIGHTHS',12,'start')
    d.text(750,330,'%d PIXELS TOTAL FROM %d COMPUTED'%(len(pix),len(base)),12,'start')
    F['midcircle']=d
    return F
