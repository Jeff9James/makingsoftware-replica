from dg import *
from dg import _flow
import math, numpy as np

def lanes(d,x,y,n,w,h,fn,size=10):
    for i in range(n):
        f,t=fn(i)
        d.box(x+i*w,y,w-4,h,t,f,size)

def figs_a():
    F={}
    # --- dependency chain limits pipelining
    d=D(1200,360,'depend'); d.text(600,26,'WHY ONE INSTRUCTION STREAM CAN ONLY OVERLAP SO MUCH',15)
    stages=['F','D','E','M','W']
    for r,(nm,dep) in enumerate([('A: LOAD X',None),('B: ADD X, 1','A'),('C: MUL B, 2','B'),('D: STORE C','C')]):
        y=70+r*60
        d.text(150,y+16,nm,12,'end')
        stall = r
        for si,sname in enumerate(stages):
            x=170+(si+stall)*110
            d.box(x,y,100,34,sname,[LBLUE,YELLOW,GREEN,LPINK,ORANGE][si],12)
        if dep: d.text(170+stall*110-20,y+16,'WAITS FOR '+dep,10,'end',fill='#C33')
    d.text(600,330,'B NEEDS A\'S RESULT. C NEEDS B\'S. THE PIPELINE FILLS WITH BUBBLES.',12)
    F['depend']=d

    # --- branch prediction
    d=D(1200,380,'fortune'); d.text(600,26,'BRANCH PREDICTION: GUESS, RUN AHEAD, PRAY',15)
    d.box(80,160,150,60,'if (x > 0)',YELLOW,13)
    d.arrow(230,190,330,120); d.arrow(230,190,330,260)
    d.box(340,90,220,60,'GUESSED PATH:\nRUN IT NOW, UNCHECKED',GREEN,12)
    d.box(340,230,220,60,'OTHER PATH:\nIGNORED... FOR NOW',GREY,12)
    d.arrow(560,120,660,120); d.arrow(560,260,660,260)
    d.box(670,90,220,60,'GUESS RIGHT:\nFREE SPEED',GREEN,13)
    d.box(670,230,220,60,'GUESS WRONG: THROW IT\nALL AWAY AND RESTART',PINK,12)
    d.text(600,340,'MODERN CPUS GUESS RIGHT ~97% OF THE TIME - AND BURN HUGE SILICON TO DO IT.',12)
    F['fortune']=d

    # --- CPU silicon budget
    d=D(1200,340,'siliconcpu'); d.text(600,26,'WHAT A CPU\'S SILICON IS ACTUALLY SPENT ON',15)
    d.rect(150,80,900,140,GREY,BLACK,2)
    d.rect(150,80,540,140,LBLUE,BLACK,1); d.text(420,150,'MANAGING THE FLOW: PREDICTION,\nREORDERING, CACHES, DECODERS',13)
    d.rect(690,80,360,140,YELLOW,BLACK,1); d.text(870,150,'ACTUAL\nARITHMETIC',13)
    d.text(600,270,'THE CALCULATOR IS THE SMALL PART.',12)
    d.text(600,300,'SO: WHAT IF YOUR PROBLEM DOESN\'T NEED FORTUNE TELLING?',12)
    F['siliconcpu']=d

    # --- pixels independent
    d=D(1200,400,'pixelindep'); d.text(600,26,'EVERY PIXEL: SAME MATH, DIFFERENT INPUTS, ZERO DEPENDENCIES',15)
    yy,xx=np.mgrid[0:12,0:16]
    tri=((xx>2)&(xx<13)&(yy>1)&(yy<10)&(yy>0.6*xx-1)).astype(float)
    for r in range(12):
        for c in range(16):
            f=BLUE if tri[r,c] else WHITE
            d.rect(80+c*26,60+r*26,26,26,f,'#999',0.5)
    d.text(680,120,'COLOR = DOT(NORMAL, LIGHT)',13,'start')
    d.text(680,160,'PIXEL (3,7) DOESN\'T NEED',13,'start')
    d.text(680,188,'PIXEL (4,7)\'S ANSWER.',13,'start')
    d.text(680,238,'NO ARROWS BETWEEN PIXELS.',13,'start')
    d.text(680,266,'THAT\'S "EMBARRASSINGLY PARALLEL".',13,'start')
    F['pixelindep']=d

    # --- chefs vs stadium
    d=D(1200,420,'stadium'); d.text(600,26,'TWO PHILOSOPHIES',15)
    for i in range(4):
        d.box(100+i*130,80,110,110,'BIG\nCORE',LBLUE,12)
    d.text(295,250,'CPU: A FEW GENIUS CHEFS',13)
    d.text(295,278,'CAN COOK ANYTHING, ONE AT A TIME',11)
    for r in range(8):
        for c in range(23):
            d.rect(620+c*22,60+r*22,22,22,YELLOW,'#999',0.5)
    d.text(875,260,'GPU: A STADIUM OF SANDWICH MAKERS',13)
    d.text(875,288,'ONE RECIPE EACH - ALL AT ONCE',11)
    F['stadium']=d

    # --- SIMT
    d=D(1200,400,'simt'); d.text(600,26,'SIMT: ONE INSTRUCTION, 32 LANES OF DATA',15)
    d.box(80,160,200,80,'ONE INSTRUCTION\nDECODER',LBLUE,13)
    for r in range(4):
        for c in range(8):
            x=420+c*90; y=60+r*70
            d.box(x,y,80,54,'ALU\nDATA %d'%(r*8+c),YELLOW,11)
    d.arrow(280,200,410,200,sw=3)
    d.text(600,370,'SINGLE INSTRUCTION, MULTIPLE THREADS. ONE DECODER DRIVES 32 ALUS.',11)
    F['simt']=d

    # --- warp divergence
    d=D(1200,470,'divergence'); d.text(600,26,'WARP DIVERGENCE: WHEN HALF THE WARP WANTS THE OTHER BRANCH',15)
    d.text(150,80,'TIME ->',11,'start')
    for t in range(6):
        x=250+t*140
        d.text(x+32,80,'CYCLE %d'%(t+1),10)
        for lane in range(8):
            if t<3: active=lane<4; branch='A'
            else: active=lane>=4; branch='B'
            f=(GREEN if branch=='A' else BLUE) if active else GREY
            d.box(x,110+lane*32,64,26,'%s'%('AB'[t>=3] if active else '-'),f,11)
    d.text(250+3*140+32,110+8*32+26,'BRANCH A: LANES 0-3 ACTIVE, 4-7 MASKED OFF',11)
    d.text(250+3*140+32,110+8*32+52,'BRANCH B: NOW THE OTHER HALF RUNS',11)
    d.text(600,452,'BOTH BRANCHES RUN, ONE AFTER THE OTHER. THE `if` JUST COST DOUBLE.',12)
    F['divergence']=d

    # --- uniform vs divergent timing
    d=D(1200,340,'uniform'); d.text(600,26,'THE HARDWARE IS FAST PRECISELY WHEN THE WORK IS UNIFORM',15)
    d.bars(150,80,900,180,[100,52],fill=[GREEN,PINK],labels=['UNIFORM WORK: FULL SPEED','DIVERGENT CODE: RUNS BOTH PATHS'],size=12)
    d.text(600,300,'WHY GPU CODE LOOKS ALLERGIC TO `if` STATEMENTS.',12)
    F['uniform']=d

    # --- feeding the beast
    d=D(1200,380,'feed'); d.text(600,26,'FEEDING THE BEAST: THE NUMBERS ARE SILLY',15)
    _flow(d,90,80,['3840 x 2160\n= 8.3M PIXELS','x 60 FRAMES\nPER SECOND','= 500M PIXELS\nPER SECOND','EACH NEEDS READS\nAND WRITES'],w=220,h=80,gap=40,size=12,fills=[LBLUE,YELLOW,ORANGE,PINK])
    d.text(600,220,'AND EVERY PIXEL WANTS TEXTURE DATA, VERTEX DATA, FRAME BUFFER ACCESS...',12)
    d.text(600,260,'THE MATH WAS NEVER THE HARD PART.',13)
    d.text(600,290,'KEEPING THE BEAST FED IS.',13)
    F['feed']=d

    # --- bandwidth bars
    d=D(1200,340,'bandwidth'); d.text(600,26,'MEMORY BANDWIDTH: AN ORDER OF MAGNITUDE APART',15)
    d.bars(200,80,800,180,[100,1000],vmax=1000,fill=[LBLUE,YELLOW],labels=['CPU: ~100 GB/S','GPU: ~1 TB/S'],size=12)
    d.text(600,300,'WHY THE GPU HAS ITS OWN MEMORY SOLDERED AS CLOSE AS POSSIBLE.',11)
    F['bandwidth']=d

    # --- GPU board
    d=D(1200,380,'gddr'); d.text(600,26,'WHY GRAPHICS CARDS ARE THEIR OWN BOARD',15)
    d.rect(250,70,700,240,'#2E7D32',BLACK,2)
    d.rect(520,140,160,160,'#333',BLACK,2); d.text(600,220,'GPU\nDIE',14,fill=WHITE)
    for i in range(4):
        d.rect(280,100+i*50,90,36,'#111',BLACK,1); d.text(325,118+i*50,'VRAM',9,fill=WHITE)
        d.rect(830,100+i*50,90,36,'#111',BLACK,1); d.text(875,118+i*50,'VRAM',9,fill=WHITE)
    d.rect(250,290,140,20,'#C9A227',BLACK,1); d.text(320,300,'PCIE',9)
    d.text(600,350,'DEDICATED MEMORY, MILLIMETERS FROM THE DIE. PHYSICAL DISTANCE IS BANDWIDTH.',11)
    F['gddr']=d

    # --- shader types
    d=D(1200,360,'shadertypes'); d.text(600,26,'THE TWO SHADERS YOU ACTUALLY WRITE',15)
    _flow(d,60,70,['TRIANGLE\nVERTICES','VERTEX SHADER:\nWHERE DOES EACH\nVERTEX LAND?','POSITIONS\nON SCREEN'],w=250,h=90,gap=60,size=11,fills=[GREY,LBLUE,GREY])
    _flow(d,60,210,['PIXELS OF\nTHE TRIANGLE','FRAGMENT SHADER:\nWHAT COLOR IS\nTHIS PIXEL?','THE FINAL\nIMAGE'],w=250,h=90,gap=60,size=11,fills=[GREY,YELLOW,GREY])
    d.text(600,330,'EACH SHADER IS WRITTEN FOR ONE ITEM. THE HARDWARE RUNS IT ON MILLIONS.',12)
    F['shadertypes']=d

    # --- you don't write the loop
    d=D(1200,340,'noloop'); d.text(600,26,'YOU DON\'T WRITE THE LOOP. THE HARDWARE IS THE LOOP.',15)
    d.box(100,80,360,160,'COLOR = TEXTURE(UV)\n  x DOT(NORMAL, LIGHT)\n  + SPECULAR',WHITE,13)
    d.text(280,270,'THE BODY OF THE LOOP',11)
    d.arrow(470,160,560,160,sw=2)
    for r in range(3):
        for c in range(6):
            d.box(580+c*95,60+r*80,85,60,'PIXEL\n%d'%(r*6+c),YELLOW,10)
    d.text(820,320,'RUN ON EVERY PIXEL AT ONCE',11)
    F['noloop']=d

    # --- matmul computed
    d=D(1200,440,'matmul'); d.text(600,26,'MATRIX MULTIPLY: EVERY OUTPUT CELL IS AN INDEPENDENT DOT PRODUCT',15)
    rng=np.random.default_rng(3)
    A=rng.integers(0,5,(4,4)); B=rng.integers(0,5,(4,4)); C=A@B
    cell=44
    d.text(150+2*cell,60,'A',13)
    for r in range(4):
        for c in range(4): d.box(150+c*cell,80+r*cell,cell,cell,str(A[r,c]),LBLUE if r==1 else WHITE,13)
    d.text(150+4*cell+30,80+2*cell,'x',16)
    d.text(420+2*cell,60,'B',13)
    for r in range(4):
        for c in range(4): d.box(420+c*cell,80+r*cell,cell,cell,str(B[r,c]),YELLOW if c==2 else WHITE,13)
    d.text(420+4*cell+30,80+2*cell,'=',16)
    d.text(690+2*cell,60,'C',13)
    for r in range(4):
        for c in range(4): d.box(690+c*cell,80+r*cell,cell,cell,str(C[r,c]),GREEN if (r==1 and c==2) else WHITE,13)
    row=A[1]; col=B[:,2]; terms=' + '.join('%dx%d'%(row[k],col[k]) for k in range(4))
    d.text(600,300,'C[1][2] = ROW 1 OF A . COLUMN 2 OF B',13)
    d.text(600,334,terms+' = %d'%C[1,2],12)
    d.text(600,376,'16 CELLS, 16 INDEPENDENT DOT PRODUCTS. A 4096x4096 MATRIX: 68 BILLION OF THEM.',12)
    d.text(600,406,'A GPU DOES THOUSANDS AT ONCE.',12)
    F['matmul']=d

    # --- dot product anatomy
    d=D(1200,300,'dotproduct'); d.text(600,26,'ONE DOT PRODUCT, UP CLOSE',15)
    a=[3,1,4,1]; b=[2,0,5,3]
    d.cells(250,80,a,60,60,LBLUE,16); d.text(210,110,'ROW',12,'end')
    d.cells(250,160,b,60,60,YELLOW,16); d.text(210,190,'COLUMN',12,'end')
    prods=[x*y for x,y in zip(a,b)]
    d.text(620,140,'x',20)
    d.cells(700,120,prods,60,60,WHITE,16)
    d.text(960,140,'=',20)
    d.box(1020,120,80,60,str(sum(prods)),GREEN,18)
    d.text(600,250,'MULTIPLY PAIRWISE, THEN ADD. THE ENTIRE AI INDUSTRY RUNS ON THIS LINE.',12)
    F['dotproduct']=d

    # --- AI training loop
    d=D(1200,320,'aitrain'); d.text(600,26,'TRAINING A NEURAL NETWORK IS MATRIX MATH ON REPEAT',15)
    _flow(d,70,80,['FORWARD PASS:\nMATMULS','LOSS:\nHOW WRONG?','BACKWARD PASS:\nMORE MATMULS','UPDATE\nWEIGHTS'],w=240,h=80,gap=35,size=12,fills=[LBLUE,PINK,YELLOW,GREEN],both=False)
    d.path('M 1050 120 L 1050 200 L 190 200 L 190 170',arrow=True,sw=2)
    d.text(600,240,'MILLIONS OF TIMES. EVERY ARROW IS A GIANT MATRIX MULTIPLICATION.',12)
    d.text(600,270,'ACCIDENTALLY, THE CHIP BUILT FOR PIXELS IS THE BEST LEARNING MACHINE WE HAVE.',11)
    F['aitrain']=d

    # --- the bargain table
    d=D(1200,360,'bargain'); d.text(600,26,'TWO ANSWERS TO THE SAME QUESTION',15)
    rows=[['','CPU','GPU'],
          ['THE BET','WORK IS UNPREDICTABLE','WORK IS UNIFORM'],
          ['SILICON SPENT ON','PREDICTION, FLOW, CACHES','RAW ARITHMETIC'],
          ['CORES','A FEW, BRILLIANT','THOUSANDS, SIMPLE'],
          ['GREAT AT','BRANCHY, DEPENDENT CODE','SAME MATH, MILLIONS OF DATA'],
          ['TERRIBLE AT','MASSED PARALLEL WORK','`if`-HEAVY LOGIC']]
    d.table(120,60,rows,[260,340,340],44,12)
    d.text(600,340,'REAL SOFTWARE NEEDS EACH AT DIFFERENT MOMENTS - WHICH IS WHY YOU HAVE BOTH.',11)
    F['bargain']=d

    # --- which chip for which problem
    d=D(1200,340,'whichone'); d.text(600,26,'KNOWING WHICH BET YOUR PROBLEM MATCHES',15)
    d.box(420,60,360,60,'YOUR PROBLEM',YELLOW,14)
    d.arrow(500,120,320,180); d.arrow(700,120,880,180)
    d.box(130,190,380,80,'LOTS OF BRANCHES,\nDEPENDENCIES, SURPRISES?',LBLUE,12)
    d.box(690,190,380,80,'SAME OPERATION, MILLIONS\nOF INDEPENDENT ITEMS?',GREEN,12)
    d.text(320,310,'-> CPU',14); d.text(880,310,'-> GPU',14)
    F['whichone']=d

    # --- masked lanes closeup
    d=D(1200,300,'maskoff'); d.text(600,26,'MASKING: THE LANES THAT SIT OUT',15)
    lanes(d,120,80,32,34,44,lambda i:((GREEN if i%2==0 else GREY),('A' if i%2==0 else '')),11)
    d.text(600,150,'CYCLE 1: EVEN LANES RUN BRANCH A, ODD LANES IDLE',11)
    lanes(d,120,190,32,34,44,lambda i:((BLUE if i%2==1 else GREY),('B' if i%2==1 else '')),11)
    d.text(600,260,'CYCLE 2: ODD LANES RUN BRANCH B. TOTAL TIME: BOTH BRANCHES.',11)
    F['maskoff']=d

    # --- same math every pixel
    d=D(1200,340,'samemath'); d.text(600,26,'THE SAME INSTRUCTION, A STADIUM OF DATA',15)
    for r in range(4):
        for c in range(10):
            d.box(100+c*100,60+r*60,92,48,'DOT(N, L)',[LBLUE,YELLOW,LPINK,LGREEN][(r+c)%4],10)
    d.text(600,320,'NO PIXEL WAITS ON ANOTHER. NO PREDICTION NEEDED. ALL SILICON GOES TO MATH.',11)
    F['samemath']=d

    # --- your computer has both
    d=D(1200,360,'bothchips'); d.text(600,26,'WHY YOUR COMPUTER HAS BOTH',15)
    d.box(80,80,300,180,'CPU\n\nOS, APPS, LOGIC,\nBRANCHES, SURPRISES',LBLUE,13)
    d.box(820,80,300,180,'GPU\n\nPIXELS, VECTORS,\nMATRICES, LEARNING',YELLOW,13)
    d.arrow(380,170,820,170,both=True,sw=2)
    d.text(600,150,'PCIE',11)
    d.text(600,200,'EACH DOES WHAT\nTHE OTHER CAN\'T',12)
    d.text(600,320,'THE TRICK IS KNOWING WHICH BET YOUR PROBLEM MATCHES.',12)
    F['bothchips']=d

    return F


