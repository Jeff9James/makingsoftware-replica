from dg import *
import math as m, random
B='#2244ff'
RA='#FF9A9A'; RB='#A0B4FF'
def circ(cx,cy,r,n=120): return [(cx+r*m.cos(2*m.pi*i/n),cy+r*m.sin(2*m.pi*i/n)) for i in range(n)]
def rect(x,y,w,h,sub=20):
    pts=[]
    for (ax,ay),(bx,by) in [((x,y),(x+w,y)),((x+w,y),(x+w,y+h)),((x+w,y+h),(x,y+h)),((x,y+h),(x,y))]:
        for k in range(sub): pts.append((ax+(bx-ax)*k/sub,ay+(by-ay)*k/sub))
    return pts
def inside(p,poly):
    x,y=p; c=False; n=len(poly)
    for i in range(n):
        x1,y1=poly[i]; x2,y2=poly[(i+1)%n]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
def seg_int(p,q,r,s):
    d=(q[0]-p[0])*(s[1]-r[1])-(q[1]-p[1])*(s[0]-r[0])
    if abs(d)<1e-9: return None
    t=((r[0]-p[0])*(s[1]-r[1])-(r[1]-p[1])*(s[0]-r[0]))/d
    u=((r[0]-p[0])*(q[1]-p[1])-(r[1]-p[1])*(q[0]-p[0]))/d
    if 0<=t<1 and 0<=u<1: return t,u,(p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1]))
    return None
def crossings(A,B):
    out=[]
    for i in range(len(A)):
        for j in range(len(B)):
            r=seg_int(A[i],A[(i+1)%len(A)],B[j],B[(j+1)%len(B)])
            if r: out.append(r[2])
    return out
