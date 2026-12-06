from dg import *
import math as m

def node(d,x,y,t,fill=WHITE,r=28,size=13):
    d.circle(x,y,r,fill); d.text(x,y+5,t,size)
def edge(d,x1,y1,x2,y2,lab=''):
    d.line(x1,y1,x2,y2)
    if lab: d.text((x1+x2)/2+(-14 if x2<x1 else 14),(y1+y2)/2,lab,12)
def ibar(d,x,y,w,h,lo,hi,segs,size=12,top=None):
    """segs: list of (label,p,fill). splits [lo,hi) into segments, draws bar and tick numbers"""
    cx=x; cur=lo; span=hi-lo
    for lab,p,f in segs:
        sw=w*p
        d.box(cx,y,sw,h,lab,f,size)
        cx+=sw
    return

def figs():
    F={}
    # 1 coin flips -> bits
    d=D(1200,380); d.title('EACH FAIR COIN FLIP IS ONE BIT')
    rows=[['FLIPS','OUTCOMES','BITS NEEDED'],['1','2','1'],['2','4','2'],['3','8','3'],['10','1,024','10'],['n','2^n','LOG2(OUTCOMES) = n']]
    d.table(150,60,rows,[200,260,440],46,14,fills=lambda r,c:LCYAN if c==2 and r>0 else WHITE)
    d.text(600,360,'BITS = LOG2 OF THE NUMBER OF EQUALLY LIKELY POSSIBILITIES',12)
    F['coins']=d
    # 2 surprise scale
    d=D(1200,380); d.title('INFORMATION IS SURPRISE')
    items=[('THE SUN CAME UP','ALMOST NO NEWS',LGREEN,150),('A FAIR COIN LANDED HEADS','1 BIT',LBLUE,490),('WHICH OF 1,024 TICKETS WON','10 BITS',LPINK,830)]
    for t,s,f,x in items:
        d.box(x-110,100,260,80,t,f,12); d.arrow(x+20,190,x+20,230); d.box(x-40,235,120,50,s,WHITE,12)
    d.arrow(100,330,1100,330); d.text(100,355,'EXPECTED',11,'start'); d.text(1100,355,'SURPRISING',11,'end')
    F['surprise']=d
    # 3 -log2 p plot
    d=D(1200,480); d.title('SURPRISE OF AN OUTCOME = -LOG2(P)')
    d.axes(150,70,800,330,'PROBABILITY OF THE OUTCOME','BITS OF SURPRISE')
    d.plot(150,70,800,330,lambda p:-m.log2(max(p,0.008)),0.008,1.0,0,7,fill=None,stroke='#2244ff',sw=3) if False else None
    pts=[]
    for i in range(1,201):
        p=i/200; v=min(7,-m.log2(p)); pts.append((150+800*p,70+330-v/7*330))
    d.poly(pts,stroke='#2244ff',sw=3,close=False)
    for p,l in [(0.5,'50%: 1 BIT'),(0.25,'25%: 2 BITS'),(0.9,'90%: 0.15 BITS'),(0.01,'1%: 6.6 BITS')]:
        v=-m.log2(p); x=150+800*p; y=400-v/7*330
        d.circle(x,y,6,YELLOW); d.text(x+14,y-12,l,11,'start')
    F['logcurve']=d
    # 4 weather station
    d=D(1200,500); d.title('A DESERT WEATHER STATION')
    labs=['SUNNY','CLOUDY','RAINY','SNOWY']; ps=[90,5,3,2]
    d.bars(150,80,500,260,ps,100,[YELLOW,GREY,LBLUE,LCYAN],labs,14,12)
    for i,p in enumerate(ps): d.text(150+i*(500-42)/3*0+ (i*(500-42)/4+ (500-42)/8*0)+ (500-18)/8 -0, 70, '%d%%'%p,12) if False else None
    for i,p in enumerate(ps):
        bw=(500-18)/4; bx=150+i*(bw+6); d.text(bx+bw/2,80+260-260*p/100-10,'%d%%'%p,12)
    d.box(760,100,360,70,'FIXED CODE: 2 BITS PER REPORT',PINK,13)
    d.box(760,200,360,70,'ENTROPY: ABOUT 0.62 BITS',GREEN,13)
    d.text(940,320,'MOST REPORTS SAY ALMOST NOTHING',12)
    d.text(940,345,'SO THERE IS A LOT OF SLACK',12)
    F['weather']=d
    # 5 entropy of a coin
    d=D(1200,500); d.title('ENTROPY OF A COIN THAT LANDS HEADS WITH PROBABILITY P')
    d.axes(150,80,800,320,'P(HEADS)','BITS PER FLIP')
    pts=[]
    for i in range(0,201):
        p=i/200; h=0 if p in (0,1) else -(p*m.log2(p)+(1-p)*m.log2(1-p)); pts.append((150+800*p,80+320-h*320))
    d.poly(pts,stroke='#2244ff',sw=3,close=False)
    for p,l in [(0.5,'FAIR COIN: 1 BIT'),(0.99,'99% HEADS: 0.08 BITS'),(1.0,'ALWAYS HEADS: 0')]:
        h=0 if p==1.0 else -(p*m.log2(p)+(1-p)*m.log2(1-p)); x=150+800*p; y=400-h*320
        d.circle(x,y,6,YELLOW)
    d.text(550,70,'FAIR COIN: 1 BIT',12,'middle'); d.text(880,380,'99% HEADS: 0.08',11,'end'); d.text(940,425,'ALWAYS HEADS: 0',11,'end')
    F['coinent']=d
    # 6 floor
    d=D(1200,430); d.title('ENTROPY IS A FLOOR NO LOSSLESS CODE CAN GO BELOW')
    d.rect(150,260,900,10,'#000')
    d.text(150,300,'0 BITS',11,'start'); d.text(1050,300,'8 BITS PER SYMBOL',11,'end')
    d.rect(150,260,300,10,GREEN)
    d.line(450,150,450,280,sw=3,stroke='#d33'); d.text(450,125,'ENTROPY OF THIS SOURCE',12)
    d.arrow(700,200,460,200); d.text(720,205,'EVERY COMPRESSOR LIVES ON THIS SIDE',11,'start')
    d.text(260,230,'IMPOSSIBLE',12)
    d.text(600,360,'THE BETTER THE ALGORITHM, THE CLOSER IT GETS TO THE LINE',12)
    F['floor']=d
    # 7 random data
    d=D(1200,430); d.title('WHY RANDOM DATA CANNOT BE SHRUNK')
    d.box(120,90,280,110,'REPEATING DATA\nABABABABABAB',LGREEN,13); d.box(460,90,280,110,'ENGLISH TEXT\nPATTERNS EVERYWHERE',LBLUE,13); d.box(800,90,280,110,'RANDOM BITS\nEVERY BIT IS A SURPRISE',PINK,13)
    for x,lab in [(260,'SHRINKS A LOT'),(600,'SHRINKS A BIT'),(940,'DOES NOT SHRINK')]:
        d.arrow(x,205,x,260); d.box(x-110,265,220,50,lab,WHITE,12)
    d.text(600,380,'ZIP A ZIP FILE AND IT GETS SLIGHTLY BIGGER: YOU HIT SHANNON\'S WALL',12)
    F['random']=d
    # 8 pigeonhole
    d=D(1200,480); d.title('THE PIGEONHOLE PRINCIPLE')
    d.text(250,70,'65,536 POSSIBLE 2-BYTE FILES',12)
    for i in range(16):
        for j in range(16): d.rect(100+i*10,90+j*10,9,9,BLUE,'none',0)
    d.text(850,70,'256 POSSIBLE 1-BYTE FILES',12)
    for i in range(16): d.rect(770+i*10,90,9,9,GREEN,'none',0)
    d.arrow(300,260,300,320); d.arrow(500,150,760,110,dash='4 4')
    d.text(400,360,'MANY INPUTS MUST SHARE ONE OUTPUT',12); d.text(400,385,'SO THE DECODER CANNOT TELL THEM APART',12)
    d.text(850,200,'IF SOME FILES GET SHORTER',12); d.text(850,225,'OTHERS MUST GET LONGER',12)
    F['pigeon']=d
    # 9 two kinds of slack
    d=D(1200,430); d.title('WHERE THE SLACK HIDES')
    d.box(100,70,480,260,'',LCYAN); d.box(620,70,480,260,'',LPINK)
    d.text(340,110,'1. SYMBOLS ARE NOT EQUALLY LIKELY',13); d.text(860,110,'2. SYMBOLS ARE NOT INDEPENDENT',13)
    d.text(340,170,'E IS COMMON, Z IS RARE',12); d.text(340,200,'BOTH COST 8 BITS IN ASCII',12); d.text(340,260,'FIX: SHORT CODES FOR COMMON SYMBOLS',12)
    d.text(860,170,'Q IS ALMOST ALWAYS FOLLOWED BY U',12); d.text(860,200,'ONE BLUE SKY PIXEL PREDICTS THE NEXT',12); d.text(860,260,'FIX: USE CONTEXT, POINT TO REPEATS',12)
    F['slack']=d
    # 10 letter freq
    d=D(1200,460); d.title('LETTER FREQUENCIES IN ENGLISH (PERCENT, APPROXIMATE)')
    freq=[('E',12.7),('T',9.1),('A',8.2),('O',7.5),('I',7.0),('N',6.7),('S',6.3),('H',6.1),('R',6.0),('D',4.3),('L',4.0),('U',2.8),('Q',0.1),('Z',0.07)]
    bw=(960-13*6)/14
    for i,(l,v) in enumerate(freq):
        bx=100+i*(bw+6); bh=300*v/13; d.rect(bx,380-bh,bw,bh,BLUE if v>1 else PINK); d.text(bx+bw/2,400,l,13); d.text(bx+bw/2,380-bh-8,str(v),10)
    d.text(600,440,'YET EVERY LETTER TAKES THE SAME 8 BITS IN ASCII',12)
    F['letters']=d
    # 11 RLE fax line
    d=D(1200,380); d.title('ONE ROW OF A FAX: LONG RUNS OF WHITE')
    row='WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWBWWWWWWWWWWWWWW'
    cw=16
    for i,ch in enumerate(row):
        d.rect(60+i*cw,120,cw,cw,'#000' if ch=='B' else WHITE)
    runs=[(0,12,'12 W'),(12,13,'1 B'),(13,25,'12 W'),(25,28,'3 B'),(28,52,'24 W'),(52,53,'1 B'),(53,67,'14 W')]
    for a,b,l in runs:
        d.brace(60+a*cw,60+b*cw,160,'',False) ; d.text(60+(a+b)/2*cw,200,l,11)
    d.text(600,290,'67 SQUARES BECOME 7 RUNS: 12W 1B 12W 3B 24W 1B 14W',13)
    F['fax']=d
    # 12 RLE encode steps
    d=D(1200,360); d.title('RUN-LENGTH ENCODING')
    d.box(80,90,560,60,'WWWWWWWWWWWWBWWWWWWWWWWWWBBBWW...',GREY,13)
    d.text(360,180,'67 CHARACTERS',12)
    d.arrow(660,120,740,120)
    d.box(750,90,330,60,'12W1B12W3B24W1B14W',LGREEN,14)
    d.text(915,180,'18 CHARACTERS',12)
    d.text(600,260,'SCAN LEFT TO RIGHT. WRITE EACH VALUE ONCE WITH ITS COUNT.',12)
    F['rle']=d
    # 13 RLE failure
    d=D(1200,360); d.title('RLE ON DATA WITHOUT RUNS')
    d.box(120,100,300,60,'ABCDEF',GREY,18); d.arrow(440,130,540,130); d.box(560,100,520,60,'1A1B1C1D1E1F',PINK,18)
    d.text(270,190,'6 CHARACTERS',12); d.text(820,190,'12 CHARACTERS: TWICE AS BIG',12)
    d.text(600,280,'REAL COMPRESSORS NOTICE THIS AND STORE THE DATA AS IT IS',12)
    F['rlebad']=d
    # 14 Morse table
    d=D(1200,430); d.title('MORSE CODE: COMMON LETTERS GET SHORT CODES')
    rows=[['LETTER','CODE','LETTER','CODE'],['E','.','Q','--.-'],['T','-','Z','--..'],['A','.-','J','.---'],['I','..','X','-..-'],['N','-.','Y','-.--']]
    d.table(250,60,rows,[160,200,160,200],52,15,fills=lambda r,c:LGREEN if c<2 and r>0 else LPINK if r>0 else WHITE)
    d.text(600,400,'MORSE SAMPLED A PRINTER\'S TYPE CASE TO GUESS HOW OFTEN EACH LETTER IS USED',12)
    F['morse']=d
    # 15 ambiguity
    d=D(1200,400); d.title('MORSE NEEDS PAUSES. A COMPUTER HAS NO SILENCE.')
    d.box(480,70,240,60,'.-',GREY,20)
    d.arrow(540,135,330,200); d.arrow(660,135,870,200)
    d.box(200,205,260,70,'A\n(.-)',LBLUE,14); d.box(740,205,260,70,'E THEN T\n(. then -)',LPINK,14)
    d.text(600,340,'WITHOUT A SEPARATOR THE BITS ARE AMBIGUOUS',12)
    F['ambig']=d
    # 16 bad code
    d=D(1200,430); d.title('A CODE WHERE ONE CODE STARTS ANOTHER BREAKS')
    d.table(100,70,[['SYMBOL','CODE'],['A','0'],['B','10'],['C','01']],[160,160],54,15,fills=lambda r,c:PINK if r==3 else WHITE)
    d.text(540,210,'C = 01 STARTS WITH 0, WHICH IS ALREADY A',12,'start')
    d.text(540,100,'RECEIVED:  0 1 ...',14,'start',caps=False)
    d.text(540,140,'IS IT  A  THEN  (1...)  OR  C ?',13,'start')
    d.box(540,260,560,70,'PREFIX-FREE: NO CODE IS THE START OF ANOTHER',LGREEN,13)
    F['badcode']=d
    # 17 prefix-free tree
    d=D(1200,520); d.title('A PREFIX-FREE CODE AS A TREE: SYMBOLS LIVE ONLY ON LEAVES')
    node(d,600,80,'',GREY,14)
    node(d,400,190,'A',LBLUE); node(d,800,190,'',GREY,14)
    node(d,700,300,'B',LBLUE); node(d,900,300,'',GREY,14)
    node(d,800,410,'C',LBLUE); node(d,1000,410,'D',LBLUE)
    edge(d,590,92,414,170,'0'); edge(d,610,92,786,172,'1')
    edge(d,790,208,710,282,'0'); edge(d,810,208,890,282,'1')
    edge(d,890,318,810,392,'0'); edge(d,910,318,990,392,'1')
    d.table(100,150,[['SYMBOL','CODE'],['A','0'],['B','10'],['C','110'],['D','111']],[120,120],46,14)
    d.text(600,480,'0 = GO LEFT, 1 = GO RIGHT. THE CODE IS THE PATH TO THE LEAF.',12)
    F['codetree']=d
    # 18 decoding stream
    d=D(1200,360); d.title('DECODING: READ LEFT TO RIGHT, STOP AT A MATCH')
    bits='0 110 10 0 111'
    d.text(100,100,'STREAM:',12,'start')
    toks=[('0',LBLUE,'A'),('110',LGREEN,'C'),('10',LCYAN,'B'),('0',LBLUE,'A'),('111',YELLOW,'D')]
    x=200
    for b,f,s in toks:
        w=40+len(b)*30; d.box(x,70,w,60,b,f,18); d.arrow(x+w/2,140,x+w/2,185); d.box(x+w/2-30,190,60,50,s,WHITE,16); x+=w+14
    d.text(600,300,'NO SEPARATORS NEEDED: EACH CODE ENDS WHERE IT ENDS',12)
    F['decodestream']=d
    # 19 huffman start
    d=D(1200,420); d.title('HUFFMAN STEP 1: COUNT THE SYMBOLS IN ABRACADABRA')
    d.box(300,60,600,56,'A B R A C A D A B R A',GREY,18)
    for i,(s,c,f) in enumerate([('A',5,LBLUE),('B',2,LGREEN),('R',2,LGREEN),('C',1,YELLOW),('D',1,YELLOW)]):
        x=150+i*190; d.box(x,190,150,70,s+': '+str(c),f,18)
    d.text(600,330,'EACH SYMBOL STARTS AS ITS OWN TINY TREE, LABELLED WITH ITS COUNT',12)
    F['hstart']=d
    # 20-22 merges
    def forest(d,items,y=140):
        n=len(items); gap=1000/n
        for i,(l,f) in enumerate(items):
            d.box(100+i*gap+10,y,gap-30,60,l,f,16)
    d=D(1200,330); d.title('STEP 2: MERGE THE TWO RAREST (C:1 AND D:1)')
    forest(d,[('A:5',LBLUE),('B:2',LGREEN),('R:2',LGREEN),('CD:2',YELLOW)])
    d.text(600,260,'THE NEW PARENT HAS COUNT 1 + 1 = 2',12)
    F['hm1']=d
    d=D(1200,330); d.title('STEP 3: MERGE TWO OF THE 2s (B AND R)')
    forest(d,[('A:5',LBLUE),('CD:2',YELLOW),('BR:4',LGREEN)])
    d.text(600,260,'B + R = 4',12)
    F['hm2']=d
    d=D(1200,330); d.title('STEP 4: MERGE CD AND BR, THEN THE LAST TWO')
    forest(d,[('A:5',LBLUE),('CDBR:6',LCYAN)])
    d.arrow(600,215,600,250); d.box(450,255,300,50,'ABRACADABRA: 11',LGREEN,14)
    F['hm3']=d
    # 23 final tree
    d=D(1200,520); d.title('THE FINISHED HUFFMAN TREE')
    node(d,600,80,'11',GREY,30)
    node(d,360,190,'A',LBLUE); node(d,840,190,'6',GREY,28)
    node(d,700,300,'BR',GREY,30); node(d,980,300,'CD',GREY,30)
    node(d,630,410,'B',LGREEN); node(d,770,410,'R',LGREEN); node(d,910,410,'C',YELLOW); node(d,1050,410,'D',YELLOW)
    edge(d,585,100,376,172,'0'); edge(d,615,100,826,172,'1')
    edge(d,826,208,714,282,'0'); edge(d,854,208,966,282,'1')
    edge(d,690,326,640,392,'0'); edge(d,710,326,760,392,'1')
    edge(d,970,326,920,392,'0'); edge(d,990,326,1040,392,'1')
    d.table(60,150,[['SYM','CODE'],['A','0'],['B','100'],['R','101'],['C','110'],['D','111']],[90,110],44,13)
    d.text(600,490,'THE RAREST LETTERS ARE PUSHED DEEPEST AND GET THE LONGEST CODES',12)
    F['htree']=d
    # 24 bit totals
    d=D(1200,450); d.title('ABRACADABRA: BITS NEEDED')
    vals=[88,33,23]; labs=['ASCII 8 BITS EACH','FIXED 3-BIT CODES','HUFFMAN']
    for i,(v,l) in enumerate(zip(vals,labs)):
        y=80+i*100; d.rect(300,y,v*8,60,[PINK,YELLOW,GREEN][i]); d.text(285,y+35,l,12,'end'); d.text(300+v*8+12,y+35,str(v),16,'start')
    d.text(600,400,'5 x 1 BIT + 6 x 3 BITS = 23 BITS. NO WHOLE-BIT CODE DOES BETTER.',12)
    F['hbits']=d
    # 25 whole bit waste
    d=D(1200,380); d.title('HUFFMAN CANNOT SPEND A FRACTION OF A BIT')
    d.box(150,80,330,80,'A 90% SYMBOL\nDESERVES 0.15 BITS',LGREEN,13); d.arrow(500,120,600,120); d.box(620,80,330,80,'HUFFMAN GIVES IT 1 BIT\nOVER 6X TOO MANY',PINK,13)
    d.text(600,250,'SKEWED SOURCES WASTE A LOT. ARITHMETIC CODING FIXES THIS.',13)
    F['hwaste']=d
    # 26 arithmetic setup
    def ibar2(d,x,y,w,lo,hi,labs=None,h=70):
        cur=lo; step=(hi-lo)
        probs=[.6,.2,.2]; fills=[LBLUE,LGREEN,YELLOW]; names=['A','B','D']
        cx=x
        for p,f,n in zip(probs,fills,names):
            d.box(cx,y,w*p,h,n+' ('+str(int(p*100))+'%)',f,13); cx+=w*p
        vals=[lo,lo+.6*step,lo+.8*step,hi]; xs=[x,x+w*.6,x+w*.8,x+w]
        for v,xx in zip(vals,xs): d.text(xx,y+h+22,('%.3f'%v).rstrip('0').rstrip('.') if v not in (0,1) else str(int(v)),12)
    d=D(1200,330); d.title('ARITHMETIC CODING: SPLIT 0 TO 1 BY PROBABILITY')
    ibar2(d,100,110,1000,0,1)
    d.text(600,250,'WIDTH OF EACH CHUNK = PROBABILITY OF THAT SYMBOL',12)
    F['arith0']=d
    # 27 zoom1
    d=D(1200,450); d.title('FIRST SYMBOL IS A: ZOOM INTO [0, 0.6)')
    ibar2(d,100,70,1000,0,1,None)
    d.line(100,140,100,230,dash='4 4'); d.line(700,140,100+1000*0+100,230,dash='4 4') if False else None
    d.line(100,141,100,250,dash='4 4'); d.line(700,141,1100,250,dash='4 4')
    ibar2(d,100,260,1000,0,0.6,None)
    d.text(600,400,'THE CHOSEN CHUNK BECOMES THE WHOLE LINE, DIVIDED IN THE SAME PROPORTIONS',12)
    F['arith1']=d
    # 28 zoom2
    d=D(1200,450); d.title('SECOND SYMBOL IS A: ZOOM INTO [0, 0.36)')
    ibar2(d,100,70,1000,0,0.6)
    d.line(100,141,100,250,dash='4 4'); d.line(700,141,1100,250,dash='4 4')
    ibar2(d,100,260,1000,0,0.36)
    d.text(600,400,'WE ARE NOW INSIDE [0, 0.36)',13)
    F['arith2']=d
    # 29 zoom3
    d=D(1200,450); d.title('THIRD SYMBOL IS D: THE MESSAGE AAD LIVES IN [0.288, 0.36)')
    ibar2(d,100,70,1000,0,0.36)
    d.line(800,141,100,250,dash='4 4'); d.line(1100,141,1100,250,dash='4 4')
    ibar2(d,100,260,1000,0.288,0.36)
    d.text(600,400,'ANY NUMBER IN THIS RANGE NAMES THE MESSAGE. PICK THE ONE WITH THE FEWEST BITS.',12)
    F['arith3']=d
    # 30 width = product
    d=D(1200,430); d.title('THE INTERVAL SHRINKS BY EACH SYMBOL\'S PROBABILITY')
    ws=[('START','1',1000),('AFTER A','0.6',600),('AFTER AA','0.36',360),('AFTER AAD','0.072',72)]
    for i,(l,w,px) in enumerate(ws):
        y=80+i*70; d.rect(100,y,px,40,LBLUE); d.text(90,y+25,l,12,'end'); d.text(100+px+12,y+25,'WIDTH '+w,13,'start')
    d.text(600,390,'0.6 x 0.6 x 0.2 = 0.072. BITS NEEDED = -LOG2(0.072), ABOUT 3.8',12)
    F['arithwidth']=d
    # 31 decode
    d=D(1200,380); d.title('DECODING: WHICH CHUNK DOES THE NUMBER FALL IN?')
    ibar2(d,100,110,1000,0,1)
    d.circle(100+1000*0.32,95,8,'#d33'); d.text(100+1000*0.32,75,'0.32',13)
    d.text(600,260,'0.32 IS IN A. ZOOM IN, THEN REPEAT: A, THEN D, SAME MESSAGE BACK',12)
    d.text(600,300,'THE DECODER NEEDS THE SAME PROBABILITIES AS THE ENCODER',12)
    F['arithdec']=d
    # 32 LZ77 window
    d=D(1200,430); d.title('LZ77: A SLIDING WINDOW OF RECENT DATA')
    txt='the cat sat on the mat and the cat ran'
    cw=26
    for i,ch in enumerate(txt):
        f=LBLUE if i<22 else (YELLOW if i<30 else WHITE)
        d.box(80+i*cw,120,cw,40,ch if ch!=' ' else '_',f,12)
    d.brace(80,80+22*cw,175,'WINDOW: DATA ALREADY SEEN',False,12)
    d.text(80+26*cw,215,'NEXT TO ENCODE',12); d.arrow(80+26*cw,222,80+26*cw,258) if False else None
    d.text(600,330,'AT THE CURRENT POSITION, LOOK BACK FOR THE LONGEST MATCH',13)
    d.text(600,365,'FOUND: "the cat " 24 BACK, 8 LONG',13)
    F['lzwindow']=d
    # 33 LZ77 output
    d=D(1200,430); d.title('LZ77 OUTPUT: LITERALS AND (DISTANCE, LENGTH) POINTERS')
    d.box(100,80,1000,56,'the cat sat on <12,4>mat and <24,8>ran',LGREEN,15)
    d.box(100,200,430,60,'<12,4>  COPY 4 CHARS FROM 12 BACK  =  "the "',LBLUE,12)
    d.box(570,200,530,60,'<24,8>  COPY 8 CHARS FROM 24 BACK  =  "the cat "',LBLUE,12)
    d.text(600,340,'THE DECODER JUST COPIES FROM ITS OWN OUTPUT. NO TABLE TO SEND.',13)
    F['lzout']=d
    # 34 overlapping copy
    d=D(1200,400); d.title('A COPY CAN BE LONGER THAN ITS DISTANCE')
    d.box(120,80,70,60,'a',LBLUE,20); d.text(155,170,'START',11)
    d.text(400,115,'<1,5>',20)
    for i in range(6):
        d.box(560+i*80,80,70,60,'a',LBLUE if i==0 else YELLOW,20)
    d.text(800,200,'COPY THE LAST CHARACTER, THEN COPY THE NEW ONE, AND SO ON',12)
    d.text(600,300,'RUN-LENGTH ENCODING IS A SPECIAL CASE OF LZ77, FOR FREE',13)
    F['lzoverlap']=d
    # 35 DEFLATE pipeline
    d=D(1200,330); d.title('DEFLATE = LZ77 THEN HUFFMAN')
    d.flow(60,110,['RAW DATA','LZ77\nREMOVE REPEATS','HUFFMAN\nSQUEEZE SYMBOLS','COMPRESSED\nSTREAM'],220,90,50,[GREY,LBLUE,LCYAN,LGREEN],13)
    d.text(600,260,'IN ZIP, GZIP, PNG AND MOST OF THE WEB',12)
    F['deflate']=d
    # 36 deflate block
    d=D(1200,430); d.title('INSIDE ONE DEFLATE BLOCK')
    d.box(100,70,1000,300,'',GREY)
    d.text(600,100,'BLOCK',12)
    d.box(140,130,420,80,'TREE 1: LITERALS + MATCH LENGTHS\n(ONE SHARED ALPHABET)',LBLUE,12)
    d.box(640,130,420,80,'TREE 2: DISTANCES',LCYAN,12)
    d.box(140,250,920,70,'THE COMPRESSED SYMBOLS, CODED WITH THOSE TREES',LGREEN,12)
    d.text(600,350,'EACH BLOCK GETS ITS OWN TREES, SO CODES ADAPT AS THE DATA CHANGES',12)
    F['deflateblock']=d
    # 37 formats timeline
    d=D(1200,380); d.title('THE FAMILY TREE OF COMPRESSION FORMATS')
    ev=[('1977','LZ77'),('1984','LZW'),('1989','DEFLATE'),('2013','BROTLI'),('2016','ZSTANDARD')]
    d.line(100,180,1100,180,sw=2)
    for i,(y,n) in enumerate(ev):
        x=140+i*230; d.circle(x,180,9,YELLOW); d.text(x,150,y,13); d.text(x,220,n,14)
    d.text(600,310,'EVERY ONE OF THEM: FIND REPEATS, THEN ENTROPY-CODE WHAT IS LEFT',12)
    F['timeline']=d
    # 38 model + coder
    d=D(1200,380); d.title('SEPARATE THE MODEL FROM THE CODER')
    d.box(120,120,300,100,'MODEL\nPREDICTS THE NEXT SYMBOL',LBLUE,13); d.arrow(430,170,540,170); d.text(485,150,'P',12)
    d.box(550,120,300,100,'ARITHMETIC CODER\nTURNS P INTO BITS',LGREEN,13); d.arrow(860,170,960,170); d.box(970,135,150,70,'BITS',YELLOW,15)
    d.text(600,290,'A BETTER MODEL MAKES SMALLER OUTPUT. THE CODER NEVER CHANGES.',13)
    F['modelcoder']=d
    # 39 context mixing
    d=D(1200,480); d.title('CONTEXT MIXING (PAQ)')
    names=['LAST CHARACTER','LAST 2 CHARACTERS','LAST 6 CHARACTERS','CURRENT WORD','POSITION IN LINE']
    for i,n in enumerate(names):
        y=70+i*68; d.box(80,y,300,50,n,LBLUE,12); d.arrow(390,y+25,520,225)
    d.box(530,170,240,110,'SMALL NEURAL NET\nHOW MUCH TO TRUST\nEACH MODEL',YELLOW,12); d.arrow(780,225,880,225); d.box(890,185,210,80,'ARITHMETIC\nCODER',LGREEN,13)
    d.text(600,440,'BEATS DICTIONARY COMPRESSORS BY A QUARTER OR MORE, THOUSANDS OF TIMES SLOWER',12)
    F['paq']=d
    # 40 LLM as compressor
    d=D(1200,380); d.title('A LANGUAGE MODEL IS A COMPRESSOR')
    d.flow(60,110,['TEXT SO FAR','LANGUAGE MODEL\nNEXT-TOKEN ODDS','ARITHMETIC\nCODER','FEW BITS'],220,90,50,[GREY,LBLUE,LGREEN,YELLOW],12)
    d.text(600,270,'CONFIDENT PREDICTION = LITTLE TO CONFIRM. THE MODEL ITSELF IS GIGABYTES.',12)
    d.text(600,310,'TO COMPRESS SOMETHING WELL, YOU HAVE TO UNDERSTAND IT',13)
    F['llmcomp']=d
    # 41 lossless vs lossy
    d=D(1200,380); d.title('LOSSLESS VS LOSSY')
    d.box(100,70,480,200,'',LGREEN); d.box(620,70,480,200,'',LPINK)
    d.text(340,110,'LOSSLESS',15); d.text(860,110,'LOSSY',15)
    d.text(340,160,'EXACTLY THE SAME BITS BACK',12); d.text(340,190,'TEXT, CODE, SPREADSHEETS',12); d.text(340,230,'ONE ANSWER PER FILE',12)
    d.text(860,160,'CLOSE ENOUGH TO FOOL YOU',12); d.text(860,190,'IMAGES, AUDIO, VIDEO',12); d.text(860,230,'A WHOLE QUALITY CURVE',12)
    F['lossy']=d
    # 42 lossy pipeline
    d=D(1200,330); d.title('THE LOSSY PIPELINE')
    d.flow(60,110,['TRANSFORM\nCONCENTRATE THE\nIMPORTANT PARTS','QUANTISE\nROUND OFF SMALL\nVALUES TO ZERO','ENTROPY CODE\nLOSSLESS TOOLS\nFROM ABOVE'],300,100,60,[LBLUE,PINK,LGREEN],12)
    d.text(260,250,'NO INFORMATION LOST',11); d.text(620,250,'THE ONLY LOSSY STEP',11); d.text(980,250,'ZEROS ARE CHEAP',11)
    F['lossypipe']=d
    # 43 quantise
    d=D(1200,430); d.title('QUANTISING A BLOCK OF FREQUENCY VALUES')
    a=[[92,14,-6,3],[18,-9,4,1],[-7,5,-2,0],[3,2,1,0]]
    q=[[92,14,-6,0],[18,-9,0,0],[-7,0,0,0],[0,0,0,0]]
    d.text(260,60,'BEFORE',13); d.text(860,60,'AFTER (SMALL ONES ROUNDED TO 0)',13)
    d.grid(110,80,4,4,70,lambda r,c:(LBLUE if abs(a[r][c])>8 else WHITE,str(a[r][c])),size=14)
    d.arrow(420,220,520,220)
    d.grid(580,80,4,4,70,lambda r,c:((PINK if q[r][c]==0 else LBLUE),str(q[r][c])),size=14)
    d.text(600,400,'LONG RUNS OF ZEROS COST ALMOST NOTHING AFTER ENTROPY CODING',12)
    F['quant']=d
    # 44 senses
    d=D(1200,380); d.title('WHAT WE CAN SAFELY THROW AWAY')
    items=[('SOUND','ABOVE 20 KHZ, OR MASKED BY A LOUDER NEARBY PITCH'),('COLOUR','SMALL COLOUR DIFFERENCES MATTER LESS THAN BRIGHTNESS'),('DETAIL','FINE DETAIL IN BUSY OR MOVING SCENES')]
    for i,(a_,b) in enumerate(items):
        x=90+i*370; d.box(x,90,340,200,'',[LCYAN,LPINK,LGREEN][i]); d.text(x+170,130,a_,15); d.text(x+170,200,b,11)
    d.text(600,340,'IF NOBODY CAN PERCEIVE IT, NOBODY WILL MISS IT',12)
    F['senses']=d
    # 45 DCT waves
    d=D(1200,460); d.title('A BLOCK AS A SUM OF WAVES (DCT)')
    for i,(k,l) in enumerate([(1,'SLOW WAVE'),(2,'MEDIUM'),(4,'FAST: ROUNDS TO 0')]):
        y=100+i*110
        pts=[(100+500*t/200, y+30-28*m.cos(m.pi*k*t/200*1)) for t in range(201)]
        d.poly(pts,stroke='#2244ff' if i<2 else '#ccc',sw=2,close=False); d.text(640,y+35,l,12,'start')
    d.text(900,200,'SMOOTH AREAS NEED\nONLY THE SLOW WAVES',12)
    d.text(600,420,'JPEG DOES THIS TO EVERY 8x8 BLOCK. MP3 AND AAC DO IT TO SLICES OF SOUND.',12)
    F['dct']=d
    # 46 kolmogorov
    d=D(1200,430); d.title('KOLMOGOROV COMPLEXITY: THE SHORTEST PROGRAM THAT MAKES IT')
    d.box(100,90,440,100,'3.14159265358979323846...\n(A MILLION DIGITS)',GREY,13); d.text(320,230,'LOOKS RANDOM. ZIP CAN\'T SHRINK IT.',11)
    d.arrow(560,140,660,140); d.box(670,90,430,100,'A FEW LINES OF CODE\nTHAT COMPUTE PI',LGREEN,13); d.text(885,230,'TINY. TRUE COMPLEXITY IS TINY.',11)
    d.text(600,330,'THIS NUMBER IS PROVABLY IMPOSSIBLE TO COMPUTE IN GENERAL',13)
    d.text(600,365,'SO THERE IS NO PERFECT COMPRESSOR AND WE NEVER KNOW HOW CLOSE WE ARE',12)
    F['kolm']=d
    return F
