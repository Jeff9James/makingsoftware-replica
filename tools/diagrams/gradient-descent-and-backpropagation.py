from dg import *
import math as m
B='#2244ff'
def figs():
    F={}
    # cost for one example
    d=D(1200,480); d.title('COST FOR ONE EXAMPLE: A PICTURE OF A 3')
    d.text(300,70,'NETWORK OUTPUT',13); d.text(600,70,'TARGET',13); d.text(900,70,'(OUT - TARGET)^2',13)
    outs=[0.1,0.0,0.2,0.4,0.0,0.1,0.0,0.3,0.1,0.0]
    for i,o in enumerate(outs):
        y=90+i*32; t=1 if i==3 else 0
        d.box(230,y,60,28,str(i),WHITE,11); d.box(290,y,140,28,'%.1f'%o,LBLUE,12); d.box(540,y,120,28,str(t),LGREEN if t else GREY,12); d.box(840,y,120,28,'%.2f'%((o-t)**2),YELLOW if t else WHITE,12)
    d.text(1050,250,'SUM = %.2f\nTHIS IS THE COST.\nPERFECT = 0.'%sum((o-(1 if i==3 else 0))**2 for i,o in enumerate(outs)),13,'start')
    F['cost1']=d
    # squared error shape
    d=D(1200,420); d.title('WHY SQUARE THE ERROR?')
    d.axes(100,70,500,260,'ERROR','')
    d.plot(100,70,500,260,lambda t:t*t,-3,3,0,9,stroke=B,sw=3)
    d.plot(100,70,500,260,lambda t:abs(t)*3/1.0 if False else 0,-3,3,0,9,stroke=WHITE)
    d.text(850,130,'ALWAYS POSITIVE:\nOVER AND UNDER\nCANNOT CANCEL.',13,'start'); d.text(850,250,'BIG MISTAKES COST\nFAR MORE THAN SMALL.\n2x WRONG = 4x COST',13,'start')
    F['sq']=d
    # average over training set
    d=D(1200,360); d.title('FROM ONE EXAMPLE TO THE WHOLE TRAINING SET')
    d.flow(40,110,['60,000\nIMAGES','COST OF\nEACH ONE','AVERAGE','ONE NUMBER\nFOR THESE WEIGHTS'],230,90,50,[LBLUE,YELLOW,LCYAN,LGREEN],13)
    d.text(600,270,'TRAINING NOW HAS A CLEAR GOAL: MAKE THIS ONE NUMBER SMALL.',13)
    F['avg']=d
    # cross entropy
    d=D(1200,420); d.title('CROSS-ENTROPY: BITS OF SURPRISE')
    d.axes(100,70,500,260,'PROBABILITY GIVEN TO THE RIGHT TOKEN','-log2(p)')
    d.plot(100,70,500,260,lambda p:-m.log2(p),0.03,1,0,5,stroke=B,sw=3)
    d.text(760,140,'p = 1.0: 0 BITS, NOT SURPRISED',13,'start'); d.text(760,200,'p = 0.5: 1 BIT',13,'start'); d.text(760,260,'p = 0.01: 6.6 BITS, VERY SURPRISED',13,'start')
    F['xent']=d
    # 1D landscape
    d=D(1200,420); d.title('THE COST LANDSCAPE WITH ONE WEIGHT')
    d.axes(100,70,800,260,'WEIGHT','COST')
    f=lambda t: 0.5*(t-2.2)**2*0.35+0.4*math_sin(t) if False else (0.15*(t-1.0)**2*(t+2.0)**2/6+0.1*t+0.6)
    d.plot(100,70,800,260,lambda t:0.2*(t*t-1)**2+0.15*t+0.2,-2,2,0,2.2,stroke=B,sw=3)
    d.text(600,230,'A VALLEY',12); d.circle(215,320,8,PINK); d.text(215,345,'LOWEST POINT',11)
    F['land1']=d
    # 2D landscape contours
    d=D(1200,520); d.title('TWO WEIGHTS: COST BECOMES HEIGHT')
    d.raw('')
    for k in range(7,0,-1):
        r=k*30; d.raw('<ellipse cx="400" cy="270" rx="%d" ry="%d" fill="%s" stroke="#000" stroke-width="1" transform="rotate(-20 400 270)"/>'%(r*1.5,r,lerp_hex('#FFFFFF','#8DA2FF',k/7)))
    d.circle(400,270,6,YELLOW); d.text(400,300,'MINIMUM',11)
    d.text(900,170,'CONTOUR LINES, LIKE A\nWALKING MAP. EACH RING\nIS ONE COST LEVEL.',13,'start'); d.text(900,300,'EAST-WEST: WEIGHT 1\nNORTH-SOUTH: WEIGHT 2\nHEIGHT: COST',13,'start')
    F['land2']=d
    # fog hillside
    d=D(1200,420); d.title('DOWNHILL IN THE FOG')
    d.plot(100,70,700,260,lambda t:0.3+0.7*(t)**2*(1-0.2*t),-1.5,2.5,0,4,stroke=B,sw=3) if False else d.plot(100,70,700,260,lambda t:t*t,-2.2,2.2,0,5,stroke=B,sw=3)
    d.circle(240,130,10,PINK); d.arrow(240,145,300,200)
    d.text(900,150,'1. FEEL THE SLOPE\n   UNDER YOUR FEET',13,'start'); d.text(900,220,'2. STEP DOWNHILL',13,'start'); d.text(900,270,'3. REPEAT',13,'start')
    F['fog']=d
    # derivative sign
    d=D(1200,460); d.title('THE SIGN OF THE SLOPE TELLS YOU WHICH WAY')
    for k,(w0,lab) in enumerate([(-1.4,'SLOPE NEGATIVE: INCREASE w'),(1.4,'SLOPE POSITIVE: DECREASE w')]):
        x=60+k*580; d.axes(x,80,500,260,'w','C')
        d.plot(x,80,500,260,lambda t:t*t,-2,2,0,4.2,stroke=B,sw=3)
        px=x+500*(w0+2)/4; py=80+260-260*(w0*w0)/4.2
        d.circle(px,py,8,PINK); s=-2*w0; d.arrow(px,py-22,px+(60 if s<0 else -60),py-22)
        d.line(px-60,py-2*w0*-60/ (500/4)*(260/4.2)*-1*-1 if False else py+(w0*2)*(-60)*(260/4.2)/(500/4)*0+0,px+60,py,stroke=WHITE) if False else None
        d.text(x+250,380,lab,13)
    F['sign']=d
    # worked table
    d=D(1200,460); d.title('ROLLING DOWN C = (w - 3)^2, LEARNING RATE 0.1')
    rows=[['STEP','w','SLOPE 2(w-3)','NEW w']]
    w=0.0
    for i in range(6):
        s=2*(w-3); n=w-0.1*s; rows.append([str(i),'%.2f'%w,'%.2f'%s,'%.2f'%n]); w=n
    d.table(60,70,rows,[100,140,200,140],52,14)
    d.axes(720,90,420,260,'w','C')
    d.plot(720,90,420,260,lambda t:(t-3)**2,0,6,0,9,stroke=B,sw=2)
    w=0.0
    for i in range(7):
        d.circle(720+420*w/6,90+260-260*((w-3)**2)/9,6,YELLOW); w=w-0.1*2*(w-3)
    d.text(930,400,'STEPS SHRINK AS THE SLOPE FLATTENS',12)
    F['worked']=d
    # learning rate
    d=D(1200,460); d.title('THE LEARNING RATE')
    for k,(lr,nm) in enumerate([(0.05,'TOO SMALL: CREEPS'),(0.4,'ABOUT RIGHT'),(1.05,'TOO LARGE: DIVERGES')]):
        x=40+k*390; d.axes(x,80,340,260,'','')
        d.plot(x,80,340,260,lambda t:t*t,-4,4,0,16,stroke=B,sw=2)
        w=-3.6; pts=[]
        for i in range(8 if k!=2 else 4):
            pts.append((x+340*(max(-4,min(4,w))+4)/8,80+260-260*min(1,w*w/16))); w=w-lr*2*w if k!=2 else -w*1.0-0.25*w*0+0
        for p in pts: d.circle(p[0],p[1],5,YELLOW)
        d.poly(pts,stroke='#d33',close=False)
        d.text(x+170,375,nm,13)
    F['lr']=d
    # bounce
    d=D(1200,380); d.title('OVERSHOOTING: BOUNCING ACROSS THE VALLEY')
    d.axes(100,70,600,240,'w','C'); d.plot(100,70,600,240,lambda t:t*t,-4,4,0,16,stroke=B,sw=3)
    w=-2.5; pts=[]
    for i in range(5):
        pts.append((100+600*(w+4)/8,70+240-240*min(1,w*w/16))); w=w-0.9*2*w*1.15
    d.poly(pts,stroke='#d33',close=False); d.text(900,170,'EACH STEP LANDS HIGHER\nON THE OTHER SIDE THAN\nIT STARTED. THE COST\nEXPLODES.',13,'start')
    F['bounce']=d
    # partial derivatives
    d=D(1200,460); d.title('ONE PARTIAL DERIVATIVE PER WEIGHT')
    d.box(80,80,300,300,'',LBLUE)
    for i,l in enumerate(['w1','w2','w3','w4','...']): d.box(120,100+i*55,220,45,l,WHITE,13)
    d.text(230,400,'WEIGHTS',12)
    d.arrow(390,230,520,230); d.text(455,215,'NUDGE ONE,\nHOLD REST',10)
    d.box(530,80,300,300,'',YELLOW)
    for i,l in enumerate(['dC/dw1 = -2.1','dC/dw2 = +0.3','dC/dw3 = +5.7','dC/dw4 = -0.01','...']): d.box(570,100+i*55,220,45,l,WHITE,12)
    d.text(680,400,'THE GRADIENT',12)
    d.text(1000,230,'ONE NUMBER\nFOR EVERY\nWEIGHT',14)
    F['partials']=d
    # gradient arrow on contours
    d=D(1200,500); d.title('THE GRADIENT POINTS UPHILL. WE GO THE OTHER WAY.')
    for k in range(6,0,-1):
        r=k*30; d.raw('<ellipse cx="400" cy="260" rx="%d" ry="%d" fill="%s" stroke="#000" stroke-width="1"/>'%(r*1.4,r,lerp_hex('#FFFFFF','#8DA2FF',k/6)))
    d.circle(560,330,7,PINK)
    d.arrow(560,330,640,380,stroke='#d33',sw=3); d.arrow(560,330,480,280,stroke='#118811',sw=3)
    d.text(700,400,'GRADIENT: STEEPEST UP',12,'start',fill='#d33'); d.text(250,250,'-GRADIENT:\nSTEEPEST DOWN',12,'end',fill='#118811')
    F['gradarrow']=d
    # update rule
    d=D(1200,340); d.title('THE UPDATE RULE')
    d.box(120,100,960,70,'weights_new = weights_old - learning_rate x gradient',YELLOW,20)
    d.text(600,240,'EVERY WEIGHT MOVES BY AN AMOUNT SET BY ITS OWN SLOPE.',13)
    d.text(600,275,'A WEIGHT THAT BARELY MATTERS BARELY MOVES.',13)
    F['update']=d
    # numerical derivative cost
    d=D(1200,420); d.title('WHY NOT JUST TRY EVERY NUDGE?')
    d.table(100,80,[['WEIGHTS','FORWARD PASSES FOR ONE GRADIENT','VS BACKPROP'],['10','10','~3'],['1,000,000','1,000,000','~3'],['1,000,000,000','1,000,000,000','~3']],[240,420,240],62,14,fills=lambda r,c:PINK if c==1 and r>0 else (LGREEN if c==2 and r>0 else WHITE))
    d.text(600,370,'BACKPROP COSTS ABOUT THREE FORWARD PASSES, WHATEVER THE SIZE OF THE NETWORK.',12)
    F['numeric']=d
    # chain rule
    d=D(1200,360); d.title('THE CHAIN RULE')
    d.flow(60,110,['w','a','z','C'],150,80,150,[LBLUE,LCYAN,YELLOW,LGREEN],20)
    for i,l in enumerate(['da/dw','dz/da','dC/dz']): d.text(255+i*300,100,l,13)
    d.text(600,260,'dC/dw = dC/dz x dz/da x da/dw',16)
    d.text(600,300,'THE EFFECTS OF A CHAIN OF NUDGES MULTIPLY.',12)
    F['chain']=d
    # tiny network
    d=D(1200,460); d.title('THE TINIEST NETWORK: TWO NEURONS IN A ROW')
    d.flow(30,160,['x','a1 = sigmoid(w1 x + b1)','a2 = sigmoid(w2 a1 + b2)','C = (a2 - t)^2'],220,80,40,[LBLUE,LCYAN,YELLOW,LGREEN],11)
    d.text(600,300,'dC/dw2 = 2(a2 - t) x sigmoid\'(z2) x a1',15)
    d.text(600,345,'HOW WRONG   x   HOW AWAKE THE NEURON WAS   x   WHAT CAME IN',12)
    F['tiny']=d
    # reuse
    d=D(1200,460); d.title('EARLIER LAYERS REUSE LATER WORK')
    d.box(100,90,460,70,'dC/dw2 = [ dC/da2 x da2/dz2 ] x a1',YELLOW,14)
    d.box(100,210,700,70,'dC/dw1 = [ dC/da2 x da2/dz2 ] x dz2/da1 x da1/dz1 x x',YELLOW,14)
    d.rect(100,90,300,70,'none',PINK,3) if False else None
    d.text(600,340,'THE BRACKETED PART IS THE SAME BOTH TIMES. COMPUTE IT ONCE, KEEP IT, PASS IT BACK.',12)
    F['reuse']=d
    # forward and backward
    d=D(1200,520); d.title('FORWARD PASS, THEN BACKWARD PASS')
    d.flow(50,120,['INPUT','LAYER 1','LAYER 2','OUTPUT','COST'],170,80,60,[LBLUE,LCYAN,LCYAN,YELLOW,LGREEN],13)
    d.text(600,100,'FORWARD: COMPUTE AND KEEP EVERY VALUE',13,fill='#118811')
    for i in range(4): d.arrow(1020-i*240,330,830-i*240,330,stroke='#d33',sw=2)
    d.text(600,380,'BACKWARD: PASS THE ERROR SIGNAL BACK, ONE GRADIENT PER LAYER ON THE WAY',13,fill='#d33')
    d.text(600,440,'FORWARD: ~1 MULTIPLY PER WEIGHT.   BACKWARD: ~2 PER WEIGHT.',12)
    F['fwdback']=d
    # blame
    d=D(1200,480); d.title('BACKPROP AS BLAME')
    L=[3,4,2]; xs=[200,600,1000]
    pos=[[(x,250+(i-(n-1)/2)*90) for i in range(n)] for n,x in zip(L,xs)]
    for a,b in zip(pos,pos[1:]):
        for p in a:
            for q in b: d.line(p[0],p[1],q[0],q[1],stroke='#ccc')
    thick={(0,1):4,(1,0):5,(1,3):2}
    for p in pos[0]+pos[1]+pos[2]: d.circle(p[0],p[1],22,LBLUE)
    d.circle(pos[2][0][0],pos[2][0][1],22,PINK)
    d.line(pos[1][0][0],pos[1][0][1],pos[2][0][0],pos[2][0][1],sw=5,stroke='#d33'); d.line(pos[1][2][0],pos[1][2][1],pos[2][0][0],pos[2][0][1],sw=2,stroke='#d33')
    d.text(1000,415,'WRONG OUTPUT',12,fill='#d33'); d.text(600,440,'THICKER RED = MORE OF THE BLAME FLOWS BACK ALONG THIS WEIGHT',12)
    F['blame']=d
    # matrix
    d=D(1200,420); d.title('A LAYER IS A MATRIX MULTIPLY')
    d.grid(80,100,3,4,48,lambda r,c:LBLUE) if False else None
    d.box(80,100,220,150,'WEIGHT MATRIX\n(4 x 3)',LBLUE,13); d.text(330,175,'x',20); d.box(360,100,120,150,'INPUTS\n(3)',LCYAN,13); d.text(510,175,'+',20); d.box(540,100,100,150,'BIASES\n(4)',WHITE,13); d.arrow(650,175,740,175); d.box(750,100,140,150,'ACTIVATION\nf()',YELLOW,13); d.arrow(900,175,980,175); d.box(990,100,130,150,'OUTPUTS\n(4)',LGREEN,13)
    d.text(600,330,'STACK 1,024 EXAMPLES SIDE BY SIDE AND ONE MULTIPLICATION DOES THEM ALL: A BATCH.',12)
    F['matrix']=d
    # autodiff graph
    d=D(1200,420); d.title('FRAMEWORKS RECORD A GRAPH AS YOU RUN')
    d.flow(40,120,['x * w','+ b','sigmoid','(a - t)^2'],200,70,70,[LBLUE,LBLUE,YELLOW,LGREEN],13)
    d.text(600,250,'FORWARD: EACH OPERATION IS RECORDED',12,fill='#118811'); d.text(600,285,'BACKWARD: WALK THE RECORD IN REVERSE, APPLYING THE CHAIN RULE',12,fill='#d33')
    d.text(600,340,'PYTORCH, JAX: loss.backward() DOES ALL OF IT',12)
    F['autodiff']=d
    # training loop
    d=D(1200,520); d.title('THE TRAINING LOOP')
    steps=[('1 INITIALISE','SMALL RANDOM WEIGHTS'),('2 PICK','A BATCH OF EXAMPLES'),('3 FORWARD','COMPUTE THE COST'),('4 BACKWARD','GRADIENT FOR EVERY WEIGHT'),('5 UPDATE','STEP AGAINST THE GRADIENT')]
    for i,(a,b) in enumerate(steps):
        y=70+i*80; d.box(150,y,300,62,a,[PINK,LBLUE,LCYAN,YELLOW,LGREEN][i],14); d.box(470,y,420,62,b,WHITE,13)
    d.line(930,330,930,110); d.arrow(930,110,895,110) if False else None
    d.text(1030,230,'6 REPEAT\nUNTIL THE\nCOST STOPS\nFALLING',13)
    F['loop']=d
    # symmetry
    d=D(1200,380); d.title('WHY START RANDOM?')
    d.box(80,90,480,200,'',PINK); d.text(320,120,'ALL WEIGHTS EQUAL',14); d.text(320,190,'EVERY NEURON COMPUTES THE SAME THING.\nEVERY NEURON GETS THE SAME GRADIENT.\nTHEY STAY IDENTICAL FOREVER.',12)
    d.box(640,90,480,200,'',LGREEN); d.text(880,120,'RANDOM WEIGHTS',14); d.text(880,190,'NEURONS START DIFFERENT.\nGRADIENTS DIFFER.\nEACH DRIFTS TO A DIFFERENT JOB.',12)
    F['sym']=d
    # cost curve over training
    d=D(1200,420); d.title('WHAT TRAINING LOOKS LIKE')
    d.axes(100,70,700,260,'TRAINING STEPS','COST')
    d.plot(100,70,700,260,lambda t:2.3*math_exp(-t/2.2)+0.15 if False else 2.3*m.exp(-t/1.8)+0.15+0.05*m.sin(t*9),0,10,0,2.6,n=400,stroke=B,sw=2)
    d.text(900,150,'START: GIBBERISH.\nEARLY: BARELY MOVES.\nTHEN: FALLS FAST.\nLATE: SLOW POLISH.',13,'start')
    F['curve']=d
    # SGD
    d=D(1200,460); d.title('FULL BATCH VERSUS MINI-BATCH')
    for k,(nm,j) in enumerate([('TRUE GRADIENT: SMOOTH, SLOW',0),('MINI-BATCH: NOISY, FAST',1)]):
        x=60+k*580; d.axes(x,80,500,260,'','')
        for r in range(5,0,-1): d.raw('<ellipse cx="%d" cy="210" rx="%d" ry="%d" fill="none" stroke="#bbb"/>'%(x+300,r*40,r*25))
        pts=[(x+60,300)]
        import random; random.seed(5+k)
        for i in range(14):
            px,py=pts[-1]; px+=(x+300-px)*0.18+(random.uniform(-25,25) if k else 0); py+=(210-py)*0.18+(random.uniform(-25,25) if k else 0); pts.append((px,py))
        d.poly(pts,stroke='#d33',close=False)
        d.text(x+250,375,nm,13)
    F['sgd']=d
    # momentum
    d=D(1200,420); d.title('MOMENTUM SMOOTHS THE ZIGZAG')
    for k,nm in enumerate(['PLAIN: ZIGZAGS ACROSS A NARROW VALLEY','MOMENTUM: ROLLS ALONG IT']):
        x=60+k*580; d.axes(x,80,500,240,'','')
        for r in range(5,0,-1): d.raw('<ellipse cx="%d" cy="200" rx="%d" ry="%d" fill="none" stroke="#bbb"/>'%(x+300,r*45,r*10))
        if k==0: pts=[(x+70+i*30,200+(60 if i%2 else -60)*(1-i/12)) for i in range(12)]
        else: pts=[(x+70+i*30,200+(20*m.sin(i*1.5))*(1-i/10)) for i in range(12)]
        d.poly(pts,stroke='#d33',close=False); d.text(x+250,355,nm,12)
    F['mom']=d
    # adam
    d=D(1200,380); d.title('ADAPTIVE STEP SIZES (ADAM)')
    d.table(120,80,[['WEIGHT','GRADIENTS SEEN','STEP SIZE'],['A','HUGE, NOISY','SMALLER'],['B','SMALL, CONSISTENT','LARGER']],[200,380,300],62,14)
    d.text(600,310,'EACH WEIGHT GETS ITS OWN LEARNING RATE. ADAMW IS WHAT MOST LLMS USE.',12)
    F['adam']=d
    # warmup schedule
    d=D(1200,420); d.title('A LEARNING RATE SCHEDULE')
    d.axes(100,70,700,260,'TRAINING STEPS','LEARNING RATE')
    d.plot(100,70,700,260,lambda t:t/1.0 if t<1 else 0.5*(1+m.cos(m.pi*(t-1)/9)),0,10,0,1.1,n=400,stroke=B,sw=3)
    d.text(930,150,'WARM-UP: GENTLE\nEARLY STEPS',13,'start'); d.text(930,260,'DECAY: SETTLE INTO\nTHE VALLEY',13,'start')
    F['sched']=d
    # saddle/local min
    d=D(1200,420); d.title('LOCAL MINIMA AND SADDLE POINTS')
    d.axes(80,70,500,260,'1 DIMENSION','COST'); d.plot(80,70,500,260,lambda t:0.2*(t*t-1)**2+0.2*t+0.3,-2,2,0,2.5,stroke=B,sw=3)
    d.circle(190,260,7,PINK); d.text(190,285,'LOCAL DIP',11)
    d.text(840,160,'IN 1 DIMENSION YOU CAN GET\nTRAPPED.',13,'start'); d.text(840,230,'IN BILLIONS OF DIMENSIONS,\nSOME DIRECTION USUALLY\nSTILL GOES DOWN.',13,'start')
    F['local']=d
    # vanishing product
    d=D(1200,420); d.title('MULTIPLY MANY NUMBERS, GET AN EXTREME')
    d.axes(100,70,600,260,'LAYERS','PRODUCT')
    d.plot(100,70,600,260,lambda n:0.5**n,0,10,0,1.05,stroke='#118811',sw=3); d.plot(100,70,600,260,lambda n:min(1.05,1.0+0.0),0,10,0,1.05,stroke='#bbb',sw=1)
    d.text(780,150,'0.5 x 0.5 x ... (50 TIMES)\n= 0.0000000000000009',13,'start'); d.text(780,240,'1.5 x 1.5 x ... (50 TIMES)\n= 637,621,500',13,'start')
    F['vanishprod']=d
    # overfitting
    d=D(1200,420); d.title('OVERFITTING')
    d.axes(100,70,500,260,'TRAINING STEPS','COST')
    d.plot(100,70,500,260,lambda t:2.0*m.exp(-t/2)+0.1,0,10,0,2.2,stroke=B,sw=3); d.plot(100,70,500,260,lambda t:1.0*m.exp(-t/2)+0.4+0.02*t*t*0.6,0,10,0,2.2,stroke='#d33',sw=3)
    d.text(700,150,'BLUE: COST ON TRAINING DATA',12,'start',fill=B); d.text(700,190,'RED: COST ON NEW DATA',12,'start',fill='#d33'); d.text(700,260,'WHEN THEY DIVERGE, THE NETWORK\nIS MEMORISING.',12,'start')
    F['overfit']=d
    # scale
    d=D(1200,380); d.title('SCALE')
    d.table(120,80,[['QUANTITY','ORDER OF MAGNITUDE'],['WEIGHTS IN A FRONTIER MODEL','HUNDREDS OF BILLIONS'],['UPDATES DURING TRAINING','HUNDREDS OF THOUSANDS'],['FLOATING POINT OPERATIONS','~10^25']],[460,520],58,14)
    F['scale']=d
    return F