def split_pieces(A,Bp):
    """returns list of (points, inside_other) pieces of A's outline split at crossings"""
    pts=[]
    n=len(A)
    for i in range(n):
        p=A[i]; q=A[(i+1)%n]; pts.append(p)
        cs=[]
        for j in range(len(Bp)):
            r=seg_int(p,q,Bp[j],Bp[(j+1)%len(Bp)])
            if r: cs.append((r[0],r[2]))
        for t,pt in sorted(cs): pts.append(('X',pt))
    seq=[]
    for p in pts: seq.append(p)
    # build pieces
    pieces=[];cur=[]
    first_x=None
    flat=[(p if p[0]!='X' else p[1],p[0]=='X') for p in seq]
    idx=[i for i,(p,x) in enumerate(flat) if x]
    if not idx: return [([p for p,_ in flat],inside(flat[0][0],Bp))]
    k=len(flat)
    for a,b in zip(idx,idx[1:]+[idx[0]+k]):
        pc=[flat[(a+t)%k][0] for t in range(0,b-a+1)]
        mid=pc[len(pc)//2] if len(pc)>2 else ((pc[0][0]+pc[-1][0])/2,(pc[0][1]+pc[-1][1])/2)
        pieces.append((pc,inside(mid,Bp)))
    return pieces
def path_of(pc): return 'M '+' L '.join('%.1f %.1f'%p for p in pc)
def poly_path(P): return 'M '+' L '.join('%.1f %.1f'%p for p in P)+' Z'
def draw_shapes(d,A,Bp,stroke=True):
    d.raw('<path d="%s" fill="%s" fill-opacity="0.45" stroke="#000" stroke-dasharray="4 3"/>'%(poly_path(A),RA)); d.raw('<path d="%s" fill="%s" fill-opacity="0.45" stroke="#000" stroke-dasharray="4 3"/>'%(poly_path(Bp),RB))
def result_fill(d,A,Bp,op,tag,x0=0,y0=0,W=1200,H=700):
    d.defs=d.defs.replace('</defs>','<clipPath id="ca%s"><path d="%s"/></clipPath><clipPath id="cb%s"><path d="%s"/></clipPath></defs>'%(tag,poly_path(A),tag,poly_path(Bp)))
    big='M%d %dh%dv%dh-%dz '%(x0,y0,W,H,W)
    d.defs=d.defs.replace('</defs>','<clipPath id="na%s"><path clip-rule="evenodd" d="%s%s"/></clipPath><clipPath id="nb%s"><path clip-rule="evenodd" d="%s%s"/></clipPath></defs>'%(tag,big,poly_path(A),tag,big,poly_path(Bp)))
    C='#444'
    if op=='union':
        d.raw('<path d="%s" fill="%s"/><path d="%s" fill="%s"/>'%(poly_path(A),C,poly_path(Bp),C))
    elif op=='intersect':
        d.raw('<g clip-path="url(#ca%s)"><path d="%s" fill="%s"/></g>'%(tag,poly_path(Bp),C))
    elif op=='subtract':
        d.raw('<g clip-path="url(#nb%s)"><path d="%s" fill="%s"/></g>'%(tag,poly_path(A),C))
    elif op=='subtractba':
        d.raw('<g clip-path="url(#na%s)"><path d="%s" fill="%s"/></g>'%(tag,poly_path(Bp),C))
    elif op=='exclude':
        d.raw('<g clip-path="url(#nb%s)"><path d="%s" fill="%s"/></g><g clip-path="url(#na%s)"><path d="%s" fill="%s"/></g>'%(tag,poly_path(A),C,tag,poly_path(Bp),C))
    d.raw('<path d="%s" fill="none" stroke="#000"/><path d="%s" fill="none" stroke="#000" stroke-width="0"/>'%(poly_path(A),poly_path(Bp)))
def outline(d,A,Bp,keepA,keepB,sw=4,col='#d33'):
    for pc,ins in split_pieces(A,Bp):
        if keepA(ins): d.raw('<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linecap="round"/>'%(path_of(pc),col,sw))
    for pc,ins in split_pieces(Bp,A):
        if keepB(ins): d.raw('<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linecap="round"/>'%(path_of(pc),'#2244ff',sw))
OPS=[('UNION',lambda a:not a,lambda b:not b,'union','A + B'),('INTERSECT',lambda a:a,lambda b:b,'intersect','A x B'),('SUBTRACT (A - B)',lambda a:not a,lambda b:b,'subtract','A - B'),('EXCLUDE (XOR)',lambda a:True,lambda b:True,'exclude','A XOR B')]
def figs_a():
    F={}
    # shapes
    A=circ(130,120,80); Bp=rect(110,90,150,110)
    d=D(1200,420); d.title('TWO SHAPES, FOUR WAYS TO COMBINE THEM')
    for k,(nm,ka,kb,op,sym) in enumerate(OPS):
        dx=40+k*290; Ak=[(x+dx-40,y+30) for x,y in A]; Bk=[(x+dx-40,y+30) for x,y in Bp]
        result_fill(d,Ak,Bk,op,'h%d'%k,0,0,1200,420); d.text(dx+120,310,nm,13); d.text(dx+120,335,sym,12)
    F['fourways']=d
    # venn base sets
    d=D(1200,420); d.title('SETS AS OVERLAPPING SHAPES')
    A2=circ(430,210,110); B2=circ(570,210,110)
    d.raw('<path d="%s" fill="%s" fill-opacity="0.5" stroke="#000"/><path d="%s" fill="%s" fill-opacity="0.5" stroke="#000"/>'%(poly_path(A2),RA,poly_path(B2),RB))
    d.text(360,215,'A ONLY',12); d.text(500,215,'A AND B',12); d.text(650,215,'B ONLY',12); d.text(500,365,'OUTSIDE BOTH',12)
    d.text(900,190,'EVERY POINT IS IN\nA, IN B, IN BOTH\nOR IN NEITHER.',13,'start')
    F['venn']=d
    # parking lot sets: cars
    random.seed(11)
    cars=[]
    for i in range(24):
        cars.append((random.choice('EP'),random.choice('YB'),i))
    def lot(d,x0,y0,pred,title,hl='#FFF1A8'):
        d.rect(x0,y0,380,200,WHITE)
        for c in cars:
            i=c[2]; cx=x0+30+(i%8)*45; cy=y0+30+(i//8)*60
            on=pred(c); col={'Y':'#F5D84A','B':'#6C8CFF'}[c[1]]
            d.rect(cx-14,cy-12,28,24,col if on else '#eee',BLACK if on else '#bbb',2 if on else 1,rx=4); d.text(cx,cy+4,c[0],9,fill='#000' if on else '#bbb')
        d.text(x0+190,y0+225,title,12)
    def mk(title,preds,fn,h=380):
        d=D(1200,h); d.title(title)
        return d
    # union
    d=D(1200,380); d.title('UNION: E + P  =  EVERY ELECTRIC OR PETROL CAR (E = ELECTRIC, P = PETROL)')
    lot(d,60,80,lambda c:c[0]=='E','E'); lot(d,460,80,lambda c:True,'E + P = EVERYTHING HERE')
    F['lotunion']=d
    d=D(1200,380); d.title('INTERSECTION: P x Y  =  YELLOW PETROL CARS (Y = YELLOW, B = BLUE)')
    lot(d,60,80,lambda c:c[0]=='P','P'); lot(d,460,80,lambda c:c[0]=='P' and c[1]=='Y','P x Y')
    F['lotinter']=d
    d=D(1200,380); d.title('SUBTRACTION FROM THE UNIVERSE: 1 - Y  =  BLUE CARS')
    lot(d,60,80,lambda c:True,'1 (ALL CARS)'); lot(d,460,80,lambda c:c[1]=='B','1 - Y')
    F['lotsub']=d
    d=D(1200,380); d.title('EMPTY SET: B x Y = 0 (NO CAR IS BOTH BLUE AND YELLOW)')
    lot(d,60,80,lambda c:c[1]=='B','B'); lot(d,460,80,lambda c:False,'B x Y = NOTHING')
    F['lotempty']=d
    # algebra identities
    d=D(1200,440); d.title('ALGEBRA THAT BEHAVES LIKE ARITHMETIC, AND THAT DOES NOT')
    d.table(100,70,[['EXPRESSION','MEANING','LIKE NORMAL MATHS?'],['Y + B = 1','ALL CARS ARE YELLOW OR BLUE','YES'],['B x Y = 0','NO CAR IS BOTH','YES'],['Y x Y = Y','YELLOW AND YELLOW IS JUST YELLOW','NO (1 x 1 = 1 BUT 2 x 2 = 4)'],['1 + Y = 1','ALL CARS PLUS YELLOW IS STILL ALL CARS','NO']],[240,520,340],64,12,fills=lambda r,c:LGREEN if c==2 and r in(1,2) else (PINK if c==2 and r>2 else WHITE))
    F['identities']=d
    # words mapping
    d=D(1200,380); d.title('THE SAME OPERATIONS, FOUR NAMES')
    d.table(100,70,[['SET ALGEBRA','LOGIC / CODE','DESIGN TOOL','SHAPE RESULT'],['UNION  +','OR','UNION / ADD','EITHER SHAPE'],['INTERSECTION  x','AND','INTERSECT','ONLY WHERE THEY OVERLAP'],['SUBTRACTION  -','AND NOT','SUBTRACT / MINUS FRONT','FIRST SHAPE WITH THE SECOND CUT OUT'],['(ONE OR THE OTHER)','XOR','EXCLUDE','EVERYTHING EXCEPT THE OVERLAP']],[250,220,300,330],60,12)
    F['names']=d
    # truth tables
    def tt(title,name,fn,sym):
        d=D(1200,420); d.title(title)
        rows=[['A','B',name]]+[[str(a),str(b),str(int(fn(a,b)))] for a in (0,1) for b in (0,1)]
        d.table(100,80,rows,[120,120,160],56,16,fills=lambda r,c:YELLOW if c==2 and r>0 and rows[r][2]=='1' else WHITE)
        # mini venn
        A2=circ(780,200,80); B2=circ(880,200,80)
        d.defs=d.defs.replace('</defs>','<clipPath id="va"><path d="%s"/></clipPath></defs>'%poly_path(A2))
        d.raw('<path d="%s" fill="none" stroke="#000"/><path d="%s" fill="none" stroke="#000"/>'%(poly_path(A2),poly_path(B2)))
        result_fill(d,A2,B2,sym,'tt'+name.replace(' ',''),0,0,1200,420)
        d.text(830,330,name+' IN SHAPE FORM',12)
        return d
    F['tor']=tt('OR TRUTH TABLE: UNION','A OR B',lambda a,b:a or b,'union')
    F['tand']=tt('AND TRUTH TABLE: INTERSECTION','A AND B',lambda a,b:a and b,'intersect')
    F['txor']=tt('XOR TRUTH TABLE: EXCLUDE','A XOR B',lambda a,b:a!=b,'exclude')
    F['tnotb']=tt('A AND NOT B: SUBTRACT','A AND NOT B',lambda a,b:a and not b,'subtract')
    # NOT
    d=D(1200,360); d.title('NOT: THE ONLY OPERATION WITH ONE INPUT')
    d.table(100,80,[['A','NOT A'],['0','1'],['1','0']],[160,200],60,16,fills=lambda r,c:WHITE)
    d.text(700,150,'NOT FLIPS EVERYTHING:\nIN BECOMES OUT,\nOUT BECOMES IN.',13,'start')
    F['tnot']=d
    # bitmap logic
    d=D(1200,520); d.title('THE SAME LOGIC ON PIXELS')
    N=12; c1=(5,6,4.5); c2=(8,6,4.5)
    pa=lambda i,j:(i-c1[0])**2+(j-c1[1])**2<c1[2]**2; pb=lambda i,j:(i-c2[0])**2+(j-c2[1])**2<c2[2]**2
    for k,(nm,fn) in enumerate([('A',pa),('B',pb),('A OR B',lambda i,j:pa(i,j) or pb(i,j)),('A AND B',lambda i,j:pa(i,j) and pb(i,j)),('A XOR B',lambda i,j:pa(i,j)!=pb(i,j))]):
        x=30+k*230
        for j in range(N):
            for i in range(14):
                d.rect(x+i*14,100+j*14,14,14,'#111' if fn(i,j) else '#fff','#ddd',0.5)
        d.rect(x,100,196,168,'none',BLACK,1); d.text(x+98,300,nm,13)
    d.text(600,400,'EACH PIXEL IS ASKED THE SAME QUESTION: IS IT IN A? IS IT IN B? THE TABLE GIVES THE ANSWER.',12)
    d.text(600,440,'VECTORS ARE HARDER: THERE ARE NO PIXELS TO LOOP OVER, ONLY OUTLINES.',12)
    F['bitmap']=d
    # algorithm stage 1
    A=circ(300,240,130); Bp=rect(250,150,300,200)
    d=D(1200,500); d.title('STAGE 1: FIND EVERY CROSSING')
    draw_shapes(d,A,Bp)
    for p in crossings(A,Bp): d.circle(p[0],p[1],8,YELLOW)
    d.text(800,200,'WALK EVERY EDGE OF A\nAGAINST EVERY EDGE OF B.\nEACH CROSSING SPLITS THE\nOUTLINE.',13,'start'); d.text(800,340,'%d CROSSINGS FOUND'%len(crossings(A,Bp)),13,'start')
    F['stage1']=d
    # stage 2 classification
    d=D(1200,500); d.title('STAGE 2: IS EACH PIECE INSIDE OR OUTSIDE THE OTHER SHAPE?')
    draw_shapes(d,A,Bp)
    for pc,ins in split_pieces(A,Bp): d.raw('<path d="%s" fill="none" stroke="%s" stroke-width="5"/>'%(path_of(pc),'#118811' if ins else '#d33'))
    for pc,ins in split_pieces(Bp,A): d.raw('<path d="%s" fill="none" stroke="%s" stroke-width="5"/>'%(path_of(pc),'#118811' if ins else '#d33'))
    for p in crossings(A,Bp): d.circle(p[0],p[1],6,YELLOW)
    d.rect(800,200,28,10,'#118811'); d.text(840,210,'PIECE INSIDE THE OTHER SHAPE',12,'start'); d.rect(800,250,28,10,'#d33'); d.text(840,260,'PIECE OUTSIDE THE OTHER SHAPE',12,'start')
    d.text(800,330,'TEST A POINT IN THE MIDDLE OF\nEACH PIECE (RAY CASTING).',12,'start')
    F['stage2']=d
    # stage 3 four ops
    d=D(1200,560); d.title('STAGE 3: KEEP THE RIGHT PIECES')
    for k,(nm,ka,kb,op,sym) in enumerate(OPS):
        x0=30+(k%2)*590; y0=70+(k//2)*250
        A_=[(x*0.55+x0-40,y*0.55+y0-70) for x,y in A]; B_=[(x*0.55+x0-40,y*0.55+y0-70) for x,y in Bp]
        d.raw('<path d="%s" fill="#eee" stroke="none"/><path d="%s" fill="#eee" stroke="none"/>'%(poly_path(A_),poly_path(B_)))
        outline(d,A_,B_,ka,kb,4)
        d.text(x0+390,y0+80,nm,13,'start'); d.text(x0+390,y0+110,{'UNION':'KEEP PIECES\nOUTSIDE THE OTHER','INTERSECT':'KEEP PIECES\nINSIDE THE OTHER','SUBTRACT (A - B)':'A OUTSIDE B,\nB INSIDE A','EXCLUDE (XOR)':'KEEP EVERYTHING,\nFLIP THE INSIDE'}[nm],11,'start')
    F['stage3']=d
    # results from algorithm
    d=D(1200,420); d.title('THE RESULTING OUTLINES')
    for k,(nm,ka,kb,op,sym) in enumerate(OPS):
        x0=20+k*295
        A_=[(x*0.5+x0-50,y*0.5+30) for x,y in A]; B_=[(x*0.5+x0-50,y*0.5+30) for x,y in Bp]
        result_fill(d,A_,B_,op,'r%d'%k,0,0,1200,420); d.text(x0+110,270,nm,12)
    F['results']=d
    # point in shape
    d=D(1200,460); d.title('POINT-IN-SHAPE TEST: COUNT CROSSINGS ON A RAY')
    sh=circ(300,230,130,60); d.raw('<path d="%s" fill="%s" fill-opacity="0.4" stroke="#000"/>'%(poly_path(sh),LBLUE))
    for (px,py,ins) in [(300,230,True),(520,150,False)]:
        d.circle(px,py,7,YELLOW); d.line(px,py,760,py,stroke='#d33',sw=2)
        n=sum(1 for i in range(len(sh)) if (sh[i][1]>py)!=(sh[(i+1)%len(sh)][1]>py) and (sh[i][0]+(py-sh[i][1])*(sh[(i+1)%len(sh)][0]-sh[i][0])/(sh[(i+1)%len(sh)][1]-sh[i][1]))>px)
        d.text(800,py+4,'%d CROSSING%s: %s'%(n,'' if n==1 else 'S','ODD = INSIDE' if n%2 else 'EVEN = OUTSIDE'),12,'start')
    d.text(600,420,'ODD NUMBER OF CROSSINGS MEANS INSIDE. EVEN MEANS OUTSIDE.',13)
    F['pip']=d
    # winding / donut
    d=D(1200,460); d.title('HOLES: SAME DIRECTION FILLS, OPPOSITE DIRECTION CUTS')
    for k,(nm,rev) in enumerate([('BOTH CLOCKWISE: NO HOLE',False),('OPPOSITE DIRECTIONS: HOLE',True)]):
        x=300+k*500
        outer=circ(x,220,120,60); inner=circ(x,220,60,60)
        if rev: inner=inner[::-1]
        d.raw('<path d="%s %s" fill="#444" fill-rule="nonzero"/>'%(poly_path(outer),poly_path(inner)))
        d.arrow(x+120,220,x+120,170,sw=2) if False else None
        d.text(x,395,nm,13)
    F['winding']=d
    # degenerate cases
    d=D(1200,440); d.title('DEGENERATE CASES: WHERE THE TIDY ALGORITHM BREAKS')
    cases=[('EDGES OVERLAP\nEXACTLY',[(0,0,100,0),(30,0,130,0)]),('SHAPES JUST\nTOUCH AT A POINT',None),('TANGENT CIRCLES',None),('A VERTEX LANDS ON\nANOTHER EDGE',None)]
    d.rect(60,100,230,200,WHITE); d.rect(120,140,110,110,RA,BLACK,2); d.rect(170,140,110,110,RB,BLACK,2) 
    d.text(175,330,cases[0][0],11)
    d.rect(330,100,230,200,WHITE); d.rect(360,150,100,100,RA,BLACK,2); d.rect(460,200,100,100,RB,BLACK,2); d.circle(460,250,6,YELLOW); d.text(445,330,cases[1][0],11)
    d.rect(600,100,230,200,WHITE); d.circle(670,200,60,RA); d.circle(790,200,60,RB); d.circle(730,200,6,YELLOW); d.text(715,330,cases[2][0],11)
    d.rect(870,100,230,200,WHITE); d.rect(890,150,100,100,RA,BLACK,2); d.poly([(990,160),(1070,200),(990,240)],fill=RB,stroke=BLACK,sw=2); d.circle(990,200,6,YELLOW); d.text(985,330,cases[3][0],11)
    d.text(600,390,'IS THAT TOUCH A CROSSING OR NOT? THE CODE MUST DECIDE THE SAME WAY EVERY TIME.',12)
    F['degen']=d
    # near miss
    d=D(1200,420); d.title('NEAR-MISSES: ARE THESE EDGES THE SAME?')
    d.rect(100,100,300,220,WHITE); d.line(130,210,370,210,sw=3,stroke='#d33'); d.line(130,214,370,214,sw=3,stroke=B); d.text(250,350,'4 UNITS APART OR THE SAME EDGE?',11)
    d.rect(500,100,300,220,WHITE); d.line(530,210,770,210,sw=3,stroke='#d33'); d.line(530,210.3,770,210.3,sw=3,stroke=B); d.text(650,350,'0.3 APART: PROBABLY THE SAME',11)
    d.text(1000,200,'FLOATING POINT NUMBERS\nROUND OFF, SO "EXACTLY\nEQUAL" ALMOST NEVER\nHAPPENS. A TOLERANCE\nSNAPS NEAR-MISSES.',12,'start')
    F['nearmiss']=d
    # curve intersections
    d=D(1200,460); d.title('CURVES CAN CROSS MANY TIMES')
    def bez(p0,p1,p2,p3,n=80): return [((1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t*t*p2[0]+t**3*p3[0],(1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t*t*p2[1]+t**3*p3[1]) for t in [i/n for i in range(n+1)]]
    c1=bez((100,300),(300,-100),(500,600),(700,100)); c2=bez((100,100),(300,500),(500,-100),(700,300))
    c1=[(x+100,y*0.7+80) for x,y in c1]; c2=[(x+100,y*0.7+80) for x,y in c2]
    d.raw('<path d="%s" fill="none" stroke="%s" stroke-width="3"/><path d="%s" fill="none" stroke="%s" stroke-width="3"/>'%(path_of(c1),'#d33',path_of(c2),B))
    xs=[]
    for i in range(len(c1)-1):
        for j in range(len(c2)-1):
            r=seg_int(c1[i],c1[i+1],c2[j],c2[j+1])
            if r: xs.append(r[2])
    for p in xs: d.circle(p[0],p[1],8,YELLOW)
    d.text(1000,200,'%d CROSSINGS BETWEEN\nTWO CUBIC CURVES.\nIN THEORY UP TO 9.'%len(xs),13,'start'); d.text(600,430,'NO SIMPLE FORMULA EXISTS. SOFTWARE FINDS THEM NUMERICALLY.',12)
    F['curves']=d
    # donut by subtract
    d=D(1200,420); d.title('SUBTRACT MAKES HOLES')
    A_=circ(220,200,110); B_=circ(220,200,55)
    d.raw('<path d="%s" fill="%s" stroke="#000"/>'%(poly_path(A_),RA)); d.text(220,350,'CIRCLE',12); d.text(420,205,'-',34)
    d.raw('<path d="%s" fill="%s" stroke="#000"/>'%(poly_path([(x+330,y) for x,y in B_]),RB)); d.text(550,350,'SMALLER CIRCLE',12); d.text(780,205,'=',34)
    d.raw('<path d="%s %s" fill="#444" fill-rule="evenodd"/>'%(poly_path([(x+800,y) for x,y in A_]),poly_path([(x+800,y) for x,y in B_]))); d.text(1020,350,'A DONUT (AND THE LETTER O)',12)
    F['donut']=d
    # build up shape
    d=D(1200,560); d.title('BUILDING A SHAPE BY OPERATIONS')
    steps=[('CIRCLE',None),('SUBTRACT A RECTANGLE','sub'),('UNION A TRIANGLE','uni')]
    base=circ(0,0,80)
    for k in range(3):
        x=200+k*400; y=240
        sh=[(x+px,y+py) for px,py in base]
        d.defs=d.defs.replace('</defs>','<clipPath id="bs%d"><path clip-rule="evenodd" d="M%d 0h1200v600h-1200z %s"/></clipPath></defs>'%(k,x-600 if False else -100,'M %d %d h120 v50 h-120 z'%(x,y-25)))
        if k==0: d.raw('<path d="%s" fill="#444"/>'%poly_path(sh))
        if k>=1:
            d.defs=d.defs.replace('</defs>','<clipPath id="bq%d"><path clip-rule="evenodd" d="M-100 -100h1500v900h-1500z M %d %d h120 v50 h-120 z"/></clipPath></defs>'%(k,x,y-25))
            d.raw('<g clip-path="url(#bq%d)"><path d="%s" fill="#444"/></g>'%(k,poly_path(sh)))
        if k==2: d.raw('<path d="M %d %d L %d %d L %d %d Z" fill="#444"/>'%(x-20,y-80,x+40,y-140,x+60,y-60))
        d.text(x,400,['CIRCLE','CUT A SLOT','ADD A POINT'][k],13)
    d.arrow(300,240,360,240) if False else None
    d.text(600,470,'NOBODY PLACES EVERY POINT. YOU SHAPE THINGS BY ADDING AND REMOVING.',12)
    F['build']=d
    # order matters
    d=D(1200,420); d.title('ORDER MATTERS FOR SUBTRACT')
    A_=circ(130,150,80); B_=rect(100,110,150,100)
    for k,(nm,op) in enumerate([('A - B','subtract'),('B - A','subtractba')]):
        dx=100+k*500; Ak=[(x+dx,y+20) for x,y in A_]; Bk=[(x+dx,y+20) for x,y in B_]; result_fill(d,Ak,Bk,op,'o%d'%k,0,0,1200,420); d.text(dx+130,330,nm,14)
    d.text(1050,200,'UNION, INTERSECT\nAND XOR DO NOT CARE\nWHICH SHAPE IS FIRST.',12,'start')
    F['order']=d
    # live vs flattened
    d=D(1200,380); d.title('LIVE OPERATIONS VERSUS FLATTENED RESULTS')
    d.box(80,100,430,120,'LIVE (COMPOUND SHAPE)\nSTILL TWO EDITABLE SHAPES\nOPERATION RE-RUNS ON EDIT',LBLUE,13); d.box(560,100,430,120,'FLATTENED\nONE NEW PATH\nORIGINAL SHAPES GONE',YELLOW,13)
    d.text(600,300,'KEEP THE LIVE VERSION UNTIL YOU ARE SURE.',13)
    F['live']=d
    # recap
    d=D(1200,420); d.title('THE WHOLE IDEA IN FOUR LINES')
    rows=[('LOGIC','TRUE / FALSE QUESTIONS ABOUT MEMBERSHIP'),('TABLES','OR, AND, XOR, NOT'),('GEOMETRY','FIND CROSSINGS, CLASSIFY PIECES, KEEP THE RIGHT ONES'),('REALITY','EDGE CASES AND ROUNDING MAKE IT HARD')]
    for i,(a,b) in enumerate(rows): d.box(150,70+i*80,240,62,a,[LBLUE,LCYAN,YELLOW,LPINK][i],14); d.box(410,70+i*80,640,62,b,WHITE,13)
    F['recap']=d
    return F


def figs():
    F=figs_a(); F.update(figs_b()); return F

def two(d,x,y,r=60,off=45,fa='#A0B4FF',fb='#FF9A9A',op=0.7):
    d.raw('<circle cx="%s" cy="%s" r="%s" fill="%s" fill-opacity="%s" stroke="#000" stroke-width="2"/>'%(x-off/2,y,r,fa,op))
    d.raw('<circle cx="%s" cy="%s" r="%s" fill="%s" fill-opacity="%s" stroke="#000" stroke-width="2"/>'%(x+off/2,y,r,fb,op))

def figs_b():
    F={}
    d=D(1200,360,'subtractab'); d.text(600,26,'SUBTRACT IS NOT SYMMETRIC: A - B IS NOT B - A',15)
    for i,(lab,keep) in enumerate([('A - B','a'),('B - A','b')]):
        cx=330+i*540; cy=170
        d.raw('<defs><clipPath id="c%d"><circle cx="%d" cy="%d" r="80"/></clipPath><clipPath id="e%d"><rect x="0" y="0" width="1200" height="400"/></clipPath></defs>'%(i,cx-45 if keep=='a' else cx+45,cy,i))
        ca=(cx-45,'#A0B4FF'); cb=(cx+45,'#FF9A9A')
        main,other=(ca,cb) if keep=='a' else (cb,ca)
        d.raw('<circle cx="%d" cy="%d" r="80" fill="%s" stroke="none"/>'%(main[0],cy,main[1]))
        d.raw('<circle cx="%d" cy="%d" r="80" fill="#fff" stroke="none"/>'%(other[0],cy))
        d.raw('<circle cx="%d" cy="%d" r="80" fill="none" stroke="#999" stroke-dasharray="4 4"/>'%(other[0],cy))
        d.text(cx,290,lab,16)
    d.text(600,335,'THE DASHED OUTLINE IS THE SHAPE THAT WAS CUT AWAY. THE TOP SHAPE IS THE ONE THAT CUTS.',11)
    F['subtractab']=d
    d=D(1200,360,'xorderiv'); d.text(600,26,'XOR = UNION MINUS INTERSECTION',15)
    items=[('A + B','#A0B4FF','#A0B4FF'),('A x B','#fff','#E0B0FF'),('A XOR B','#A0B4FF','#fff')]
    for i,(lab,_,_) in enumerate(items):
        cx=200+i*400; cy=160
        if i==0:
            d.raw('<circle cx="%d" cy="%d" r="70" fill="#C7D2FF" stroke="#000" stroke-width="2"/><circle cx="%d" cy="%d" r="70" fill="#C7D2FF" stroke="#000" stroke-width="2"/>'%(cx-40,cy,cx+40,cy))
        elif i==1:
            d.raw('<defs><clipPath id="xi"><circle cx="%d" cy="%d" r="70"/></clipPath></defs><circle cx="%d" cy="%d" r="70" fill="#fff" stroke="#bbb"/><circle cx="%d" cy="%d" r="70" fill="#fff" stroke="#bbb"/><circle cx="%d" cy="%d" r="70" fill="#E0B0FF" stroke="#000" stroke-width="2" clip-path="url(#xi)"/>'%(cx-40,cy,cx-40,cy,cx+40,cy,cx+40,cy))
        else:
            d.raw('<circle cx="%d" cy="%d" r="70" fill="#C7D2FF" stroke="#000" stroke-width="2"/><circle cx="%d" cy="%d" r="70" fill="#C7D2FF" stroke="#000" stroke-width="2"/><defs><clipPath id="xj"><circle cx="%d" cy="%d" r="70"/></clipPath></defs><circle cx="%d" cy="%d" r="70" fill="#fff" stroke="#000" stroke-width="2" clip-path="url(#xj)"/>'%(cx-40,cy,cx+40,cy,cx-40,cy,cx+40,cy))
        d.text(cx,280,lab,15)
    d.text(400,160,'-',34); d.text(800,160,'=',34)
    d.text(600,335,'KEEP EVERYTHING IN EITHER SHAPE, THEN PUNCH OUT THE OVERLAP.',11)
    F['xorderiv']=d
    d=D(1200,380,'demorgan'); d.text(600,26,"DE MORGAN'S LAW: NOT(A AND B) = (NOT A) OR (NOT B)",15)
    rows=[['A','B','A AND B','NOT(A AND B)','NOT A','NOT B','(NOT A) OR (NOT B)'],['0','0','0','1','1','1','1'],['0','1','0','1','1','0','1'],['1','0','0','1','0','1','1'],['1','1','1','0','0','0','0']]
    d.table(80,70,rows,[90,90,140,190,110,110,330],50,12,fills=lambda r,c:(YELLOW if c in (3,6) else WHITE))
    d.text(600,340,'THE TWO HIGHLIGHTED COLUMNS MATCH ROW BY ROW. SAME RULE FOR SHAPES: THE OUTSIDE OF AN INTERSECTION IS THE UNION OF THE OUTSIDES.',11)
    F['demorgan']=d
    d=D(1200,380,'venn3'); d.text(600,26,'THREE SETS MAKE SEVEN REGIONS (PLUS THE OUTSIDE)',15)
    cx,cy=380,200
    for (x,y,c) in [(cx-45,cy-30,'#A0B4FF'),(cx+45,cy-30,'#FF9A9A'),(cx,cy+50,'#FFF1A8')]:
        d.raw('<circle cx="%d" cy="%d" r="95" fill="%s" fill-opacity="0.6" stroke="#000" stroke-width="2"/>'%(x,y,c))
    for (x,y,t) in [(cx-80,cy-55,'A'),(cx+80,cy-55,'B'),(cx,cy+105,'C'),(cx,cy-60,'AB'),(cx-40,cy+10,'AC'),(cx+40,cy+10,'BC'),(cx,cy-8,'ABC')]:
        d.text(x,y,t,13)
    rows=[['REGION','MEANING'],['A','ONLY A'],['AB','A AND B, NOT C'],['ABC','ALL THREE'],['EVERYTHING ELSE','NONE OF THEM (0 IN THE TABLE)']]
    d.table(650,100,rows,[170,340],44,12)
    d.text(820,340,'N SETS GIVE 2^N - 1 REGIONS. FOR 3 THAT IS 7.',11)
    F['venn3']=d
    d=D(1200,380,'crossparity'); d.text(600,26,'IS A POINT INSIDE? COUNT THE CROSSINGS ON A RAY',15)
    d.poly([(180,260),(240,100),(420,80),(520,200),(400,300)],'#EEF1FF',BLACK,2)
    d.circle(330,190,6,PINK,BLACK,2); d.circle(120,120,6,YELLOW,BLACK,2)
    d.arrow(336,190,700,190,dash='5 4'); d.arrow(126,120,700,120,dash='5 4')
    for x,y in [(472,190)]: d.circle(x,y,5,BLACK,BLACK,1)
    d.text(580,172,'1 CROSSING: INSIDE',12); d.text(560,100,'0 OR 2 CROSSINGS: OUTSIDE',12)
    d.circle(300,120,0,WHITE); 
    d.text(800,250,'ODD = INSIDE\nEVEN = OUTSIDE',14)
    d.text(600,345,'THIS IS THE SAME EVEN-ODD TEST FILL RULES USE, AND HOW EACH SEGMENT GETS CLASSIFIED.',11)
    F['crossparity']=d
    d=D(1200,380,'compound'); d.text(600,26,'INTERSECT AND SUBTRACT CAN LEAVE HOLES AND SEVERAL PIECES',15)
    d.rect(110,100,200,180,'#A0B4FF',BLACK,2); d.circle(210,190,50,WHITE,BLACK,2)
    d.text(210,310,'SUBTRACT A CIRCLE FROM\nA SQUARE: ONE HOLE',12)
    d.raw('<defs><clipPath id="cm"><rect x="440" y="140" width="40" height="100"/><rect x="540" y="140" width="40" height="100"/></clipPath></defs>')
    d.rect(440,100,140,180,'#FF9A9A',BLACK,2); d.rect(480,100,60,180,WHITE,WHITE,0); d.line(480,100,480,280); d.line(540,100,540,280)
    d.text(510,310,'CUT A SLOT THROUGH:\nTWO SEPARATE PIECES',12)
    d.text(900,190,'THE RESULT IS NOT ALWAYS ONE\nOUTLINE. THE ALGORITHM RETURNS\nA LIST OF CLOSED CONTOURS.',12)
    F['compound']=d
    d=D(1200,380,'tangent'); d.text(600,26,'TANGENT SHAPES: THE CASE EVERY LIBRARY HAS TO DECIDE',15)
    d.circle(210,170,70,'#A0B4FF',BLACK,2); d.circle(350,170,70,'#FF9A9A',BLACK,2); d.circle(280,170,5,BLACK,BLACK,1)
    d.text(280,290,'TOUCHING AT ONE POINT',12)
    d.circle(650,170,70,'#A0B4FF',BLACK,2); d.circle(790,168,70,'#FF9A9A',BLACK,2)
    d.text(720,290,'OVERLAPPING BY 0.0001',12)
    d.text(1000,170,'IS IT ONE SHAPE OR TWO?\nFLOATING-POINT ROUNDING\nDECIDES, UNLESS THE CODE\nSNAPS NEAR-MISSES.',11)
    d.text(600,345,'NEAR-TANGENT CASES ARE WHERE NAIVE BOOLEAN CODE PRODUCES SLIVERS OR CRASHES.',11)
    F['tangent']=d
    d=D(1200,380,'bezierints'); d.text(600,26,'TWO CUBIC CURVES CAN CROSS UP TO NINE TIMES',15)
    d.path('M100,300 C250,0 450,400 600,60',sw=3,stroke='#2d5bd8')
    d.path('M100,60 C300,400 400,-60 600,300',sw=3,stroke='#c00')
    d.text(900,150,'LINE vs LINE: 1 CROSSING\nLINE vs CUBIC: UP TO 3\nCUBIC vs CUBIC: UP TO 9',13)
    d.text(900,260,'NO SIMPLE FORMULA: SOLVERS\nSUBDIVIDE THE CURVES UNTIL\nTHEIR BOXES STOP OVERLAPPING.',11)
    F['bezierints']=d
    d=D(1200,380,'crescent'); d.text(600,26,'SUBTRACT AS A DESIGN TOOL: DRAW SIMPLE, CUT TO SHAPE',15)
    d.circle(200,180,80,'#FFF1A8',BLACK,2); d.text(200,300,'CIRCLE',12)
    d.text(330,180,'-',34); d.circle(460,160,80,'#EEE',BLACK,2); d.text(460,300,'CIRCLE, SHIFTED',12)
    d.text(590,180,'=',34)
    d.raw('<defs><mask id="mc"><rect width="1200" height="400" fill="#fff"/><circle cx="800" cy="160" r="80" fill="#000"/></mask></defs><circle cx="740" cy="180" r="80" fill="#FFF1A8" stroke="none" mask="url(#mc)"/>')
    d.text(760,300,'CRESCENT',12)
    d.text(1000,180,'ONE CUT REPLACES\nDOZENS OF POINTS\nDRAWN BY HAND.',12)
    F['crescent']=d
    return F
