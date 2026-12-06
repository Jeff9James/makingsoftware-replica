from dg import *
import math as m
def node(d,x,y,t='',fill=WHITE,r=22,size=11):
    d.circle(x,y,r,fill); 
    if t: d.text(x,y+4,t,size)
def figs():
    F={}
    # 1 digit grid
    d=D(1200,460); d.title('A HANDWRITTEN DIGIT IS 784 NUMBERS')
    art=['.......','..###..','.#...#.','....#..','...#...','..#....','.#####.']
    d.pix(100,70,[r for r in art],40,{'#':'#222','.':WHITE})
    d.text(240,375,'7 x 7 SHOWN. THE REAL THING IS 28 x 28.',12)
    d.arrow(420,200,520,200)
    vals=['0.00','0.00','0.91','0.98','0.87','0.00','...']
    for i,v in enumerate(vals): d.box(560,60+i*45,150,38,v,GREY if v!='...' else WHITE,13)
    d.text(740,200,'784 BRIGHTNESSES\nBETWEEN 0 AND 1',13,'start')
    d.text(600,430,'THE JOB: TURN THESE NUMBERS INTO "7"',13)
    F['digit']=d
    # 2 rules fail
    d=D(1200,400); d.title('WHY HAND-WRITTEN RULES FAIL')
    rows=[['DIGIT','THE RULE','THE EXCEPTION'],['1','A VERTICAL LINE','FLAG ON TOP, BASE AT THE BOTTOM, SLANTED'],['7','A BAR AND A DIAGONAL','SOME 1s HAVE BOTH'],['9','A LOOP WITH A TAIL','SO DOES A SLOPPY 4']]
    d.table(70,70,rows,[160,360,520],68,13,fills=lambda r,c:PINK if c==2 and r>0 else WHITE)
    d.text(600,370,'EVERY RULE YOU WRITE HAS EXCEPTIONS, AND THE EXCEPTIONS HAVE EXCEPTIONS',12)
    F['rules']=d
    # 3 learning from examples
    d=D(1200,380); d.title('INSTEAD OF WRITING RULES, SHOW EXAMPLES')
    d.flow(40,120,['LABELLED\nEXAMPLES','LEARNING\nPROCEDURE','TRAINED\nNETWORK'],260,90,80,[LBLUE,YELLOW,LGREEN],13)
    d.text(600,270,'THE RULES END UP AS NUMBERS IN THE NETWORK. NOBODY WRITES THEM.',12)
    F['learn']=d
    # 4 real neuron vs artificial
    d=D(1200,420); d.title('A NEURON, REAL AND ARTIFICIAL')
    d.text(300,60,'REAL',13); d.text(900,60,'ARTIFICIAL',13)
    node(d,300,200,'',LPINK,50)
    for i in range(4): d.arrow(60,100+i*60,252,170+i*20)
    d.arrow(352,200,470,200); d.text(300,290,'SIGNALS IN, FIRES IF STRONG ENOUGH',11)
    for i,l in enumerate(['x1','x2','x3']): node(d,720,110+i*90,l,LBLUE,24,12); d.arrow(746,110+i*90,850,200)
    node(d,880,200,'SUM',YELLOW,32,11); d.arrow(914,200,1030,200); d.text(1080,205,'OUTPUT',12)
    d.text(900,330,'NUMBERS IN, ONE NUMBER OUT',11)
    F['neuronbio']=d
    # 5 neuron anatomy
    d=D(1200,500); d.title('THE ARTIFICIAL NEURON')
    for i,(x,w) in enumerate([('x1','w1 = +2.0'),('x2','w2 = -1.0'),('x3','w3 = +0.1')]):
        y=100+i*120; d.box(80,y-25,80,50,x,LBLUE,14); d.arrow(165,y,470,215+0*i,dash=None); d.text(320,y+ (i-1)*-40+(-12 if i==0 else 22 if i==2 else -14),w,12)
    d.circle(540,215,70,YELLOW); d.text(540,205,'SUM + b',14); d.text(540,228,'THEN f()',12)
    d.arrow(615,215,780,215); d.box(790,185,200,60,'OUTPUT',LGREEN,14)
    d.text(600,420,'output = f( w1*x1 + w2*x2 + w3*x3 + b )',14)
    d.text(600,455,'WEIGHTS SAY HOW MUCH EACH INPUT MATTERS. THE BIAS IS A BUILT-IN LEAN.',12)
    F['neuron']=d
    # 6 weight meaning
    d=D(1200,380); d.title('WHAT A WEIGHT MEANS')
    rows=[('LARGE POSITIVE','THIS INPUT PUSHES ME TO FIRE',GREEN),('NEGATIVE','THIS INPUT HOLDS ME BACK',PINK),('NEAR ZERO','I MOSTLY IGNORE THIS INPUT',GREY)]
    for i,(a,b,c) in enumerate(rows): d.box(150,80+i*85,300,65,a,c,14); d.box(470,80+i*85,580,65,b,WHITE,13)
    F['weights']=d
    # 7 step function
    d=D(1200,420); d.title('THE PERCEPTRON\'S STEP ACTIVATION')
    d.axes(250,70,700,260,'WEIGHTED SUM','OUTPUT')
    d.line(250,330,600,330,sw=4,stroke='#2244ff'); d.line(600,330,600,100,sw=4,stroke='#2244ff'); d.line(600,100,950,100,sw=4,stroke='#2244ff')
    d.text(235,105,'1',12,'end'); d.text(235,335,'0',12,'end'); 
    d.text(600,415,'McCULLOCH + PITTS 1943. ROSENBLATT BUILT ONE IN HARDWARE IN 1958.',12)
    F['step']=d
    # 8 line through input space
    d=D(1200,500); d.title('ONE NEURON DRAWS ONE LINE')
    d.axes(150,60,500,360,'INPUT 1','INPUT 2')
    d.line(150,350,560,80,sw=3,stroke='#2244ff')
    import random; random.seed(3)
    for i in range(10):
        x=190+random.random()*200; y=120+random.random()*100; 
        if y<350-(x-150)*270/410-10: d.circle(x,y,8,LGREEN)
    for i in range(10):
        x=300+random.random()*300; y=250+random.random()*140
        if y>350-(x-150)*270/410+10: d.circle(x,y,8,PINK)
    d.text(260,100,'FIRES',12); d.text(540,380,'QUIET',12)
    d.text(820,200,'EVERYTHING ON ONE\nSIDE: HIGH OUTPUT.\nEVERYTHING ON THE\nOTHER: LOW.',13,'start')
    d.text(820,330,'WEIGHTS TILT THE LINE.\nTHE BIAS SLIDES IT.',13,'start')
    F['line']=d
    # 9 AND gate
    d=D(1200,460); d.title('A NEURON AS AN AND GATE')
    d.axes(120,70,380,300,'x1','x2')
    pts=[(0,0,0),(1,0,0),(0,1,0),(1,1,1)]
    for a,b,o in pts:
        d.circle(170+a*260,340-b*240,16,GREEN if o else PINK); d.text(170+a*260,345-b*240,str(o),12)
    d.line(190,190,470,300,sw=3,stroke='#2244ff') if False else d.line(160,160,420,320,sw=3,stroke='#2244ff')
    d.table(640,80,[['x1','x2','AND'],['0','0','0'],['0','1','0'],['1','0','0'],['1','1','1']],[100,100,120],50,14)
    d.text(800,360,'w1 = 1, w2 = 1, b = -1.5\nFIRES ONLY IF x1 + x2 > 1.5',12)
    F['and']=d
    # 10 XOR impossible
    d=D(1200,460); d.title('XOR: NO SINGLE LINE WORKS')
    d.axes(120,70,380,300,'x1','x2')
    for a,b,o in [(0,0,0),(1,0,1),(0,1,1),(1,1,0)]:
        d.circle(170+a*260,340-b*240,16,GREEN if o else PINK); d.text(170+a*260,345-b*240,str(o),12)
    for (x1,y1,x2,y2) in [(140,350,480,90),(140,200,480,200),(300,60,300,380)]: d.line(x1,y1,x2,y2,dash='5 4',stroke='#d33')
    d.table(640,80,[['x1','x2','XOR'],['0','0','0'],['0','1','1'],['1','0','1'],['1','1','0']],[100,100,120],50,14)
    d.text(800,360,'THE TWO 1s ARE ON OPPOSITE CORNERS.\nEVERY LINE SPLITS THEM WRONG.',12)
    F['xor']=d
    # 11 MLP
    d=D(1200,540); d.title('A MULTI-LAYER PERCEPTRON')
    L=[3,4,4,2]; xs=[200,460,720,980]; names=['INPUT','HIDDEN','HIDDEN','OUTPUT']
    pos=[]
    for li,(n,x) in enumerate(zip(L,xs)):
        col=[]
        for i in range(n):
            y=270+(i-(n-1)/2)*80; col.append((x,y))
        pos.append(col); d.text(x,60,names[li],12)
    for a,b in zip(pos,pos[1:]):
        for p in a:
            for q in b: d.line(p[0]+22,p[1],q[0]-22,q[1],stroke='#bbb')
    for li,col in enumerate(pos):
        for p in col: node(d,p[0],p[1],'',[LBLUE,YELLOW,YELLOW,LGREEN][li],22)
    d.text(600,490,'EVERY NEURON CONNECTS TO EVERY NEURON IN THE NEXT LAYER. EVERY CONNECTION HAS ITS OWN WEIGHT.',11)
    F['mlp']=d
    # 12 XOR solved by two lines
    d=D(1200,500); d.title('TWO LAYERS SOLVE XOR')
    d.axes(100,70,400,320,'x1','x2')
    for a,b,o in [(0,0,0),(1,0,1),(0,1,1),(1,1,0)]:
        d.circle(150+a*280,360-b*250,16,GREEN if o else PINK); d.text(150+a*280,365-b*250,str(o),12)
    d.line(120,280,420,100,sw=3,stroke='#2244ff'); d.line(180,380,480,200,sw=3,stroke='#2244ff')
    d.text(250,150,'LINE 1',11); d.text(380,300,'LINE 2',11)
    d.box(640,120,500,60,'LAYER 1: DRAW TWO LINES',LBLUE,13); d.arrow(890,185,890,225); d.box(640,230,500,60,'LAYER 2: "FIRE IF BETWEEN THEM"',LGREEN,13)
    d.text(890,340,'THE COMBINATION DRAWS A BAND,\nNOT A LINE',12)
    F['xor2']=d
    # 13 universal approximation
    d=D(1200,460); d.title('MORE NEURONS, BETTER CURVE FIT')
    for k,(n,y0) in enumerate([(2,0),(4,0),(10,0)]):
        x0=60+k*380; d.axes(x0,80,300,220,'','')
        d.plot(x0,80,300,220,lambda t:m.sin(t*3)*0.4+0.5,0,2,0,1,stroke='#bbb',sw=2)
        pts=[]
        steps=[2,5,14][k]
        for i in range(steps):
            a=i/steps; b=(i+1)/steps; v=m.sin((a+b)/2*2*3)*0.4+0.5
            pts+= [(x0+300*a,80+220-v*220),(x0+300*b,80+220-v*220)]
        d.poly(pts,stroke='#2244ff',sw=2,close=False)
        d.text(x0+150,340,'%d STEPS'%steps,12)
    d.text(600,400,'IN PRINCIPLE A BIG ENOUGH NETWORK CAN APPROXIMATE ANY FUNCTION.',13)
    d.text(600,430,'THE THEOREM DOES NOT SAY HOW MANY NEURONS, OR HOW TO FIND THE WEIGHTS.',12)
    F['universal']=d
    # 14 linear collapse
    d=D(1200,400); d.title('WITHOUT ACTIVATIONS, LAYERS COLLAPSE')
    d.box(100,90,300,60,'LAYER 1: 3x + 1',LBLUE,14); d.arrow(410,120,500,120); d.box(510,90,300,60,'LAYER 2: 2y - 4',LBLUE,14); d.arrow(820,120,910,120); d.box(920,90,220,60,'6x - 2',YELLOW,15)
    d.text(600,230,'A WEIGHTED SUM OF WEIGHTED SUMS IS JUST ANOTHER WEIGHTED SUM.',13)
    d.text(600,270,'DEPTH BUYS NOTHING UNLESS EACH NEURON BENDS THE SIGNAL.',13)
    F['collapse']=d
    # 15 three activations
    d=D(1200,500); d.title('THREE ACTIVATION FUNCTIONS')
    for k,(nm,fn,y0,y1,x0,x1) in enumerate([('STEP',lambda t:1 if t>0 else 0,-0.1,1.2,-6,6),('SIGMOID',lambda t:1/(1+m.exp(-t)),-0.1,1.2,-6,6),('RELU',lambda t:max(0,t),-0.5,6.5,-6,6)]):
        x=60+k*390
        d.axes(x,90,330,260,'','')
        d.plot(x,90,330,260,fn,x0,x1,y0,y1,n=300,stroke='#2244ff',sw=3)
        d.text(x+165,60,nm,14)
    d.text(225,390,'JUMPS. NO USEFUL SLOPE.',11); d.text(615,390,'SMOOTH, BUT FLAT AT THE ENDS',11); d.text(1005,390,'SLOPE 1 FOR ANY POSITIVE INPUT',11)
    d.text(600,450,'sigmoid(x) = 1 / (1 + e^-x)        relu(x) = max(0, x)',13)
    F['acts']=d
    # 16 vanishing gradient
    d=D(1200,420); d.title('VANISHING GRADIENTS')
    d.axes(120,70,500,260,'INPUT','')
    d.plot(120,70,500,260,lambda t:1/(1+m.exp(-t)),-8,8,-0.1,1.1,n=300,stroke='#2244ff',sw=3)
    d.rect(120,70,90,260,'none',PINK,1); d.rect(530,70,90,260,'none',PINK,1)
    d.text(165,60,'FLAT',11); d.text(575,60,'FLAT',11)
    d.text(740,150,'IN THE FLAT PARTS THE SLOPE IS\nNEARLY ZERO, SO TRAINING\nBARELY MOVES THE WEIGHTS.',13,'start')
    d.text(740,260,'STACK MANY LAYERS AND THE\nSIGNAL SHRINKS AT EACH ONE.\nRELU (AROUND 2010) FIXED THIS.',13,'start')
    F['vanish']=d
    # 17 digit network
    d=D(1200,540); d.title('A SMALL DIGIT NETWORK: 784 -> 16 -> 16 -> 10')
    cols=[('784\nPIXELS',[0],LBLUE),('16 HIDDEN',[0],YELLOW),('16 HIDDEN',[0],YELLOW),('10 OUTPUTS',[0],LGREEN)]
    xs=[100,420,740,1000]
    for x,(l,_,c) in zip(xs,cols):
        h=300 if 'PIXELS' in l else 200; d.box(x,230-h/2+70,130,h,l,c,13)
    for a,b in zip(xs,xs[1:]): d.arrow(a+135,300,b-5,300)
    d.table(150,420,[['LAYER','WEIGHTS'],['784 x 16','12,544'],['16 x 16','256'],['16 x 10','160'],['+ BIASES (42)','~13,000 TOTAL']],[220,220],0,10) if False else None
    d.text(600,470,'784 x 16 + 16 x 16 + 16 x 10 = 12,960 WEIGHTS, PLUS 42 BIASES: ABOUT 13,000 DIALS',13)
    d.text(600,505,'ALL OF THEM START AS RANDOM NOISE',12)
    F['digitnet']=d
    # 18 feature story
    d=D(1200,420); d.title('THE TIDY STORY (REAL NETWORKS ARE MESSIER)')
    d.flow(40,120,['PIXELS','EDGES AND\nSTROKES','LOOPS AND\nLINES','DIGIT'],230,90,60,[LBLUE,YELLOW,LCYAN,LGREEN],13)
    d.text(600,270,'IN IMAGE NETWORKS SOMETHING LIKE THIS SHOWS UP. IN THIS ONE, NOT NEATLY.',12)
    d.text(600,310,'WHAT IT REALLY IS: A FUNCTION FROM 784 NUMBERS TO 10, WITH 13,000 DIALS.',12)
    F['story']=d
    # 19 softmax
    d=D(1200,500); d.title('SOFTMAX TURNS SCORES INTO PROBABILITIES')
    d.text(300,70,'RAW SCORES',13); d.text(600,70,'e^SCORE',13); d.text(900,70,'PROBABILITY',13)
    for i,(z,e,p) in enumerate([(2.0,7.39,0.66),(1.0,2.72,0.24),(0.1,1.11,0.10)]):
        y=100+i*80
        d.box(220,y,160,56,'%.1f'%z,LBLUE,16); d.arrow(390,y+28,510,y+28); d.box(520,y,160,56,'%.2f'%e,YELLOW,16); d.arrow(690,y+28,810,y+28); d.box(820,y,160,56,'%d%%'%round(p*100),LGREEN,16)
    d.text(600,380,'EXPONENTIATE: ALL POSITIVE, DIFFERENCES EXAGGERATED',12)
    d.text(600,415,'DIVIDE BY THE TOTAL (11.22): NOW THEY ADD UP TO 100%',12)
    F['softmax']=d
    # 20 images vs language
    d=D(1200,420); d.title('LANGUAGE IS NOT AN IMAGE')
    rows=[['','IMAGE','TEXT'],['SIZE','ALWAYS 784 NUMBERS','ANY LENGTH'],['ORDER','NO FIXED READING ORDER','"DOG BIT MAN" != "MAN BIT DOG"'],['CONTEXT','LOCAL PATTERNS','A WORD DEPENDS ON WORDS FAR AWAY']]
    d.table(80,70,rows,[200,400,480],70,13)
    F['imglang']=d
    # 21 RNN
    d=D(1200,440); d.title('A RECURRENT NETWORK READS ONE WORD AT A TIME')
    words=['THE','DOG','BIT','THE','MAN']
    for i,w in enumerate(words):
        x=70+i*220; d.box(x,260,120,50,w,LCYAN,13); d.arrow(x+60,255,x+60,200); d.box(x,140,120,60,'STEP %d'%(i+1),YELLOW,12)
        if i<4: d.arrow(x+125,170,x+215,170); d.text(x+170,150,'MEMORY',9)
    d.text(600,380,'SEQUENTIAL: CANNOT BE PARALLELISED. EARLY WORDS FADE BY THE END.',12)
    F['rnn']=d
    # 22 transformer
    d=D(1200,440); d.title('A TRANSFORMER LOOKS AT ALL THE WORDS AT ONCE')
    words=['THE','DOG','BIT','THE','MAN']
    for i,w in enumerate(words):
        x=140+i*190; d.box(x,300,120,50,w,LCYAN,13); d.arrow(x+60,295,x+60,240)
        d.box(x,180,120,55,'',YELLOW)
    for i in range(5):
        for j in range(5):
            if i<j: d.line(200+i*190,180,200+j*190,180,stroke='#d99',sw=1) if False else None
    d.text(600,150,'EVERY WORD CAN LOOK AT EVERY OTHER WORD (ATTENTION)',13)
    for i,w in enumerate(words): d.text(200+i*190,213,'VECTOR',11)
    d.text(600,400,'PARALLEL ON A GPU. NO MEMORY BOTTLENECK.',12)
    F['transformer']=d
    # 23 four steps
    d=D(1200,380); d.title('INSIDE A TRANSFORMER LANGUAGE MODEL')
    d.flow(25,110,['TOKENISE\nun | believ | able','EMBED\nVECTOR PER TOKEN','TRANSFORM\nATTENTION + SMALL NET\nx DOZENS OF LAYERS','PREDICT\nPROBABILITY FOR\nEVERY NEXT TOKEN'],255,110,45,[LBLUE,LCYAN,YELLOW,LGREEN],11)
    d.text(600,290,'THAT IS THE WHOLE MACHINE. THE REST OF THIS SERIES FILLS IN EACH BOX.',12)
    F['transsteps']=d
    # 24 tokenise
    d=D(1200,340); d.title('TOKENS ARE PIECES OF WORDS')
    toks=['un','believ','able',' ','cat','s']
    x=140
    for t in toks:
        w=max(80,len(t)*30+40); d.box(x,110,w,60,t if t!=' ' else '_',[LBLUE,LCYAN,LGREEN][len(t)%3],16); x+=w+8
    d.text(600,230,'COMMON CHUNKS GET THEIR OWN TOKEN. RARE WORDS ARE BUILT FROM PIECES.',12)
    F['tokens']=d
    # 25 generation loop
    d=D(1200,440); d.title('WRITING A REPLY: PREDICT, PICK, REPEAT')
    d.flow(40,110,['TEXT\nSO FAR','MODEL','NEXT-TOKEN\nPROBABILITIES','PICK ONE'],230,90,60,[LCYAN,YELLOW,LBLUE,LGREEN],12)
    d.line(1010,200,1010,330); d.line(1010,330,150,330); d.line(150,330,150,202,arrow=True)
    d.text(600,370,'APPEND THE TOKEN AND RUN IT AGAIN. A CHAT REPLY IS A FEW HUNDRED LOOPS.',12)
    F['genloop']=d
    # 26 why now
    d=D(1200,420); d.title('WHY NOW? THREE THINGS ARRIVED TOGETHER')
    for i,(a,b,c) in enumerate([('DATA','THE INTERNET.\nIMAGENET: OVER\nA MILLION LABELLED\nPHOTOS',LBLUE),('COMPUTE','GPUS: THOUSANDS\nOF MULTIPLICATIONS\nAT ONCE',LGREEN),('TRICKS','RELU, GOOD INITIAL\nWEIGHTS, DROPOUT,\nNORMALISATION,\nTRANSFORMERS',YELLOW)]):
        x=70+i*370; d.box(x,100,340,200,'',c); d.text(x+170,140,a,16); d.text(x+170,210,b,11)
    d.text(600,360,'THE IDEA WAS READY DECADES BEFORE THE DATA AND THE HARDWARE WERE',12)
    F['whynow']=d
    # 27 timeline
    d=D(1200,380); d.title('A SHORT HISTORY')
    ev=[('1943','PERCEPTRON IDEA'),('1958','HARDWARE PERCEPTRON'),('1986','BACKPROP POPULARISED'),('1997','LSTM'),('2012','IMAGENET BREAKTHROUGH'),('2017','TRANSFORMER')]
    d.line(80,180,1120,180,sw=2)
    for i,(y,n) in enumerate(ev):
        x=120+i*190; d.circle(x,180,9,YELLOW); d.text(x,150,y,13); d.text(x,220,n,10)
    F['timeline']=d
    # 28 training preview
    d=D(1200,420); d.title('THE MISSING PIECE: WHERE DO THE WEIGHTS COME FROM?')
    d.box(80,100,300,80,'RANDOM WEIGHTS\nBILLIONS OF THEM',PINK,13); d.arrow(390,140,470,140); d.box(480,100,300,80,'MEASURE HOW WRONG\n(THE COST)',YELLOW,13); d.arrow(790,140,870,140); d.box(880,100,260,80,'NUDGE EVERY WEIGHT\nDOWNHILL',LGREEN,13)
    d.line(1010,190,1010,280); d.line(1010,280,230,280); d.line(230,280,230,184,arrow=True)
    d.text(600,330,'GRADIENT DESCENT PLUS BACKPROPAGATION: THE NEXT PART',13)
    F['trainpreview']=d
    return F
