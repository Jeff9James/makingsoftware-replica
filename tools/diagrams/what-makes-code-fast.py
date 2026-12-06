from dg import *
from dg import _flow
import math, numpy as np

def figs_a():
    F={}
    # --- lookup table
    d=D(1200,420,'lookup'); d.text(600,26,'THE LOOKUP TABLE: COMPUTE ONCE, READ FOREVER',15)
    d.box(80,120,200,70,'ANGLE\n0.523 rad',YELLOW,12)
    d.arrow(280,155,380,155,sw=2)
    rows=[['INDEX','SIN()'],['522','0.4998'],['523','0.5000'],['524','0.5002']]
    d.table(400,80,rows,[140,160],48,13)
    d.arrow(720,155,800,155,sw=2)
    d.box(820,120,180,70,'0.5000\nNO MATH DONE',GREEN,13)
    d.text(600,300,'A MILLION SINE CALLS BECOME A MILLION MEMORY READS.',12)
    d.text(600,332,'DOOM (1993) RAN FAST ON A 66MHz CPU LARGELY BECAUSE OF TABLES LIKE THIS.',11)
    d.text(600,378,'SPEND MEMORY, SAVE TIME.',13)
    F['lookup']=d

    # --- cache bet
    d=D(1200,300,'cachebet'); d.text(600,26,'EVERY CACHE IS THE SAME BET',15)
    _flow(d,110,80,['USED\nRECENTLY','PROBABLY NEEDED\nAGAIN SOON','KEEP IT\nCLOSE BY'],w=260,h=80,gap=60,size=13,fills=[LBLUE,YELLOW,GREEN])
    d.text(600,220,'YOUR BROWSER WITH THIS SITE\'S FONTS. YOUR CPU WITH LAST WEEK\'S DATA.',12)
    d.text(600,250,'THE BET PAYS OFF BECAUSE PROGRAMS, LIKE PEOPLE, ARE CREATURES OF HABIT.',11)
    F['cachebet']=d

    # --- locality
    d=D(1200,360,'locality'); d.text(600,26,'LOCALITY OF REFERENCE: PROGRAMS PACE THE SAME PATCH OF MEMORY',15)
    rng=np.random.default_rng(5)
    heat=np.zeros((8,16)); heat[2:5,5:11]=rng.uniform(0.6,1.0,(3,6)); heat+=rng.uniform(0,0.12,(8,16))
    for r in range(8):
        for c in range(16):
            v=min(1,heat[r,c]); d.rect(180+c*50,60+r*34,50,34,lerp_hex('#FFFFFF','#FF9A9A',v),'#999',0.5)
    d.text(600,330,'TOUCH ONE BYTE AND THE NEXT READ IS PROBABLY NEXT DOOR - SO HARDWARE FETCHES WHOLE NEIGHBORHOODS.',11)
    F['locality']=d

    # --- recompute
    d=D(1200,320,'recompute'); d.text(600,26,'THE REAL QUESTION: WHAT AM I RECOMPUTING?',15)
    d.box(80,80,420,150,'EVERY FRAME:\n  READ EVERY PIXEL\n  RECOMPUTE EVERY SHADOW\n  REBUILD THE SAME LIST',WHITE,12)
    d.text(290,270,'SLOW: FINDS THE ANSWER AGAIN AND AGAIN',10)
    d.box(680,80,420,150,'FIRST FRAME:\n  COMPUTE ONCE, WRITE IT DOWN\nEVERY FRAME AFTER:\n  READ THE ANSWER',GREEN,12)
    d.text(890,270,'FAST: MEMORISES THE ANSWER',10)
    d.arrow(500,155,680,155,sw=2)
    d.text(600,310,'MEMORISING IS USUALLY CHEAPER THAN FINDING.',11)
    F['recompute']=d

    # --- constants crossover
    d=D(1200,400,'constants'); d.text(600,26,'BIG O IGNORES CONSTANTS - SO "WORSE" CAN WIN FOR AGES',15)
    d.axes(150,70,880,240,'INPUT SIZE N','STEPS')
    d.plot(150,70,880,240,lambda t:50*t,0,120,0,3000,stroke='#2244CC',sw=2.5)
    d.plot(150,70,880,240,lambda t:t*t,0,120,0,3000,stroke='#CC3333',sw=2.5)
    d.text(700,150,'O(N) x 50 OPS',12,'start',fill='#2244CC')
    d.text(880,320,'O(N^2) x 1 OP',12,'start',fill='#CC3333')
    d.text(600,370,'UNTIL N=50, THE QUADRATIC WINS. YOUR DATA MIGHT NEVER REACH THE CROSSOVER.',11)
    F['constants']=d

    # --- real libraries switch
    d=D(1200,400,'switchsort'); d.text(600,26,'REAL SORTING LIBRARIES SWITCH STRATEGIES BY SIZE',15)
    d.axes(150,60,880,220,'LIST SIZE','TIME')
    d.plot(150,60,880,220,lambda t:t*t/25.0,0,100,0,400,stroke='#CC3333',sw=2.5)
    d.plot(150,60,880,220,lambda t:60*math.log2(t+2),0,100,0,400,stroke='#2244CC',sw=2.5)
    d.text(200,250,'SMALL N: QUADRATIC WINS',11,'start',fill='#CC3333')
    d.text(720,150,'BIG N: O(N LOG N) WINS',11,'start',fill='#2244CC')
    d.text(600,368,'PRODUCTION SORTS USE THE SIMPLE ALGORITHM BELOW ~20 ITEMS, THE CLEVER ONE ABOVE.',11)
    F['switchsort']=d

    # --- memory hierarchy
    d=D(1200,400,'memhierarchy'); d.text(600,26,'THE MEMORY HIERARCHY: WHERE YOUR DATA LIVES IS THE REAL SPEED LIMIT',15)
    rows=[['REGISTERS','~1 CYCLE','KB'],['CPU CACHE','~10 CYCLES','MB'],['MAIN MEMORY (RAM)','~300 CYCLES','GB'],['SSD','~100K CYCLES','TB'],['NETWORK','~100M CYCLES','THE WORLD']]
    d.table(140,70,rows,[340,300,200],44,13)
    d.text(600,340,'EACH LEVEL IS ROUGHLY 100X SLOWER THAN THE ONE ABOVE.',12)
    d.text(600,370,'AN O(N) SCAN OVER CACHE-FRIENDLY DATA CAN BEAT O(LOG N) OVER SCATTERED DATA.',11)
    F['memhierarchy']=d

    # --- pinball vs packed
    d=D(1200,380,'pinball'); d.text(600,26,'MEMORY-ACCESS PINBALL VS A CLEAN SCAN',15)
    rng2=np.random.default_rng(9)
    cells=list(range(16)); rng2.shuffle(cells)
    for r in range(2):
        y=70+r*150
        for c in range(16):
            x=100+c*62
            hot = (c in cells[:6]) if r==0 else (c<6)
            d.rect(x,y,62,60,PINK if hot else WHITE,'#999',1)
            if hot: d.text(x+31,y+30,'X',13)
        d.text(100-20,y+30,'SCATTERED' if r==0 else 'PACKED',11,'end')
    d.text(600,350,'SAME SIX READS. ONE TOURS THE WHOLE ADDRESS SPACE, THE OTHER FITS IN ONE CACHE LINE.',11)
    F['pinball']=d

    # --- measure
    d=D(1200,340,'measure'); d.text(600,26,'WHERE YOU THINK THE TIME GOES VS WHERE IT GOES',15)
    d.bars(150,70,380,180,[40,35,25],fill=LBLUE,labels=['PARSING','RENDER','NETWORK'],size=11)
    d.text(340,290,'YOUR GUESS',12)
    d.bars(660,70,380,180,[5,10,85],fill=PINK,labels=['PARSING','RENDER','NETWORK'],size=11)
    d.text(850,290,'THE PROFILER\'S ANSWER',12)
    d.text(600,330,'THE MODEL SAYS ONE THING, THE SILICON DOES ANOTHER. THE ONLY WAY TO KNOW IS TO MEASURE.',11)
    F['measure']=d

    # --- amdahl bar
    d=D(1200,340,'amdahl'); d.text(600,26,'AMDAHL\'S LAW: MAKE 90% INSTANT, AND YOU GET... 10X',15)
    d.rect(150,80,900,60,LBLUE,BLACK,1); d.text(600,110,'BEFORE: 100 UNITS OF TIME',12)
    d.rect(150,180,90,60,GREY,BLACK,1); d.text(195,210,'10',12)
    d.rect(240,180,0,60,GREY,BLACK,1)
    d.text(700,210,'AFTER: THE 90% IS FREE - THE 10% IS THE WHOLE PROGRAM',12,'start')
    d.text(600,290,'THE SPEEDUP FROM IMPROVING A PART IS CAPPED BY THAT PART\'S SHARE.',12)
    F['amdahl']=d

    # --- amdahl curve
    d=D(1200,400,'amdahlcurve'); d.text(600,26,'THROWING MORE CORES AT IT: DIMINISHING RETURNS',15)
    d.axes(150,60,880,240,'CORES','SPEEDUP')
    for frac,col in [(0.5,'#CC3333'),(0.75,'#CC9933'),(0.9,'#2244CC'),(0.95,'#22AA55')]:
        d.plot(150,60,880,240,lambda t,p=frac:1/((1-p)+p/(t+1)),0,63,0,20,stroke=col,sw=2)
        d.text(1035,60+240-240*(1/((1-frac)+frac/64))/20-8,'%d%% PARALLEL'%round(frac*100),10,'start',fill=col)
    d.text(600,340,'THE SERIAL PART EVENTUALLY BECOMES THE WHOLE STORY.',12)
    d.text(600,368,'AT 95% PARALLEL, INFINITE CORES BUY YOU 20X. THAT\'S THE CEILING.',11)
    F['amdahlcurve']=d

    # --- serial part
    d=D(1200,340,'serialpart'); d.text(600,26,'AS CORES MULTIPLY, THE SERIAL PART IS ALL THAT\'S LEFT',15)
    for i,n in enumerate([1,2,4,16]):
        x=150+i*240
        par=90/n
        d.rect(x,80,180,par*1.6,LBLUE,BLACK,1)
        d.rect(x,80+par*1.6,180,10*1.6,PINK,BLACK,1)
        d.text(x+90,80+par*1.6+40,'%d CORE%s'%(n,'' if n==1 else 'S'),11)
        d.text(x+90,80+par*1.6+62,'%.1fX'%(100/(90/n+10)),11)
    d.text(600,320,'BLUE: PARALLEL WORK SHRINKS. PINK: SERIAL WORK NEVER DOES.',11)
    F['serialpart']=d

    # --- optimize the wrong thing
    d=D(1200,320,'optwrong'); d.text(600,26,'OPTIMISING THE FUN THING INSTEAD OF THE SLOW THING',15)
    d.rect(150,80,900,70,GREY,BLACK,1)
    d.rect(150,80,810,70,LBLUE,BLACK,1); d.text(555,115,'THE BORING FUNCTION: 90% OF RUNTIME',13)
    d.rect(960,80,90,70,YELLOW,BLACK,1); d.text(1005,115,'FUN\n10%',10)
    d.text(600,200,'A WEEK MAKING THE FUN 10% TWICE AS FAST BUYS YOU 5%.',12)
    d.text(600,240,'AN HOUR PROFILING TELLS YOU WHICH 90% TO TOUCH.',12)
    F['optwrong']=d

    # --- growth chart all curves
    d=D(1200,420,'growthchart'); d.text(600,26,'THE WHOLE ZOO ON ONE CHART (LOG SCALE)',15)
    d.axes(150,60,880,260,'N','STEPS (LOG)')
    curves=[(lambda t:np.ones_like(t)+1,'O(1)','#999'),(lambda t:np.log2(t+2),'O(LOG N)','#22AA55'),(lambda t:t,'O(N)','#2244CC'),(lambda t:t*np.log2(t+2),'O(N LOG N)','#CC9933'),(lambda t:t*t,'O(N^2)','#CC3333')]
    for fn,lab,col in curves:
        d.plot(150,60,880,260,lambda t,f=fn:math.log10(max(1,float(f(t)))),1,1000,0,6,stroke=col,sw=2)
    d.text(1040,300,'O(1)',11,'start',fill='#999')
    d.text(1040,270,'O(LOG N)',11,'start',fill='#22AA55')
    d.text(1040,190,'O(N)',11,'start',fill='#2244CC')
    d.text(1040,150,'O(N LOG N)',11,'start',fill='#CC9933')
    d.text(1040,90,'O(N^2)',11,'start',fill='#CC3333')
    d.text(600,370,'AT N=1000: O(N) IS A THOUSAND STEPS, O(N^2) IS A MILLION.',11)
    F['growthchart']=d

    # --- doubling table
    d=D(1200,360,'doubleinput'); d.text(600,26,'WHAT HAPPENS WHEN YOU DOUBLE THE INPUT?',15)
    rows=[['COMPLEXITY','N = 1,000','N = 2,000','GREW BY'],
          ['O(1)','1 STEP','1 STEP','NOTHING'],
          ['O(LOG N)','10 STEPS','11 STEPS','ONE STEP'],
          ['O(N)','1,000','2,000','2X'],
          ['O(N LOG N)','~10,000','~22,000','A BIT OVER 2X'],
          ['O(N^2)','1,000,000','4,000,000','4X']]
    d.table(120,70,rows,[280,260,260,240],44,13)
    F['doubleinput']=d

    # --- million vs trillion
    d=D(1200,300,'millionvs'); d.text(600,26,'WHY CONSTANTS DIE BUT EXPONENTS KILL',15)
    d.box(100,80,300,110,'N = 1 MILLION\n\n2N + 3 =\n2,000,003',LBLUE,13)
    d.box(700,80,420,110,'N = 1 MILLION\n\nN^2 =\n1,000,000,000,000',PINK,13)
    d.text(600,240,'THE CONSTANT IS A ROUNDING ERROR. THE SQUARE IS A DIFFERENT UNIVERSE.',12)
    F['millionvs']=d

    # --- db index tree
    d=D(1200,380,'dbindex'); d.text(600,26,'DATABASE INDEXES: BINARY SEARCH, GROWN INTO A TREE',15)
    d.box(520,60,160,46,'1 - 1,000,000',LBLUE,11)
    d.box(280,150,160,46,'1 - 500,000',YELLOW,11); d.box(760,150,160,46,'500,001+',YELLOW,11)
    for x in [120,440,680,920]: d.box(x,240,160,46,'...',WHITE,11)
    d.arrow(600,106,360,150); d.arrow(600,106,840,150)
    d.arrow(360,196,200,240); d.arrow(360,196,520,240); d.arrow(840,196,760,240); d.arrow(840,196,1000,240)
    d.text(600,330,'EVERY LEVEL HALVES THE SEARCH SPACE. A MILLION ROWS: ~20 STEPS TO ANY OF THEM.',11)
    F['dbindex']=d

    # --- sort once search many
    d=D(1200,340,'sortonce'); d.text(600,26,'SORT ONCE, SEARCH FOREVER',15)
    d.bars(150,70,400,180,[1000,1000,1000],fill=PINK,labels=['SCAN 1','SCAN 2','SCAN 3'],size=11)
    d.text(350,290,'UNSORTED: EVERY SEARCH IS O(N)',11)
    d.bars(700,70,400,180,[1100,10,10],fill=GREEN,labels=['SORT ONCE','SEARCH 1','SEARCH 2'],size=11)
    d.text(900,290,'SORTED: PAY O(N LOG N) ONCE, THEN ~FREE',11)
    F['sortonce']=d

    # --- recap
    d=D(1200,360,'recap'); d.text(600,26,'SO WHAT MAKES CODE FAST?',15)
    rows=[['RULE','THE IDEA'],
          ['DO LESS WORK','THE FASTEST CODE IS THE CODE THAT NEVER RUNS'],
          ['DON\'T RECOMPUTE','MEMORISE ANSWERS YOU\'LL NEED AGAIN'],
          ['KEEP DATA CLOSE','CACHE-FRIENDLY BEATS CLEVER'],
          ['MEASURE FIRST','YOUR INTUITION ABOUT TIME IS WRONG']]
    d.table(150,70,rows,[360,600],46,13)
    d.text(600,340,'DOING LESS WORK BEATS DOING WORK FASTER.',13)
    F['recap']=d

    return F


