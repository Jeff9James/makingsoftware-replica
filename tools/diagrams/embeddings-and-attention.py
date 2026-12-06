from dg import *
import math as m, random
B='#2244ff'
def softmax(v):
    e=[m.exp(x) for x in v]; s=sum(e); return [x/s for x in e]
def heat(d,x,y,labels,M,cs=70,fn=None,mask=False):
    n=len(labels)
    for i,l in enumerate(labels):
        d.text(x-12,y+i*cs+cs/2+4,l,12,'end'); d.text(x+i*cs+cs/2,y-10,l,11)
    for i in range(n):
        for j in range(len(M[i])):
            v=M[i][j]
            f=lerp_hex('#FFFFFF','#4466FF',min(1,v)) if v is not None else '#DDD'
            d.rect(x+j*cs,y+i*cs,cs,cs,f,BLACK,1)
            if v is not None: d.text(x+j*cs+cs/2,y+i*cs+cs/2+4,'%.2f'%v,11,fill='#fff' if v>0.55 else '#000')
            else: d.text(x+j*cs+cs/2,y+i*cs+cs/2+4,'X',12)
def figs():
    F={}
    # ids
    d=D(1200,380); d.title('GIVING EVERY WORD AN ID DOES NOT WORK')
    d.table(150,80,[['WORD','ID'],['the','1'],['cat','2'],['sat','3'],['dog','4']],[300,200],46,14)
    d.text(760,150,'IS sat THREE TIMES\nBIGGER THAN the?\nIS cat CLOSER TO sat\nTHAN TO dog?',13,'start'); d.text(760,260,'IDS IMPLY AN ORDER\nAND SIZES THAT DO\nNOT MEAN ANYTHING.',13,'start')
    F['ids']=d
    # one-hot
    d=D(1200,420); d.title('ONE-HOT ENCODING')
    words=['the','cat','sat','dog']
    for i,w in enumerate(words):
        y=90+i*70; d.text(130,y+28,w,14,'end')
        for j in range(10): d.box(150+j*60,y,56,50,'1' if j==i else '0',YELLOW if j==i else WHITE,14)
        d.text(790,y+28,'... 50,000 ENTRIES',11,'start')
    d.text(600,390,'NO WORD IS BIGGER THAN ANOTHER, BUT EVERY PAIR IS EQUALLY UNRELATED.',12)
    F['onehot']=d
    # BPE
    d=D(1200,520); d.title('BYTE PAIR ENCODING BUILDS A VOCABULARY')
    steps=[('START','t h e _ c a t _ t h e _ h a t'),('MERGE t+h','th e _ c a t _ th e _ h a t'),('MERGE th+e','the _ c a t _ the _ h a t'),('MERGE a+t','the _ c at _ the _ h at'),('MERGE c+at','the _ cat _ the _ h at')]
    for i,(a,b) in enumerate(steps):
        y=80+i*70; d.box(80,y,240,50,a,LBLUE if i else GREY,13); d.box(340,y,780,50,b,WHITE,15)
    d.text(600,460,'REPEAT: MERGE THE MOST FREQUENT NEIGHBOURING PAIR INTO A NEW TOKEN.',12)
    F['bpe']=d
    # token examples
    d=D(1200,400); d.title('TOKENS IN PRACTICE')
    ex=[('unbelievably',['un','believ','ably']),('the',['the']),('Hollick',['Hol','lick']),('tokenisation',['token','isation'])]
    for i,(w,t) in enumerate(ex):
        y=90+i*70; d.text(80,y+30,w,15,'start'); d.arrow(300,y+25,370,y+25); x=390
        for k,tk in enumerate(t): ww=len(tk)*24+40; d.box(x,y,ww,50,tk,[LBLUE,LCYAN,LGREEN][k%3],15); x+=ww+6
    d.text(600,380,'30,000 TO 200,000 TOKENS. ROUGHLY 1.3 TOKENS PER ENGLISH WORD.',12)
    F['tokex']=d
    # embedding table
    d=D(1200,520); d.title('THE EMBEDDING TABLE')
    rows=[['TOKEN','ID','VECTOR (d = 768)'],['the','0','[ 0.12, -0.40, 0.03, ... ]'],['cat','1','[ -0.51, 0.22, 0.77, ... ]'],['sat','2','[ 0.04, 0.19, -0.33, ... ]'],['...','...','...'],['zebra','49999','[ 0.61, -0.08, 0.15, ... ]']]
    d.table(100,80,rows,[220,180,600],58,14)
    d.text(600,470,'LOOKING UP A TOKEN IS JUST READING ITS ROW. THE ROWS ARE WEIGHTS: TRAINING TUNES THEM.',12)
    F['embtable']=d
    # embedding learning
    d=D(1200,440); d.title('EMBEDDINGS START RANDOM AND SETTLE INTO MEANING')
    random.seed(2)
    for k,nm in enumerate(['BEFORE TRAINING','AFTER TRAINING']):
        x=60+k*580; d.rect(x,80,500,300,WHITE)
        if k==0:
            for lab in ['cat','dog','kitten','Tuesday','Friday','car']: d.circle(x+40+random.random()*420,110+random.random()*240,6,YELLOW); 
        else:
            for cx,cy,labs in [(150,150,['cat','dog','kitten']),(380,140,['Tue','Fri','Wed']),(300,300,['car','truck'])]:
                for i,l in enumerate(labs): d.circle(x+cx+i*22%40,cy+i*28,6,YELLOW); d.text(x+cx+30+i*22%40,cy+i*28+4,l,10,'start')
        d.text(x+250,410,nm,13)
    F['embtrain']=d
    # semantic map
    d=D(1200,520); d.title('A MAP OF MEANING')
    d.rect(80,70,1040,400,WHITE)
    for (cx,cy,col,labs) in [(250,180,LBLUE,['cat','kitten','dog','puppy']),(800,160,LGREEN,['Monday','Tuesday','Wednesday']),(560,380,LPINK,['paris','rome','london']),(250,380,YELLOW,['run','walk','jump'])]:
        d.circle(cx,cy,95,col,'#aaa',1,dash='5 4')
        for i,l in enumerate(labs): d.text(cx+(i%2*90-45),cy+(i//2*50-15),l,13)
    d.text(600,495,'SIMILAR MEANING = NEARBY POINTS (SHOWN IN 2D, REALLY 768+ DIMENSIONS)',12)
    F['semmap']=d
    # king queen
    d=D(1200,520); d.title('king - man + woman = queen')
    pts={'man':(250,380),'woman':(350,200),'king':(650,400),'queen':(750,220)}
    for k,(x,y) in pts.items(): d.circle(x,y,9,YELLOW); d.text(x+14,y+4,k,15,'start')
    d.arrow(250,380,345,208,stroke='#118811',sw=3); d.arrow(650,400,745,228,stroke='#118811',sw=3)
    d.text(130,300,'"MALE TO\nFEMALE"',12,'end',fill='#118811')
    d.arrow(250,380,642,400,stroke=B,sw=3); d.arrow(350,200,742,220,stroke=B,sw=3)
    d.text(450,430,'"ORDINARY PERSON TO ROYAL"',12,fill=B)
    d.text(900,300,'THE SAME ARROW\nFITS BOTH PAIRS.\nNOBODY TAUGHT IT.',13,'start')
    F['kingqueen']=d
    # analogies
    d=D(1200,380); d.title('DIRECTIONS CARRY IDEAS')
    d.table(120,80,[['A','-  B','+  C','=  CLOSEST WORD'],['king','man','woman','queen'],['Paris','France','Italy','Rome'],['walking','walk','swim','swimming']],[240,220,220,300],62,14)
    F['analogy']=d
    # dot product
    d=D(1200,460); d.title('THE DOT PRODUCT MEASURES ALIGNMENT')
    for k,(ang,lab,v) in enumerate([(0,'SAME DIRECTION','LARGE POSITIVE'),(90,'AT RIGHT ANGLES','ZERO'),(180,'OPPOSITE','NEGATIVE')]):
        cx=200+k*400; cy=230
        d.arrow(cx,cy,cx+110,cy,sw=3,stroke=B); a=m.radians(ang); d.arrow(cx,cy,cx+110*m.cos(a),cy-110*m.sin(a)+(0 if ang!=0 else -0)+(0 if ang!=0 else 20)*0,sw=3,stroke='#d33')
        d.text(cx,330,lab,13); d.text(cx,360,v,13)
    F['dot']=d
    # cosine
    d=D(1200,380); d.title('DOT PRODUCT FORMULA, THEN COSINE')
    d.box(120,90,960,60,'a . b  =  a1 b1 + a2 b2 + a3 b3 + ...',YELLOW,18)
    d.box(120,180,960,60,'cosine similarity  =  a . b  /  ( |a| x |b| )     (-1 TO +1)',LGREEN,16)
    d.text(600,300,'DIVIDING BY THE LENGTHS KEEPS ONLY THE DIRECTION: PURE SIMILARITY.',12)
    F['cosine']=d
    # semantic search
    d=D(1200,420); d.title('SEARCH BY MEANING')
    d.box(60,160,200,70,'QUERY:\n"CHEAP FLIGHTS"',LBLUE,12); d.arrow(270,195,350,195); d.box(360,160,150,70,'EMBED',YELLOW,13); d.arrow(520,195,600,195)
    for i,(t,s) in enumerate([('"LOW-COST AIRLINES"','0.91'),('"DISCOUNT AIR TRAVEL"','0.88'),('"BAKING SOURDOUGH"','0.07')]):
        d.box(610,90+i*85,330,60,t,LGREEN if i<2 else GREY,12); d.box(950,90+i*85,110,60,s,WHITE,13)
    d.text(600,370,'RANKED BY DOT PRODUCT. NO SHARED KEYWORDS NEEDED.',12)
    F['search']=d
    # bank
    d=D(1200,420); d.title('ONE WORD, ONE ROW, TWO MEANINGS')
    d.box(440,60,320,60,'bank  =  [ 0.31, -0.12, ... ]',YELLOW,13)
    d.arrow(520,125,300,200); d.arrow(680,125,900,200)
    d.box(100,210,400,70,'SHE SAT ON THE RIVER BANK',LBLUE,14); d.box(700,210,400,70,'SHE PAID CASH AT THE BANK',LGREEN,14)
    d.text(600,350,'THE LOOKUP IGNORES THE SURROUNDINGS. WE NEED EACH WORD TO LOOK AT ITS NEIGHBOURS.',12)
    F['bank']=d
    # context update
    d=D(1200,400); d.title('CONTEXT TURNS A GENERIC VECTOR INTO A SPECIFIC ONE')
    d.box(60,80,240,60,'bank (GENERIC)',GREY,13); d.arrow(310,110,400,110); d.box(410,80,220,60,'+ "river"',LBLUE,13); d.arrow(640,110,730,110); d.box(740,80,300,60,'bank (RIVERSIDE)',LGREEN,13)
    d.box(60,200,240,60,'bank (GENERIC)',GREY,13); d.arrow(310,230,400,230); d.box(410,200,220,60,'+ "cash"',LBLUE,13); d.arrow(640,230,730,230); d.box(740,200,300,60,'bank (MONEY)',LPINK,13)
    F['ctx']=d
    # it -> animal
    d=D(1200,460); d.title('WHAT DOES "it" REFER TO?')
    ws=['the','animal','didn\'t','cross','the','street','because','it','was','too','tired']
    for i,w in enumerate(ws): d.box(30+i*104,300,98,50,w,YELLOW if w=='it' else WHITE,12)
    cx=30+7*104+49
    for i,v in [(1,0.62),(5,0.2),(3,0.05),(10,0.1)]:
        x=30+i*104+49; d.path('M %d 296 Q %d %d %d 296'%(cx,(cx+x)/2,296-abs(cx-x)*0.45,x),sw=1+v*8,stroke='#2244ff')
    d.text(600,60,'it LOOKS BACK. animal GETS THE MOST ATTENTION.',13)
    d.text(600,420,'LINE THICKNESS = ATTENTION WEIGHT',12)
    F['itanimal']=d
    # QKV
    d=D(1200,460); d.title('QUERY, KEY AND VALUE')
    d.box(80,100,320,100,'QUERY\nWHAT AM I LOOKING FOR?',LBLUE,13); d.box(440,100,320,100,'KEY\nWHAT DO I OFFER?',LGREEN,13); d.box(800,100,320,100,'VALUE\nTHE CONTENT I HAND OVER',YELLOW,13)
    d.text(240,250,'it: "A SINGULAR LIVING NOUN"',12); d.text(600,250,'animal: "I AM ONE"',12); d.text(960,250,'animal: ITS MEANING',12)
    d.text(600,340,'LIBRARY: THE QUERY IS YOUR SEARCH, THE KEY IS THE CARD CATALOGUE LABEL,',12); d.text(600,370,'THE VALUE IS THE BOOK ITSELF.',12)
    F['qkv']=d
    # projections
    d=D(1200,460); d.title('THREE LEARNED MATRICES MAKE Q, K AND V')
    d.box(60,170,200,80,'EMBEDDING',LCYAN,14)
    for i,(a,b,c) in enumerate([('W_Q','QUERY',LBLUE),('W_K','KEY',LGREEN),('W_V','VALUE',YELLOW)]):
        y=60+i*130; d.arrow(265,210,420,y+35); d.box(430,y,160,70,a,WHITE,14); d.arrow(595,y+35,700,y+35); d.box(710,y,200,70,b,c,14)
    d.text(1030,230,'LEARNED\nBY GRADIENT\nDESCENT',13)
    F['proj']=d
    # four steps
    d=D(1200,420); d.title('ATTENTION IN FOUR STEPS')
    d.flow(30,110,['1 SCORE\nq . k FOR EVERY\nTOKEN','2 SCALE\n/ sqrt(d)','3 SOFTMAX\nWEIGHTS SUM TO 1','4 BLEND\nSUM OF weight x value'],255,120,40,[LBLUE,LCYAN,YELLOW,LGREEN],12)
    d.text(600,310,'Attention(Q, K, V) = softmax( Q Kt / sqrt(d) ) V',16)
    F['four']=d
    # worked example
    d=D(1200,540); d.title('A WORKED EXAMPLE FOR THE WORD "it"')
    toks=['the','animal','street','it']; sc=[0.4,3.1,1.2,1.0]; w=softmax([s/1 for s in sc])
    d.text(240,70,'TOKEN',13); d.text(420,70,'SCORE q.k',13); d.text(620,70,'AFTER SOFTMAX',13); d.text(860,70,'BAR',13)
    for i,t in enumerate(toks):
        y=100+i*80; d.box(150,y,180,56,t,WHITE,15); d.box(340,y,160,56,'%.1f'%sc[i],LBLUE,15); d.box(520,y,200,56,'%.2f'%w[i],YELLOW,15); d.rect(750,y+10,330*w[i],36,B)
    d.text(600,450,'NEW it = %.2f x value(the) + %.2f x value(animal) + ...'%(w[0],w[1]),13)
    d.text(600,485,'MOSTLY animal, WITH A LITTLE OF THE OTHERS.',12)
    F['worked']=d
    # scale
    d=D(1200,420); d.title('WHY DIVIDE BY sqrt(d)?')
    for k,(nm,sc) in enumerate([('WITHOUT: SCORES GROW WITH d',[12,40,-8,5]),('WITH: SCORES STAY MODEST',[1.5,5,-1,0.6])]):
        x=60+k*580; p=softmax(sc); d.text(x+250,70,nm,13)
        for i,v in enumerate(p): d.rect(x+60+i*110,330-220*v,80,220*v,B if k==0 else '#118811'); d.text(x+100+i*110,350,'%.2f'%v,11)
    d.text(600,400,'HUGE SCORES MAKE SOFTMAX ALL-OR-NOTHING, WHERE THE SLOPE IS ZERO AND LEARNING STALLS.',12)
    F['scale']=d
    # heatmap
    d=D(1200,480); d.title('ATTENTION AS A GRID: EACH ROW SUMS TO 1')
    labs=['the','animal','didn\'t','cross','it']
    M=[[1,0,0,0,0],[0.1,0.9,0,0,0],[0.1,0.6,0.3,0,0],[0.05,0.5,0.2,0.25,0],[0.02,0.71,0.03,0.12,0.12]]
    heat(d,300,90,labs,M,70)
    d.text(900,200,'ROW = THE TOKEN LOOKING.\nCOLUMN = THE TOKEN LOOKED AT.\n\nROW it: 71% ON animal.',13,'start')
    F['heat']=d
    # patterns
    d=D(1200,420); d.title('DIFFERENT HEADS, DIFFERENT PATTERNS')
    n=6
    pat=[('PREVIOUS WORD',lambda i,j:1 if j==i-1 or (i==0 and j==0) else 0),('SAME WORD',lambda i,j:1 if i==j else 0),('FIRST WORD',lambda i,j:1 if j==0 else 0)]
    for k,(nm,fn) in enumerate(pat):
        x=60+k*390; d.text(x+120,70,nm,13)
        for i in range(n):
            for j in range(n): d.rect(x+j*40,90+i*40,40,40,'#4466FF' if fn(i,j) else WHITE,'#888',1)
    d.text(600,390,'REAL HEADS ARE MESSIER. THESE ARE THE TIDY ONES PEOPLE FOUND.',12)
    F['patterns']=d
    # multihead
    d=D(1200,520); d.title('MULTI-HEAD ATTENTION')
    d.box(60,210,160,80,'INPUT\nVECTORS',LCYAN,13)
    for i,nm in enumerate(['HEAD 1: WHO IS TIRED?','HEAD 2: WHICH NOUN IS it?','HEAD 3: WHAT IS THE VERB?','...']):
        y=60+i*100; d.arrow(225,250,330,y+30); d.box(340,y,330,60,nm,[LBLUE,LGREEN,YELLOW,WHITE][i],12); d.arrow(675,y+30,780,250)
    d.box(790,210,160,80,'CONCATENATE\nAND MIX',LPINK,12); d.arrow(955,250,1040,250); d.box(1045,210,110,80,'OUT',LGREEN,13)
    d.text(600,490,'32 TO 96 HEADS, EACH WITH ITS OWN W_Q, W_K, W_V. THEY RUN IN PARALLEL.',12)
    F['heads']=d
    # order
    d=D(1200,380); d.title('ATTENTION ALONE CANNOT TELL ORDER')
    d.box(100,90,440,70,'THE DOG BIT THE MAN',LBLUE,16); d.box(660,90,440,70,'THE MAN BIT THE DOG',LBLUE,16)
    d.text(600,125,'=',30)
    d.text(600,230,'SAME TOKENS, SAME SCORES. WITHOUT POSITION INFORMATION THE MODEL CANNOT SEE THE DIFFERENCE.',12)
    F['order']=d
    # positional encoding
    d=D(1200,460); d.title('POSITIONAL ENCODING: WAVES OF DIFFERENT SPEEDS')
    for k,fq in enumerate([1,2,4,8]):
        y=70+k*80; d.text(70,y+34,'dim %d'%(k*2),11,'end'); d.plot(90,y,700,60,lambda t,f=fq:m.sin(t*f),0,6.5,-1.1,1.1,n=300,stroke=B,sw=2)
    for p in [1,2,3]: d.line(90+p*700/6.5,60,90+p*700/6.5,390,dash='4 4',stroke='#d33')
    d.text(900,200,'EACH POSITION IS A COLUMN\nREAD ACROSS ALL THE WAVES.\nNO TWO COLUMNS ARE ALIKE.\nTHIS IS ADDED TO THE\nTOKEN EMBEDDING.',13,'start')
    F['posenc']=d
    # add position
    d=D(1200,360); d.title('POSITION IS ADDED TO THE EMBEDDING')
    d.box(80,100,300,70,'TOKEN EMBEDDING\nOF "dog"',LCYAN,13); d.text(420,135,'+',28); d.box(460,100,300,70,'POSITION VECTOR\nFOR SLOT 2',YELLOW,13); d.text(800,135,'=',28); d.box(840,100,280,70,'dog, AT POSITION 2',LGREEN,13)
    F['addpos']=d
    # causal mask
    d=D(1200,500); d.title('THE CAUSAL MASK')
    labs=['the','cat','sat','on']
    M=[[1 if j<=i else None for j in range(4)] for i in range(4)]
    for i in range(4):
        for j in range(4): M[i][j]= (0.25 if M[i][j] else None)
    heat(d,160,100,labs,M,80)
    d.text(780,200,'X = SCORE SET TO MINUS INFINITY,\nSO ITS WEIGHT AFTER SOFTMAX\nIS EXACTLY ZERO.',13,'start'); d.text(780,310,'EACH WORD SEES ONLY THE\nPAST AND ITSELF.',13,'start')
    F['mask']=d
    # mask effect on softmax
    d=D(1200,420); d.title('MASKING INSIDE THE SOFTMAX')
    d.flow(40,120,['SCORES\n2.0  1.0  0.5  3.0','ADD MASK\n2.0  1.0  -inf  -inf','SOFTMAX\n0.73  0.27  0  0'],330,110,60,[LBLUE,YELLOW,LGREEN],13)
    d.text(600,300,'(ROW FOR THE SECOND TOKEN SHOWN. e^-inf = 0.)',12)
    F['maskmath']=d
    # training parallel
    d=D(1200,480); d.title('ONE SENTENCE, MANY PREDICTION PROBLEMS')
    rows=[['MODEL SEES','MUST PREDICT'],['the','cat'],['the cat','sat'],['the cat sat','on'],['the cat sat on','the'],['the cat sat on the','mat']]
    d.table(200,70,rows,[400,300],60,14,fills=lambda r,c:LGREEN if c==1 and r>0 else WHITE)
    d.text(600,450,'1,000 TOKENS = 1,000 LESSONS. THE MASK LETS ALL OF THEM RUN IN ONE PASS.',12)
    F['parallel']=d
    # block
    d=D(1200,640); d.title('ONE TRANSFORMER BLOCK')
    d.box(430,540,340,50,'INPUT VECTORS',LCYAN,14)
    d.arrow(600,535,600,490); d.box(430,420,340,70,'ATTENTION\nTOKENS EXCHANGE INFORMATION',LBLUE,12)
    d.arrow(600,415,600,375); d.box(470,340,260,34,'ADD INPUT + NORMALISE',GREY,11)
    d.arrow(600,335,600,290); d.box(430,220,340,70,'FEED-FORWARD\nEACH TOKEN, ON ITS OWN',YELLOW,12)
    d.arrow(600,215,600,175); d.box(470,140,260,34,'ADD INPUT + NORMALISE',GREY,11)
    d.arrow(600,135,600,90); d.text(600,75,'NEXT BLOCK',13)
    d.path('M 420 565 L 340 565 L 340 357 L 465 357',stroke='#d33',sw=2,arrow=True); d.text(330,460,'RESIDUAL\nSKIP',11,'end',fill='#d33')
    d.path('M 780 245 L 860 245 L 860 157 L 735 157',stroke='#d33',sw=2) if False else None
    F['block']=d
    # stack
    d=D(1200,540); d.title('THE STACK: BLOCKS ON BLOCKS')
    for i in range(6):
        y=70+i*70; d.box(300,y,420,56,'BLOCK %d'%(6-i) if i<5 else 'BLOCK 1',[LGREEN,LGREEN,LBLUE,LBLUE,LCYAN,LCYAN][i],14)
    d.text(760,100,'32 BLOCKS (MID-SIZED)\nOVER 100 (LARGEST)',12,'start'); d.text(760,250,'EARLY: SPELLING, SYNTAX',12,'start'); d.text(760,400,'LATE: ABSTRACT MEANING, FACTS',12,'start')
    d.arrow(240,470,240,100,sw=2); d.text(230,300,'VECTOR REFINED\nAT EACH LAYER',11,'end')
    F['stack']=d
    # final step
    d=D(1200,500); d.title('FROM A VECTOR TO A WORD')
    d.box(60,200,240,80,'LAST TOKEN\'S VECTOR',LCYAN,13); d.arrow(305,240,400,240); d.box(410,200,200,80,'x UNEMBEDDING\n(VOCAB SIZE)',YELLOW,12); d.arrow(615,240,700,240); d.box(710,200,130,80,'SOFTMAX',LBLUE,13)
    for i,(t,p) in enumerate([('" Paris"',92),('" a"',2),('" the"',1)]): d.arrow(845,240,900,115+i*70+...if False else 120+i*70); d.box(905,95+i*70,170,50,t,LGREEN if i==0 else WHITE,13); d.rect(1080,100+i*70,max(3,p*0.6),40,B); d.text(1088+p*0.6,125+i*70,'%d%%'%p,11,'start')
    d.text(500,400,'"THE CAPITAL OF FRANCE IS"',14)
    F['final']=d
    # temperature
    d=D(1200,460); d.title('TEMPERATURE')
    toks=['Paris','a','the','Lyon']; base=[4.0,1.0,0.5,0.8]
    for k,(T,nm) in enumerate([(0.3,'LOW (0.3): ALMOST ALWAYS PARIS'),(1.0,'NORMAL (1.0)'),(2.0,'HIGH (2.0): FLATTER, MORE RISKY')]):
        x=40+k*390; p=softmax([b/T for b in base]); d.text(x+170,70,nm,12)
        for i,v in enumerate(p): d.rect(x+20+i*80,340-240*v,60,240*v,B); d.text(x+50+i*80,360,toks[i],11); d.text(x+50+i*80,330-240*v,'%.0f%%'%(v*100),10)
    F['temp']=d
    # kv cache
    d=D(1200,460); d.title('THE KV CACHE')
    d.table(100,80,[['STEP','NEW TOKEN','COMPUTE','REUSE FROM CACHE'],['1','the','q, k, v','-'],['2','cat','q, k, v','k, v of: the'],['3','sat','q, k, v','k, v of: the, cat'],['4','on','q, k, v','k, v of: the, cat, sat']],[140,220,260,400],62,14,fills=lambda r,c:LGREEN if c==3 and r>1 else WHITE)
    d.text(600,420,'EARLIER KEYS AND VALUES NEVER CHANGE, SO KEEP THEM IN MEMORY.',12)
    F['kv']=d
    # training stages
    d=D(1200,400); d.title('FROM PREDICTOR TO ASSISTANT')
    d.flow(30,110,['PRE-TRAINING\nPREDICT THE NEXT\nTOKEN OF INTERNET TEXT','FINE-TUNING\nEXAMPLES OF GOOD\nCONVERSATIONS','FEEDBACK\nPEOPLE RATE\nREPLIES','ASSISTANT'],255,120,40,[LBLUE,LCYAN,YELLOW,LGREEN],11)
    d.text(600,310,'A BASE MODEL IS AN AUTOCOMPLETE. THE LATER STAGES TEACH IT TO ANSWER.',12)
    F['stages']=d
    # recap
    d=D(1200,520); d.title('THE WHOLE SERIES IN FIVE LINES')
    rows=[('NEURON','A WEIGHTED SUM'),('NETWORK','LAYERS OF THEM'),('LEARNING','NUDGING WEIGHTS DOWNHILL'),('ATTENTION','A DOT PRODUCT, THEN A SOFTMAX'),('EMBEDDING','POINTS IN A SPACE OF MEANING')]
    for i,(a,b) in enumerate(rows): d.box(200,80+i*78,260,62,a,[LBLUE,LCYAN,YELLOW,LGREEN,LPINK][i],14); d.box(480,80+i*78,520,62,b,WHITE,14)
    F['recap']=d
    return F
