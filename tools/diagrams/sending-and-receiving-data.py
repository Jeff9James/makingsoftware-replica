from dg import *
from dg import _flow
import math, numpy as np

def wave(d,x,y,w,h,fn,n=400,stroke=BLACK,sw=2):
    pts=[(x+w*i/n, y+h/2-fn(i/n)*h*0.42) for i in range(n+1)]
    return d.poly(pts,stroke=stroke,sw=sw,close=False)

def figs():
    F={}
    # --- manchester: two 1s in a row
    bits=[1,1,0,1,0,0]
    d=D(1200,340,'manchester2'); d.text(600,26,'MANCHESTER: TWO 1s IN A ROW NEED TWO UP-TRANSITIONS',15)
    def man(t):
        i=min(int(t*len(bits)),len(bits)-1); ph=t*len(bits)-i
        b=bits[i]; prev=bits[i-1] if i>0 else 0
        # each bit: transition in the middle; 1 = low->high, 0 = high->low
        if ph<0.5: v=0 if b else 1
        else: v=1 if b else 0
        return v
    d.rect(120,70,960,150,'none',BLACK,1)
    wave(d,120,70,960,150,man,n=600)
    for i,b in enumerate(bits):
        d.text(120+960*(i+0.5)/len(bits),50,'BIT %d'%b,11)
        if i: d.line(120+960*i/len(bits),70,120+960*i/len(bits),220,dash='3 3',stroke='#BBB')
        d.arrow(120+960*(i+0.5)/len(bits)-8,235,120+960*(i+0.5)/len(bits)+8,235) if False else None
    d.text(600,260,'A 1 IS A LOW->HIGH JUMP. SO "1,1" DROPS BACK DOWN IN BETWEEN - ON PURPOSE.',12)
    d.text(600,290,'THE CONSTANT JUMPING IS THE POINT: EVERY EDGE IS A CHANCE TO RESYNC.',11)
    F['manchester2']=d

    # --- resync on edges
    d=D(1200,320,'resync'); d.text(600,26,'THE RECEIVER RE-LOCKS ITS CLOCK ON EVERY TRANSITION',15)
    d.rect(120,60,960,140,'none',BLACK,1)
    wave(d,120,60,960,140,man,n=600)
    for i in range(13):
        x=120+960*i/12
        drift=14*math.sin(i*0.9)
        d.line(x,215,x,240,sw=2,stroke='#D33')
    d.text(120,265,'RECEIVER CLOCK TICKS: NEVER ALLOWED TO DRIFT FAR,',11,'start',fill='#D33')
    d.text(120,290,'BECAUSE AN EDGE ARRIVES EVERY BIT TO PULL IT BACK.',11,'start',fill='#D33')
    F['resync']=d

    # --- real ethernet levels
    d=D(1200,300,'voltsymbols'); d.text(600,26,'REAL ETHERNET: +1v AND -1v, LIKE A SINE WITH OPINIONS',15)
    bits2=[1,0,1,1,0,0,1,0]
    def eth(t):
        i=min(int(t*len(bits2)),len(bits2)-1); ph=t*len(bits2)-i
        b=bits2[i]
        v=(-1 if b else 1) if ph<0.5 else (1 if b else -1)
        target=v
        # smooth
        return math.tanh(6*(ph-0.25))*0.5+ (0.5*(1 if (b and ph>0.5) or (not b and ph<0.5) else -1))
    cells=[]
    for b in bits2:
        hi=1 if b else -1; cells+=[-hi,hi]
    def eth2(t):
        n=len(cells); x=t*n; i=min(int(x),n-1); ph=x-i
        v=cells[i]; prev=cells[i-1] if i>0 else v
        if ph<0.25: return prev+(v-prev)*(0.5+0.5*math.tanh(9*(ph-0.125)))
        return v
    d.rect(120,60,960,150,'none',BLACK,1)
    d.line(120,60+75,1080,60+75,dash='4 4',stroke='#BBB')
    wave(d,120,60,960,150,eth2,n=800)
    d.text(90,60+40,'+1v',11,'end'); d.text(90,60+115,'-1v',11,'end')
    d.text(600,250,'AT 10MBPS, EACH BIT WINDOW IS 100 NANOSECONDS.',12)
    F['voltsymbols']=d

    # --- LSB first
    d=D(1200,340,'lsb'); d.text(600,26,'BITS GO OUT LEAST-SIGNIFICANT-FIRST',15)
    val=77; bits8=[(val>>i)&1 for i in range(8)]
    d.cells(200,80,bits8[::-1],64,64,[LBLUE]*8,18)
    for i in range(8): d.text(200+i*64+32,165,'b%d'%(7-i),10)
    d.text(200+7*64+64+20,112,'THE NUMBER 77 ("M" IN ASCII)',12,'start')
    d.arrow(300,210,300,250,sw=2)
    onwire=bits8
    d.cells(200,260,onwire,64,44,[YELLOW]*8,16)
    d.text(200-20,282,'ON THE WIRE ->',11,'end')
    d.text(200+8*64+20,282,'b0 (THE 1s BIT) GOES FIRST',11,'start')
    F['lsb']=d

    # --- frame anatomy
    d=D(1200,340,'framediagram'); d.text(600,26,'ANATOMY OF AN ETHERNET FRAME',15)
    parts=[('SILENCE',70,GREY),('PREAMBLE\n56 BITS',150,LBLUE),('DELIMITER\n01010111',90,YELLOW),('DEST MAC\n48 BITS',120,LPINK),('SRC MAC\n48 BITS',120,LPINK),('DATA\n46-1500 BYTES',300,GREEN),('SILENCE\n~96 BIT-TIMES',90,GREY)]
    x=60
    for nm,w,f in parts:
        d.box(x,90,w,80,nm,f,11); x+=w+6
    d.text(600,220,'THE PREAMBLE WAKES THE RECEIVER\'S CLOCK. THE DELIMITER\'S LAST 1 SAYS "DATA NOW".',12)
    d.text(600,250,'THE SILENCE AT THE END MARKS THE END OF THE FRAME - NO LENGTH FIELD NEEDED.',12)
    d.text(600,290,'FIND THE START, AND EVERY BYTE BOUNDARY FALLS INTO PLACE.',11)
    F['framediagram']=d

    # --- frames on the wire timeline
    d=D(1200,300,'silence'); d.text(600,26,'ON THE WIRE: BURSTS BRACKETED BY SILENCE',15)
    d.line(100,150,1100,150,sw=2)
    for x,w in [(200,150),(500,220),(850,130)]:
        d.rect(x,110,w,80,LBLUE,BLACK,1)
        for i in range(1,8): d.line(x+i*w/8,110,x+i*w/8,190,stroke='#FFF',sw=1)
    d.text(275,220,'FRAME',11); d.text(610,220,'FRAME',11); d.text(915,220,'FRAME',11)
    d.text(425,150,'QUIET',10,fill='#999'); d.text(785,150,'QUIET',10,fill='#999')
    d.text(600,265,'NO "END" MARKER - THE RECEIVER JUST NOTICES THE TALKING STOPPED.',11)
    F['silence']=d

    # --- MAC anatomy
    d=D(1200,320,'macanatomy'); d.text(600,26,'A MAC ADDRESS, TAKEN APART',15)
    hx='3C:22:FB:0A:91:4D'
    d.box(200,80,330,70,'3C:22:FB',LBLUE,20)
    d.box(570,80,330,70,'0A:91:4D',YELLOW,20)
    d.text(365,190,'WHO MADE THE CARD',12); d.text(735,190,'THEIR SERIAL NUMBER',12)
    d.text(600,240,'48 BITS. IN THEORY, NO TWO NETWORK CARDS ON EARTH SHARE ONE.',12)
    d.text(600,270,'IN PRACTICE: CHANGEABLE IN SOFTWARE - YOUR PHONE RANDOMIZES ITS OWN.',11)
    F['macanatomy']=d

    # --- shared cable
    d=D(1200,360,'sharedcable'); d.text(600,26,'THE SHARED-CABLE DAYS: EVERYONE HEARS EVERYTHING',15)
    d.line(100,180,1100,180,sw=4)
    for i,nm in enumerate(['A','B','C','D','E']):
        x=180+i*210
        d.line(x,180,x,120,sw=2); d.box(x-35,60,70,60,nm,WHITE,16)
    d.box(300,240,180,50,'FRAME -> FOR: C',LPINK,12)
    d.arrow(390,240,390,190)
    d.text(700,280,'EVERY MACHINE COMPARES THE DESTINATION TO ITS OWN ADDRESS.',12)
    d.text(700,310,'NOT YOURS? IGNORE IT. ABOUT AS PRIVATE AS SHOUTING ACROSS AN OFFICE.',11)
    F['sharedcable']=d

    # --- switch learns
    d=D(1200,400,'switchlearn'); d.text(600,26,'THE SWITCH TEACHES ITSELF THE MAP',15)
    d.box(500,150,200,110,'SWITCH',LBLUE,16)
    for i,(nm,mac) in enumerate([('A','3C:22...'),('B','77:0A...'),('C','E9:41...')]):
        y=60+i*140
        d.box(90,y,140,60,nm+'\n'+mac,WHITE,12)
        d.line(230,y+30,500,150+30+(y-60)*0.2,sw=2)
        d.text(360,y+18,'PORT %d'%(i+1),10)
    d.text(950,110,'STEP 1: A SENDS A FRAME FROM PORT 1',12)
    d.text(950,150,'"AH, 3C:22... LIVES ON PORT 1"',12)
    d.text(950,230,'STEP 2: TABLE FILLS IN BY WATCHING',12)
    rows=[['MAC','PORT'],['3C:22...','1'],['77:0A...','2'],['E9:41...','3']]
    d.table(880,260,rows,[180,90],32,12)
    d.text(600,385,'NO CONFIGURATION. NO CENTRAL AUTHORITY.',11)
    F['switchlearn']=d

    # --- switch flood
    d=D(1200,380,'switchflood'); d.text(600,26,'UNKNOWN DESTINATION? FLOOD ONCE, THEN REMEMBER',15)
    for k,(ttl,sub) in enumerate([('FIRST FRAME: DESTINATION UNKNOWN','SENT DOWN EVERY WIRE'),('THE REPLY','NOW THE SWITCH KNOWS')]):
        x0=80+k*560
        d.box(x0+130,120,170,90,'SWITCH',LBLUE,13)
        for i in range(3):
            y=50+i*130
            d.box(x0,y,90,50,'%s'%'ABC'[i],WHITE,13)
            col=PINK if (k==0) else (GREEN if i==1 else '#DDD')
            d.line(x0+90,y+25,x0+130,165,sw=3,stroke=col)
        d.text(x0+210,310,ttl,12); d.text(x0+210,340,sub,11)
    F['switchflood']=d

    # --- carrier
    d=D(1200,280,'carrier'); d.text(600,26,'A CARRIER WAVE: PERFECT, SMOOTH, AND SAYING NOTHING',15)
    d.rect(100,60,1000,140,'none',BLACK,1)
    wave(d,100,60,1000,140,lambda t:math.sin(t*math.pi*24))
    d.text(600,240,'A BLANK PIECE OF PAPER, HUMMING. TO SEND DATA WE HAVE TO RUIN IT, AGREED-UPON WAYS.',11)
    F['carrier']=d

    # --- modulation
    bits3=[1,0,1,1]
    d=D(1200,460,'modulation'); d.text(600,26,'THREE WAYS TO RUIN A CARRIER: SENDING 1 0 1 1',15)
    for k,(nm,fn) in enumerate([('AMPLITUDE','amp'),('FREQUENCY','freq'),('PHASE','phase')]):
        y=60+k*130
        d.text(105,y+55,nm,12,'end')
        d.rect(120,y,960,110,'none',BLACK,1)
        def mk(t,mode=fn):
            i=min(int(t*4),3); b=bits3[i]
            if mode=='amp': return math.sin(t*math.pi*40)*(1.0 if b else 0.25)
            if mode=='freq': return math.sin(t*math.pi*(40 if b else 22))
            return math.sin(t*math.pi*40+(0 if b else math.pi))
        wave(d,120,y,960,110,mk,n=900)
        for i,b in enumerate(bits3):
            d.text(120+960*(i+0.5)/4,y-8,'%d'%b,10)
    F['modulation']=d

    # --- bits per symbol (QAM)
    d=D(1200,420,'qam'); d.text(600,26,'SQUEEZING MORE BITS INTO EACH WIGGLE',15)
    for i in range(4):
        for j in range(4):
            x=200+i*90; y=60+j*80
            d.circle(x,y,10,BLUE,BLACK,1)
            d.text(x+16,y,'%d%d%d%d'%((i>>1)&1,i&1,(j>>1)&1,j&1),9,'start')
    d.text(480,330,'16 SYMBOLS = 4 BITS EACH',12)
    d.text(760,120,'EACH POINT IS A UNIQUE MIX OF',12,'start')
    d.text(760,150,'AMPLITUDE AND PHASE.',12,'start')
    d.text(760,210,'MODERN WI-FI: 1024+ POINTS,',12,'start')
    d.text(760,238,'10+ BITS PER SYMBOL.',12,'start')
    d.text(760,296,'THAT\'S WHY SPEEDS ROSE WITHOUT',12,'start')
    d.text(760,324,'NEW RADIO SPECTRUM.',12,'start')
    F['qam']=d

    # --- OFDM channels
    d=D(1200,360,'channels'); d.text(600,26,'MANY NARROW CHANNELS AT ONCE: ONE BAD ONE ONLY DENTS YOU',15)
    rng=np.random.default_rng(2)
    vals=rng.uniform(0.6,1.0,24); vals[11]=0.15
    d.bars(150,70,900,180,list(vals),vmax=1.0,fill=[PINK if v<0.3 else LBLUE for v in vals],gap=8)
    d.text(330,290,'ONE NOISY CHANNEL',11,fill='#C33')
    d.text(600,320,'WIDE SIGNAL: ONE INTERFERENCE SOURCE KILLS IT. 24 NARROW ONES: IT KILLS 1/24TH.',11)
    F['channels']=d

    # --- CSMA
    d=D(1200,340,'csma'); d.text(600,26,'POLITENESS AS A PROTOCOL: LISTEN, WAIT, TRY AGAIN',15)
    d.text(100,80,'DEVICE A',11,'end'); d.line(120,80,1080,80,sw=2)
    d.text(100,230,'DEVICE B',11,'end'); d.line(120,230,1080,230,sw=2)
    d.rect(200,60,260,40,YELLOW,BLACK,1); d.text(330,80,'TALKING',11)
    d.rect(700,210,240,40,YELLOW,BLACK,1); d.text(820,230,'TALKING',11)
    d.arrow(500,230,690,230,sw=2); d.text(595,210,'LISTENS...\nWAITS A RANDOM BEAT',10)
    d.text(600,300,'RADIO CAN\'T AIM. SO EVERYONE TAKES TURNS BY LISTENING FIRST.',12)
    F['csma']=d

    # --- recap stack
    d=D(1200,400,'recap'); d.text(600,26,'A PILE OF SMALL, LOCAL AGREEMENTS',15)
    rows=[['PROBLEM','THE SMALL AGREEMENT'],
          ['BITS INTO THE WORLD','VOLTAGES ON A WIRE, WIGGLES IN THE AIR'],
          ['STAYING IN SYNC','TRANSITIONS IN EVERY BIT + A PREAMBLE'],
          ['WHERE BYTES START','A DELIMITER AFTER THE PREAMBLE'],
          ['WHERE FRAMES END','SILENCE'],
          ['WHO IT\'S FOR','SOURCE + DESTINATION MAC ON EVERY FRAME'],
          ['WHO HEARS IT','THE SWITCH\'S SELF-TAUGHT TABLE'],
          ['SHARED AIR','LISTEN FIRST, TAKE TURNS']]
    d.table(140,60,rows,[380,620],38,12)
    d.text(600,385,'NOBODY DESIGNED IT IN ONE GO. NOBODY RUNS IT. IT JUST WORKS, IN A BUILDING.',11)
    F['recap']=d

    return F