def figs():
    F=figs_a(); F.update(figs_b()); return F

def figs_b():
    F={}
    d=D(1200,380,'fetchcycle'); d.text(600,26,'THE CPU LIFE-CYCLE: FETCH, DECODE, EXECUTE, REPEAT',15)
    labs=['FETCH\nREAD THE INSTRUCTION\nAT THE PROGRAM COUNTER','DECODE\nWORK OUT WHAT IT MEANS','EXECUTE\nALU DOES THE OPERATION','WRITE BACK\nSTORE THE RESULT']
    for i,l in enumerate(labs): d.box(80+i*270,110,230,110,l,[LBLUE,LCYAN,YELLOW,LGREEN][i],11)
    for i in range(3): d.arrow(314+i*270,165,346+i*270-0,165,sw=2)
    d.path('M1110,230 C1110,320 90,320 90,230',sw=2,arrow=True); d.text(600,300,'PC + 1, NEXT INSTRUCTION',12)
    d.text(600,358,'BILLIONS OF TIMES A SECOND, ONE CORE.',11)
    F['fetchcycle']=d
    d=D(1200,420,'pipetime'); d.text(600,26,'PIPELINING: OVERLAP THE STAGES OF DIFFERENT INSTRUCTIONS',15)
    st=['F','D','E','W']
    d.text(90,100,'NO PIPELINE',12,'end')
    for i in range(3):
        for k in range(4): d.box(110+(i*4+k)*60,80,56,40,st[k],[LBLUE,LCYAN,YELLOW,LGREEN][k],12)
    d.text(90,230,'PIPELINED',12,'end')
    for i in range(3):
        for k in range(4): d.box(110+(i+k)*60,160+i*45,56,40,st[k],[LBLUE,LCYAN,YELLOW,LGREEN][k],12)
    d.text(870,110,'3 INSTRUCTIONS: 12 CYCLES',12,'start'); d.text(600,360,'PIPELINED: 6 CYCLES FOR THE SAME THREE. ONE FINISHES PER CYCLE ONCE THE PIPE IS FULL.',12)
    d.text(600,395,'A BRANCH THE CPU GUESSED WRONG EMPTIES THE PIPE.',11)
    F['pipetime']=d
    d=D(1200,420,'corescmp'); d.text(600,26,'A FEW BIG CORES vs THOUSANDS OF SMALL ONES',15)
    d.text(300,70,'CPU: 8 CORES',13); d.text(900,70,'GPU: THOUSANDS OF ALUs',13)
    for i in range(8):
        r,c=divmod(i,4); d.box(130+c*85,100+r*110,75,100,'CORE',LBLUE,10)
    d.rect(130,330,330,30,YELLOW,BLACK,1); d.text(295,345,'BIG CACHE + CONTROL LOGIC',10)
    for r in range(18):
        for c in range(32): d.rect(640+c*10,100+r*11,8,9,LPINK,BLACK,0.5)
    d.text(800,320,'EACH ALU IS TINY. MOST SILICON GOES TO MATHS, NOT CONTROL.',11)
    d.text(600,400,'CPU: FAST ON ONE THING. GPU: SLOWER ON ONE THING, FAR MORE THINGS AT ONCE.',11)
    F['corescmp']=d
    d=D(1200,400,'warp'); d.text(600,26,'A WARP: 32 THREADS, ONE INSTRUCTION AT A TIME',15)
    for i in range(32):
        r,c=divmod(i,16); d.box(160+c*50,80+r*70,46,52,'T%d'%i,[LBLUE,LCYAN][r],10)
    d.text(600,235,'ONE PROGRAM COUNTER SHARED BY ALL 32',13)
    d.box(380,260,440,50,'ADD r1, r2, r3  (EVERY THREAD, AT ONCE)',YELLOW,12)
    d.text(600,350,'EACH THREAD HAS ITS OWN DATA (ITS OWN PIXEL) BUT THEY MARCH IN LOCKSTEP.',11)
    F['warp']=d
    return F