def figs():
    F=figs_a(); F.update(figs_b()); return F

def figs_b():
    F={}
    d=D(1200,400,'bsteps'); d.text(600,26,'BINARY SEARCH: 16 SORTED ITEMS, FIND 11 IN AT MOST 4 STEPS',15)
    items=list(range(1,17)); lo,hi=0,15; target=11; y=70
    for step in range(5):
        mid=(lo+hi)//2
        for i,v in enumerate(items):
            f=WHITE if i<lo or i>hi else (YELLOW if i==mid else LBLUE)
            d.box(120+i*58,y,56,36,str(v),f if lo<=i<=hi else GREY,12)
        d.text(90,y+18,'STEP %d'%(step+1),11,'end')
        if items[mid]==target: d.text(1070,y+18,'FOUND',13); break
        if items[mid]<target: lo=mid+1
        else: hi=mid-1
        y+=62
    d.text(600,385,'EVERY STEP THROWS AWAY HALF OF WHAT IS LEFT. DOUBLING THE LIST ADDS ONE STEP.',11)
    F['bsteps']=d
    d=D(1200,480,'mergetree'); d.text(600,26,'MERGE SORT: SPLIT ALL THE WAY DOWN, THEN MERGE BACK UP',15)
    levels=[[ '5 2 8 1 9 3 7 4' ],['5 2 8 1','9 3 7 4'],['5 2','8 1','9 3','7 4'],['5','2','8','1','9','3','7','4']]
    for r,lv in enumerate(levels):
        n=len(lv); w=1000/n
        for i,t in enumerate(lv): d.box(100+i*w+4,60+r*55,w-8,40,t,LBLUE,12)
    d.text(600,282,'v  SPLIT: log n LEVELS      ^  MERGE: n WORK PER LEVEL',11)
    up=[['2 5','1 8','3 9','4 7'],['1 2 5 8','3 4 7 9'],['1 2 3 4 5 7 8 9']]
    for r,lv in enumerate(up):
        n=len(lv); w=1000/n
        for i,t in enumerate(lv): d.box(100+i*w+4,290+r*0+ (2-r)*0 + r*0,0,0) if False else None
    y0=305
    for r,lv in enumerate(up):
        n=len(lv); w=1000/n
        for i,t in enumerate(lv): d.box(100+i*w+4,y0+r*40-0,w-8,34,t,LGREEN,12)
    d.text(600,455,'log n LEVELS x n WORK PER LEVEL = n log n',12)
    F['mergetree']=d
    d=D(1200,380,'birthday'); d.text(600,26,'EVERY NEW PERSON COMPARES WITH EVERYONE ALREADY THERE',15)
    import math
    for k,n in enumerate([2,3,4,5,6]):
        cx=130+k*220; cy=170
        pts=[(cx+55*math.cos(2*math.pi*i/n-math.pi/2),cy+55*math.sin(2*math.pi*i/n-math.pi/2)) for i in range(n)]
        for i in range(n):
            for j in range(i+1,n): d.line(pts[i][0],pts[i][1],pts[j][0],pts[j][1],stroke='#2d5bd8')
        for x,y in pts: d.circle(x,y,7,YELLOW,BLACK,2)
        d.text(cx,265,'%d PEOPLE\n%d COMPARISONS'%(n,n*(n-1)//2),12)
    d.text(600,330,'n(n-1)/2 PAIRS: 23 PEOPLE = 253 PAIRS. 100 PEOPLE = 4,950. THAT IS O(n^2).',12)
    F['birthday']=d
    d=D(1200,380,'hashlookup'); d.text(600,26,'O(1): A HASH TABLE JUMPS STRAIGHT TO THE SLOT',15)
    d.box(80,120,160,60,'KEY: "ana"',LBLUE,13); d.box(330,120,180,60,'hash("ana") = 5',YELLOW,13)
    d.arrow(240,150,326,150,sw=2)
    for i in range(8):
        d.box(620+i*60,130,56,40,'' if i!=5 else 'ana: 42',LPINK if i==5 else WHITE,10); d.text(648+i*60,190,str(i),11)
    d.arrow(510,150,616+5*60,150-5,sw=2) if False else d.arrow(510,150,616,150,sw=0)
    d.arrow(790,260,790+0,175,sw=0) if False else None
    d.line(590+5*60+30,260,590+5*60+30,176,arrow=True,sw=2); d.text(590+5*60+30,285,'ONE JUMP',12)
    d.text(600,350,'THE SAME ONE STEP FOR 10 ITEMS OR 10 MILLION. (COLLISIONS ADD A LITTLE WORK.)',11)
    F['hashlookup']=d
    return F
