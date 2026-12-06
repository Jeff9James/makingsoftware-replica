from dg import *
def circ(cx,cy,r): return lambda u,v: math.hypot(u-cx,v-cy)-r
def box(cx,cy,hx,hy):
    def f(u,v):
        qx,qy=abs(u-cx)-hx,abs(v-cy)-hy
        return math.hypot(max(qx,0),max(qy,0))+min(max(qx,qy),0)
    return f
def figs():
    F={}
    A=circ(.5,.5,.22)
    d=D(1200,520); d.field(300,30,480,480,A,8,0.08,0.5)
    d.circle(540,270,0.22*480,'none',BLACK,2)
    d.text(540,270,'SDF < 0\nINSIDE',14); d.text(330,60,'SDF > 0\nOUTSIDE',12,'start'); d.text(820,270,'THE BLACK RING IS WHERE SDF = 0',12,'start')
    F['circle']=d
    d=D(1200,460)
    d.circle(400,230,130,LBLUE,BLACK,2)
    for (px,py,lab) in [(700,230,'+2.0'),(400,40,'+0.9'),(400,230,'-1.0')]: pass
    pts=[(720,120),(530,230),(400,230),(300,400)]
    for (px,py) in pts: d.circle(px,py,6,BLACK)
    def dist(px,py): return math.hypot(px-400,py-230)-130
    for (px,py) in pts:
        a=math.atan2(py-230,px-400); nx,ny=400+130*math.cos(a),230+130*math.sin(a)
        if (px,py)!=(400,230): d.line(px,py,nx,ny,dash='4 4')
        d.text(px+14,py-14,'%+.1f'%(dist(px,py)/65),14,'start')
    d.text(400,205,'CENTRE',11); d.text(640,430,'EACH NUMBER = SIGNED DISTANCE TO THE NEAREST SURFACE',12,'start')
    F['samples']=d
    d=D(1200,420)
    d.circle(400,220,150,LBLUE,BLACK,1); d.circle(400,220,4,BLACK); d.text(400,245,'C',13)
    d.circle(760,110,5,BLACK); d.text(775,100,'P',13,'start')
    d.line(400,220,760,110); d.text(560,140,'LENGTH(P - C)',12,rot=-17)
    d.line(400,220,400+150*math.cos(-1),220+150*math.sin(-1),stroke='#d33',sw=2); d.text(470,150,'R',13,fill='#d33')
    d.text(820,200,'SDF(P) = LENGTH(P - C) - R',18,'start'); d.text(820,240,'ONE LINE. NO MESH. NO VERTICES.',12,'start')
    F['formula']=d
    # boolean ops
    A=circ(.38,.5,.2);B=circ(.62,.5,.2)
    ops=[('UNION: min(a, b)',lambda u,v:min(A(u,v),B(u,v))),('INTERSECTION: max(a, b)',lambda u,v:max(A(u,v),B(u,v))),('SUBTRACTION: max(a, -b)',lambda u,v:max(A(u,v),-B(u,v)))]
    d=D(1200,420)
    for i,(n,f) in enumerate(ops):
        x=30+i*390; d.field(x,50,360,360,f,9,0.07,0.4); d.text(x+180,30,n,13)
        # draw surface: sample sign boundary approx by drawing points
        for j in range(90):
            pass
    F['ops']=d
    # smooth min
    def smin(a,b,k): h=max(k-abs(a-b),0)/k; return min(a,b)-h*h*k/4
    d=D(1200,420)
    for i,(n,f) in enumerate([('HARD MIN',lambda u,v:min(A(u,v),B(u,v))),('SMOOTH MIN, k = 0.15',lambda u,v:smin(A(u,v),B(u,v),0.15)),('SMOOTH MIN, k = 0.4',lambda u,v:smin(A(u,v),B(u,v),0.4))]):
        x=30+i*390; d.field(x,50,360,360,f,9,0.07,0.4,contour=False); d.text(x+180,30,n,13)
    F['smooth']=d
    # shapes with contours: box and ring
    d=D(1200,420)
    items=[('BOX',box(.5,.5,.22,.14)),('ROUNDED: d - 0.08',lambda u,v:box(.5,.5,.22,.14)(u,v)-0.08),('HOLLOW: abs(d) - 0.03',lambda u,v:abs(circ(.5,.5,.25)(u,v))-.03)]
    for i,(n,f) in enumerate(items):
        x=30+i*390; d.field(x,50,360,360,f,9,0.07,0.4); d.text(x+180,30,n,13)
    F['modifiers']=d
    # repeat
    d=D(1200,420)
    d.rect(60,40,520,340,WHITE)
    for i in range(4):
        for j in range(3):
            cx=60+65+i*130; cy=40+57+j*113
            d.rect(cx-65,cy-56,130,113,LGREEN if (i+j)%2 else WHITE,BLACK,1,0,'3 3'); d.circle(cx,cy,34,BLUE)
    d.text(320,400,'mod(p, 130) FOLDS ALL SPACE INTO ONE CELL',12)
    d.box(700,70,420,70,'p = mod(p + cell/2, cell) - cell/2',LBLUE,13); d.arrow(910,145,910,185); d.box(700,190,420,70,'sdf(p)  ->  ONE SPHERE',LPINK,14); d.arrow(910,265,910,305); d.box(700,310,420,60,'AN INFINITE GRID OF SPHERES',LCYAN,14)
    F['repeat']=d
    # mesh vs sdf
    d=D(1200,420)
    for k,(n,sides) in enumerate([('8 TRIANGLES',8),('32 TRIANGLES',32)]):
        cx=200+k*350;cy=210; d.text(cx,40,n,13)
        d.poly([(cx+130*math.cos(2*math.pi*i/sides),cy+130*math.sin(2*math.pi*i/sides)) for i in range(sides)],LBLUE)
    d.circle(900,210,130,LBLUE,BLACK,1); d.text(900,40,'SDF: EXACT AT ANY ZOOM',13)
    F['mesh']=d
    # raycast
    d=D(1200,460)
    d.rect(120,90,10,280,GREY); d.text(125,80,'SCREEN',11)
    for i in range(8): d.line(120,100+i*36,130,100+i*36)
    d.circle(40,230,10,BLACK); d.text(40,262,'CAMERA',11)
    for i in range(8):
        y=100+i*36+18
        d.line(40,230,125,y); 
        ex=700; t=(ex-40)/(125-40); ey=230+(y-230)*t
        k=min(1,200/abs(ey-230)) if abs(ey-230)>200 else 1
        d.line(125,y,125+(ex-125)*k,230+(ey-230)*k,dash='4 4')
    d.circle(850,230,120,LBLUE,BLACK,1); d.text(850,230,'SCENE',13)
    d.text(560,430,'ONE RAY PER PIXEL. EACH PIXEL ASKS: WHAT DOES MY RAY HIT FIRST?',12)
    F['raycast']=d
    # sphere tracing
    d=D(1200,500)
    d.circle(930,300,130,LBLUE,BLACK,2)
    def sd(px,py): return math.hypot(px-930,py-300)-130
    ox,oy=60,120; ang=math.atan2(300-120,930-60)
    px,py=ox,oy; d.circle(px,py,6,BLACK); d.text(px,py-20,'CAMERA',11)
    for it in range(9):
        r=sd(px,py)
        if r<2: break
        d.circle(px,py,r,'none','#d33',1,'3 4')
        nx,ny=px+r*math.cos(ang),py+r*math.sin(ang); d.line(px,py,nx,ny,sw=2); d.circle(nx,ny,5,BLACK)
        d.text(px+r*0.5*math.cos(ang),py+r*0.5*math.sin(ang)-12,'d=%.0f'%r,10)
        px,py=nx,ny
    d.text(60,470,'EACH STEP IS AS LONG AS THE DISTANCE TO THE NEAREST SURFACE. THE DOTTED CIRCLE IS SAFE EMPTY SPACE.',12,'start')
    F['spheretrace']=d
    # naive
    d=D(1200,360)
    d.circle(950,180,110,LBLUE,BLACK,2); d.circle(40,180,6,BLACK)
    for i in range(60): d.line(40+i*14,170,40+i*14,190,stroke='#d33')
    d.line(40,180,860,180)
    d.text(400,120,'60 TINY STEPS, ONE DISTANCE CHECK EACH',13); d.text(400,260,'NAIVE MARCHING: SAFE BUT SLOW',12)
    F['naive']=d
    d=D(1200,360)
    d.circle(950,180,110,LBLUE,BLACK,2); d.circle(40,180,6,BLACK); x=40
    for r in [70,90,120,150,160]:
        d.line(x,180,x+r,180,sw=2); d.circle(x+r,180,5); x+=r
    d.text(400,120,'FIVE BIG STEPS, THEN A HIT',13); d.text(400,260,'SPHERE TRACING: SAFE AND FAST',12)
    F['fast']=d
    # grazing
    d=D(1200,520)
    d.circle(600,360,150,LBLUE,BLACK,2)
    ox,oy=40,205; px=ox
    for i in range(30):
        r=max(0,math.hypot(px-600,oy-360)-150) if True else 0
        if r<1: break
        d.line(px,oy,px+r,oy,stroke='#d33'); d.circle(px+r,oy,3); px+=r
    d.text(40,100,'A GRAZING RAY TAKES MANY SMALL STEPS BECAUSE THE SURFACE IS ALWAYS NEARBY',12,'start')
    d.line(ox,oy,1150,oy,dash='5 5')
    F['grazing']=d
    # normal
    d=D(1200,460)
    d.path('M100,380 C 300,380 400,100 700,150 C 900,180 950,300 1100,300',fill='none',sw=3)
    hx,hy=620,142; d.circle(hx,hy,6,'#d33')
    for dx,dy,l in [(14,0,'+x'),(-14,0,'-x'),(0,14,'+y'),(0,-14,'-y')]:
        d.circle(hx+dx*2,hy+dy*2,4,WHITE); d.text(hx+dx*3.2,hy+dy*3.2,l,11)
    d.arrow(hx,hy,hx-25,hy-120,sw=2,stroke='#d33'); d.text(hx-30,hy-140,'NORMAL',12)
    d.text(700,410,'NORMAL = NORMALIZE( SDF(P+dx) - SDF(P-dx), SDF(P+dy) - SDF(P-dy), ... )',13)
    F['normal']=d
    # lighting
    d=D(1200,460)
    d.line(100,380,1100,380,sw=3); hx=500
    d.circle(hx,380,6,'#d33'); d.arrow(hx,380,hx,230,sw=2); d.text(hx+10,230,'N',13,'start')
    d.arrow(hx,380,hx+170,170,sw=2,stroke='#d90'); d.text(hx+185,160,'TO LIGHT L',12,'start')
    d.path('M%d,320 A 60 60 0 0 1 %d,%d'%(hx,hx+40,330),stroke='#000'); d.text(hx+60,300,'ANGLE',11,'start')
    d.text(800,260,'BRIGHTNESS = max(0, dot(N, L))',16,'start'); d.text(800,300,'FACING THE LIGHT: 1.0',12,'start'); d.text(800,325,'SIDEWAYS: 0.0',12,'start')
    F['lighting']=d
    # ao
    d=D(1200,460)
    d.path('M60,380 L400,380 L400,250 L560,250 L560,380 L1140,380',sw=3)
    d.circle(300,380,5,'#d33'); d.circle(480,380,0.1)
    d.circle(480,250,4,'#d33')
    for k,(x,y,n) in enumerate([(300,380,'CROWDED'),(480,250,'OPEN')]): pass
    for t in (30,60,90): d.circle(300,380-t,4); d.line(300,380,300,380-t,dash='3 3')
    for t in (30,60,90): d.circle(480,250-t,4); d.line(480,250,480,250-t,dash='3 3')
    d.text(300,420,'BOX CROWDS THE SPACE: DARKER',12); d.text(480,200,'SAMPLES FIND NOTHING NEARBY: BRIGHT',12)
    d.text(830,200,'COMPARE EXPECTED DISTANCE\nWITH ACTUAL SDF AT EACH SAMPLE\nTHE SHORTFALL = OCCLUSION',12,'start')
    F['ao']=d
    # soft shadow
    d=D(1200,460)
    d.line(60,380,1140,380,sw=3); d.circle(300,380,5,'#d33'); d.circle(950,60,16,YELLOW)
    d.circle(620,220,70,LBLUE,BLACK,1)
    d.line(300,380,950,60,dash='5 4'); d.text(430,250,'MARCH TOWARDS THE LIGHT',12,rot=-26)
    d.line(300,380,960,98,dash='2 5'); 
    d.text(620,220,'OCCLUDER',11); d.text(780,330,'CLOSEST APPROACH = HOW\nSOFT THE SHADOW IS',12,'start')
    d.text(60,430,'min( k * dist / travelled ) ALONG THE RAY GIVES A PENUMBRA FOR FREE',12,'start')
    F['softshadow']=d
    # font sdf
    d=D(1200,420)
    letter=lambda u,v:min(box(.38,.5,.04,.3)(u,v),box(.5,.78,.16,.04)(u,v),box(.5,.22,.16,.04)(u,v),box(.5,.5,.12,.03)(u,v)) if False else min(box(.40,.5,.05,.28)(u,v),box(.55,.25,.12,.05)(u,v),box(.55,.5,.1,.05)(u,v))
    d.field(40,40,340,340,letter,8,0.05,0.35); d.text(210,400,'DISTANCE FIELD STORED AS A LOW-RES TEXTURE',11)
    d.arrow(395,210,450,210)
    d.field(460,40,340,340,lambda u,v:1 if letter(u,v)>0.0 else -1,8,0,2,contour=False); d.text(630,400,'THRESHOLD AT 0: SHARP EDGES',11)
    d.text(830,150,'TEXT AT ANY SIZE\nFROM ONE SMALL TEXTURE',13,'start')
    F['fontsdf']=d
    # pipeline
    d=D(1200,360)
    d.flow(30,150,['PIXEL (x, y)','BUILD RAY','MARCH UNTIL HIT','ESTIMATE NORMAL','LIGHT + SHADOW','COLOUR'],160,70,25,[LBLUE,LBLUE,LPINK,LCYAN,LGREEN,YELLOW],12)
    d.text(600,60,'WHAT ONE FRAGMENT SHADER INSTANCE DOES',13); d.text(600,300,'ALL OF THIS RUNS IN PARALLEL FOR EVERY PIXEL',12)
    F['pipeline']=d
    # steps heat
    d=D(1200,460)
    def steps(u,v):
        # fake iteration count: more near silhouette
        r=abs(math.hypot(u-.5,v-.5)-.25); return r
    d.field(300,40,420,380,lambda u,v:-(0.4-min(0.4,abs(math.hypot(u-.5,v-.5)-.25)))*(-1) if False else abs(math.hypot(u-.5,v-.5)-.25)-0.0,10,0,0.18,('#fff','#fff'),('#ff8c42','#ffffff'),False)
    d.text(780,200,'DARKER ORANGE = MORE STEPS\nPIXELS NEAR THE EDGE COST MOST',12,'start'); d.text(510,445,'STEP COUNT PER PIXEL (SCHEMATIC)',11)
    F['stepheat']=d
    # ops table
    d=D(1200,420)
    rows=[['OPERATION','FORMULA','EFFECT'],['UNION','min(a, b)','CLOSEST SURFACE WINS'],['INTERSECTION','max(a, b)','ONLY WHAT BOTH CONTAIN'],['SUBTRACTION','max(a, -b)','CARVE b OUT OF a'],['SMOOTH UNION','smin(a, b, k)','BLEND LIKE LIQUID'],['SHELL','abs(d) - t','HOLLOW WITH THICKNESS t'],['ROUND','d - r','INFLATE EDGES'],['REPEAT','mod(p, c)','TILE SPACE FOR FREE']]
    d.table(60,30,rows,[260,320,520],48,13); 
    F['optable']=d
    # scene composition
    d=D(1200,420)
    d.box(60,60,200,70,'SPHERE',LBLUE,14); d.box(60,160,200,70,'BOX',LBLUE,14); d.box(60,260,200,70,'PLANE',LBLUE,14)
    d.box(380,100,200,70,'SMOOTH UNION',LPINK,13); d.box(380,230,200,70,'MIN',LPINK,14)
    d.arrow(262,95,378,125); d.arrow(262,195,378,150); d.arrow(582,135,640,200); d.arrow(262,295,378,262); d.arrow(582,265,640,230)
    d.box(640,170,200,90,'SCENE SDF',PURPLE,16); d.arrow(842,215,930,215); d.box(930,175,200,80,'RAYMARCH',LCYAN,14)
    d.text(600,390,'A WHOLE SCENE IS ONE FUNCTION BUILT FROM SMALLER FUNCTIONS',12)
    F['scene']=d
    return F
