from dg import *
import math as m, random
B='#2244ff'
L={'0':'0001101','1':'0011001','2':'0010011','3':'0111101','4':'0100011','5':'0110001','6':'0101111','7':'0111011','8':'0110111','9':'0001011'}
R={k:''.join('1' if c=='0' else '0' for c in v) for k,v in L.items()}
CODE='036000291452'
def upc_bits(code=CODE):
    return '101'+''.join(L[c] for c in code[:6])+'01010'+''.join(R[c] for c in code[6:])+'101'
def bars(d,x,y,w,h,bits,mod,colors=None):
    for i,b in enumerate(bits):
        if b=='1': d.rect(x+i*mod,y,mod+0.3,h,(colors[i] if colors else BLACK),'none',0)
# QR v1 skeleton
S=21
def skeleton():
    g=[[None]*S for _ in range(S)]
    def finder(r0,c0):
        for r in range(-1,8):
            for c in range(-1,8):
                rr,cc=r0+r,c0+c
                if 0<=rr<S and 0<=cc<S:
                    if r in(-1,7) or c in(-1,7): g[rr][cc]='sep'
                    else:
                        ring=max(abs(r-3),abs(c-3))
                        g[rr][cc]='dark' if ring in(0,1,3) else 'light'
    finder(0,0); finder(0,S-7); finder(S-7,0)
    for i in range(8,S-8):
        g[6][i]='tdark' if i%2==0 else 'tlight'; g[i][6]='tdark' if i%2==0 else 'tlight'
    g[S-8][8]='dark'
    for i in range(9):
        if g[8][i] is None: g[8][i]='fmt'
        if g[i][8] is None: g[i][8]='fmt'
    for i in range(8):
        if g[8][S-1-i] is None: g[8][S-1-i]='fmt'
        if g[S-1-i][8] is None and S-1-i!=S-8: g[S-1-i][8]='fmt'
    return g
COL={'dark':'#111','light':'#fff','sep':'#fff','tdark':'#2244ff','tlight':'#dde4ff','fmt':'#FF9A9A',None:'#eee'}
def draw_qr(d,x,y,cell,g,datafn=None,stroke='#ccc'):
    for r in range(S):
        for c in range(S):
            v=g[r][c]
            if v is None and datafn: col='#111' if datafn(r,c) else '#fff'
            else: col=COL[v]
            d.rect(x+c*cell,y+r*cell,cell,cell,col,stroke,0.5)
    d.rect(x,y,S*cell,S*cell,'none',BLACK,1.5)
def rnd(seed):
    random.seed(seed); t={}
    return lambda r,c: t.setdefault((r,c),random.random()<0.5)
MASKS=[lambda i,j:(i+j)%2==0,lambda i,j:i%2==0,lambda i,j:j%3==0,lambda i,j:(i+j)%3==0,lambda i,j:(i//2+j//3)%2==0,lambda i,j:(i*j)%2+(i*j)%3==0,lambda i,j:((i*j)%2+(i*j)%3)%2==0,lambda i,j:((i+j)%2+(i*j)%3)%2==0]
def figs():
    F={}
    bits=upc_bits()
    # 1 strip
    d=D(1200,520); d.title('THE ANATOMY OF A UPC-A BARCODE: 036000291452')
    mod=8; x0=140
    bars(d,x0,100,0,250,bits,mod)
    d.text(x0-60,230,'QUIET\nZONE',10); d.text(x0+95*mod+60,230,'QUIET\nZONE',10)
    for a,b,lab,col in [(0,3,'GUARD',PINK),(3,45,'6 DIGITS (LEFT)',LBLUE),(45,50,'CENTER',PINK),(50,92,'6 DIGITS (RIGHT, INVERTED)',LGREEN),(92,95,'GUARD',PINK)]:
        d.rect(x0+a*mod,370,(b-a)*mod,30,col); d.text(x0+(a+b)/2*mod,390,lab if b-a>8 else '',10)
    d.text(x0+1.5*mod,425,'101',10); d.text(x0+47.5*mod,425,'01010',10); d.text(x0+93.5*mod,425,'101',10)
    d.text(600,470,'3 + 42 + 5 + 42 + 3 = 95 MODULES. EACH DIGIT IS 7 MODULES WIDE.',12)
    F['strip']=d
    # 2 digit table
    d=D(1200,560); d.title('EVERY DIGIT HAS A 7-MODULE PATTERN')
    d.text(200,70,'DIGIT',12); d.text(500,70,'LEFT SIDE',12); d.text(850,70,'RIGHT SIDE (INVERTED)',12)
    for i,k in enumerate('0123456789'):
        y=90+i*45; d.text(200,y+22,k,15)
        bars(d,430,y,0,34,L[k],10); d.rect(430,y,70,34,'none','#aaa',1); d.text(540,y+22,L[k],11,'start')
        bars(d,780,y,0,34,R[k],10); d.rect(780,y,70,34,'none','#aaa',1); d.text(890,y+22,R[k],11,'start')
    F['digits']=d
    # 3 widths
    d=D(1200,420); d.title('FOUR POSSIBLE WIDTHS, BECAUSE EACH DIGIT HAS 2 BARS AND 2 GAPS')
    for k,(dg_,y) in enumerate([('3',90),('8',200)]):
        b=L[dg_]; bars(d,200,y,0,70,b,40)
        d.rect(200,y,280,70,'none','#888',1); d.text(540,y+40,'%s  =  %s'%(dg_,b),14,'start')
        runs=[];cur=b[0];n=1
        for c in b[1:]:
            if c==cur: n+=1
            else: runs.append((cur,n)); cur=c;n=1
        runs.append((cur,n)); d.text(540,y+65,'RUNS: '+', '.join('%s x%d'%r for r in runs),11,'start')
    d.text(600,360,'NO RUN IS LONGER THAN 4 MODULES, SO A BAR IS 1x, 2x, 3x OR 4x THE THINNEST.',12)
    F['widths']=d
    # 4 check digit
    d=D(1200,500); d.title('THE CHECK DIGIT')
    ds=CODE
    for i,c in enumerate(ds[:11]): d.box(80+i*80,90,70,60,c,YELLOW if i%2==0 else WHITE,18)
    d.box(80+11*80,90,70,60,ds[11],LGREEN,18); d.text(80+11*80+35,175,'CHECK',11)
    d.text(600,230,'ODD POSITIONS: 0 + 6 + 0 + 2 + 1 + 5 = 14,   x 3 = 42',14); d.text(600,265,'EVEN POSITIONS: 3 + 0 + 0 + 9 + 4 = 16',14); d.text(600,300,'42 + 16 = 58',14); d.text(600,340,'CHECK = (10 - 58 mod 10) mod 10 = 2',16)
    d.text(600,410,'ONE MISREAD DIGIT CHANGES THE SUM, SO THE SCANNER REJECTS THE READ INSTEAD OF GUESSING.',12)
    F['check']=d
    # 5 scan signal
    d=D(1200,460); d.title('WHAT THE SCANNER SENSES: LIGHT BOUNCING BACK')
    seg=bits[:40]
    bars(d,120,90,0,70,seg,26)
    for i,b in enumerate(seg):
        yv=240 if b=='0' else 330
        if i: d.line(120+i*26,240 if seg[i-1]=='0' else 330,120+i*26,yv,stroke=B,sw=2)
        d.line(120+i*26,yv,120+(i+1)*26,yv,stroke=B,sw=2)
    d.text(90,245,'HIGH',10,'end'); d.text(90,335,'LOW',10,'end')
    d.text(600,400,'WHITE REFLECTS THE LASER (HIGH SIGNAL). BLACK ABSORBS IT (LOW). THE SCANNER SEES A SQUARE WAVE.',12)
    F['signal']=d
    # 6 guard calibration
    d=D(1200,420); d.title('THE GUARD TELLS THE SCANNER HOW BIG ONE MODULE IS')
    for mod_,y,nm in [(8,90,'CLOSE: WIDE MODULES'),(4,230,'FAR AWAY: NARROW MODULES')]:
        bars(d,100,y,0,80,'101'+L['3'],mod_)
        d.brace(100,100+3*mod_,y+95,'1 MODULE x 3',True) if False else None
        d.text(100+5*mod_,y+105,'GUARD = 3 MODULES: 1 BAR, 1 GAP, 1 BAR',10,'start') ; d.text(700,y+40,nm,12,'start')
    d.text(600,390,'MEASURE THE GUARD, DIVIDE BY 3, AND YOU KNOW THE UNIT FOR THE REST OF THE CODE.',12)
    F['guardcal']=d
    # 7 inversion
    d=D(1200,420); d.title('LEFT AND RIGHT HALVES USE OPPOSITE POLARITY')
    d.text(300,80,'LEFT DIGIT 3',12); bars(d,200,100,0,70,L['3'],20); d.rect(200,100,140,70,'none','#aaa',1)
    d.text(800,80,'RIGHT DIGIT 3',12); bars(d,700,100,0,70,R['3'],20); d.rect(700,100,140,70,'none','#aaa',1)
    d.text(600,260,'UPSIDE DOWN, A LEFT DIGIT READS AS A RIGHT DIGIT PATTERN.',13); d.text(600,300,'SO A SCANNER CAN DETECT AN UPSIDE-DOWN CODE AND JUST REVERSE THE READ.',13)
    F['invert']=d
    # 8 quiet zone
    d=D(1200,400); d.title('THE QUIET ZONE')
    d.rect(120,100,960,180,'#fff'); bars(d,360,120,0,140,bits[:60],7)
    d.rect(120,100,240,180,LRED,'none',0); d.text(240,190,'BLANK\nMARGIN',12)
    d.text(600,340,'WITHOUT BLANK SPACE BEFORE THE FIRST BAR, THE SCANNER CANNOT TELL WHERE THE CODE STARTS.',12)
    F['quiet']=d
    # 9 1D redundancy
    d=D(1200,420); d.title('A 1D CODE REPEATS ITSELF VERTICALLY')
    bars(d,200,90,0,200,bits[:70],10)
    for y in [120,190,260]: d.line(190,y,910,y,stroke='#d33',sw=2,dash='6 4')
    d.text(1000,190,'EVERY HORIZONTAL\nSLICE HAS THE\nSAME DATA',12,'start')
    d.text(600,360,'DAMAGE ONE SLICE AND ANOTHER STILL READS. THE HEIGHT IS FREE REDUNDANCY.',12)
    F['redund']=d
    # 10 compare
    d=D(1200,420); d.title('1D VERSUS 2D')
    d.table(100,70,[['','UPC BARCODE','QR CODE'],['DIRECTIONS USED','1','2'],['CAPACITY','12 DIGITS','UP TO ~7,000 DIGITS'],['ERROR CORRECTION','CHECK DIGIT: DETECTS','REED-SOLOMON: FIXES'],['ORIENTATION','ROUGHLY ALIGNED','ANY ANGLE']],[300,380,420],62,13)
    F['compare']=d
    # 11 QR anatomy
    d=D(1200,560); d.title('THE ANATOMY OF A QR CODE (VERSION 1, 21 x 21 MODULES)')
    g=skeleton(); draw_qr(d,100,70,22,g,rnd(1))
    lab=[('FINDER PATTERNS (3)','#111'),('TIMING STRIPS','#2244ff'),('FORMAT INFORMATION','#FF9A9A'),('DATA + ERROR CORRECTION','#999')]
    for i,(t,c) in enumerate(lab): d.rect(660,120+i*70,36,36,c); d.text(720,145+i*70,t,13,'start')
    d.text(660,420,'THE "DARK MODULE" NEXT TO THE LOWER-LEFT FINDER\nIS ALWAYS BLACK.',12,'start')
    F['anatomy']=d
    # 12 finder ratio
    d=D(1200,420); d.title('THE FINDER PATTERN: 1 : 1 : 3 : 1 : 1')
    for r in range(7):
        for c in range(7):
            ring=max(abs(r-3),abs(c-3)); d.rect(100+c*40,90+r*40,40,40,'#111' if ring in(0,1,3) else '#fff','#ccc',0.5)
    d.line(80,230,400,230,stroke='#d33',sw=2,arrow=True)
    runs=[(1,'#111'),(1,'#fff'),(3,'#111'),(1,'#fff'),(1,'#111')]; x=560
    for n,c in runs: d.rect(x,200,n*60,50,c,BLACK,1); d.text(x+n*30,285,str(n),14); x+=n*60
    d.text(740,170,'A SCAN THROUGH THE MIDDLE',12)
    d.text(740,350,'THIS RATIO RARELY HAPPENS BY ACCIDENT.',12)
    F['finder']=d
    # 13 any angle
    d=D(1200,440); d.title('THE RATIO SURVIVES ROTATION')
    for k,ang in enumerate([0,30,60]):
        cx=200+k*400; cy=210; a=m.radians(ang)
        for r in range(7):
            for c in range(7):
                ring=max(abs(r-3),abs(c-3)); fill='#111' if ring in(0,1,3) else '#fff'
                x0=(c-3.5)*28; y0=(r-3.5)*28
                pts=[]
                for dx,dy in [(0,0),(28,0),(28,28),(0,28)]:
                    X=x0+dx; Y=y0+dy; pts.append((cx+X*m.cos(a)-Y*m.sin(a),cy+X*m.sin(a)+Y*m.cos(a)))
                d.poly(pts,fill=fill,stroke='#ccc',sw=0.5)
        d.line(cx-140*m.cos(a-0.0)*0+ -130,cy+0,cx+130,cy,stroke='#d33',sw=2) if False else None
        d.line(cx-130,cy-0,cx+130,cy,stroke='#d33',sw=2)
        d.text(cx,360,'%d DEGREES'%ang,12)
    d.text(600,410,'ANY STRAIGHT SCAN THROUGH THE CENTER SEES THE SAME 1:1:3:1:1 PROPORTIONS.',12)
    F['rotate']=d
    # 14 sizes
    d=D(1200,480); d.title('QR VERSIONS GROW BY 4 MODULES PER SIDE')
    d.axes(100,70,700,300,'VERSION (1 TO 40)','MODULES PER SIDE')
    d.plot(100,70,700,300,lambda v:21+4*(v-1),1,40,0,180,n=40,stroke=B,sw=3)
    d.text(850,130,'VERSION 1:  21 x 21\nVERSION 2:  25 x 25\nVERSION 10: 57 x 57\nVERSION 40: 177 x 177',13,'start')
    d.text(600,445,'side = 17 + 4 x version',14)
    F['versions']=d
    # 15 numeric mode
    d=D(1200,500); d.title('PACKING DIGITS: NUMERIC MODE ("01234567")')
    for i,(g_,n,b,col) in enumerate([('012','12','0000001100',LBLUE),('345','345','0101011001',LCYAN),('67','67','1000011',LGREEN)]):
        x=100+i*370; d.box(x,100,300,50,'GROUP "%s"'%g_,col,14); d.arrow(x+150,155,x+150,200); d.box(x,205,300,50,'= %s'%n,WHITE,14); d.arrow(x+150,260,x+150,300); d.box(x,305,300,50,b,YELLOW,14)
        d.text(x+150,385,'%d BITS'%len(b),12)
    d.text(600,440,'10 BITS PER 3 DIGITS (OR 7 FOR TWO, 4 FOR ONE). 3.3 BITS PER DIGIT.',12)
    F['numeric']=d
    # 16 modes table
    d=D(1200,400); d.title('QR ENCODING MODES')
    d.table(100,70,[['MODE','CHARACTERS','COST'],['NUMERIC','0-9','10 BITS PER 3 DIGITS'],['ALPHANUMERIC','0-9, A-Z, SPACE AND 8 SYMBOLS','11 BITS PER 2 CHARACTERS'],['BYTE','ANY 8-BIT TEXT','8 BITS PER CHARACTER'],['KANJI','JAPANESE CHARACTERS','13 BITS PER CHARACTER']],[240,460,400],62,13)
    F['modes']=d
    # 17 zigzag
    d=D(1200,560); d.title('DATA IS READ IN A ZIGZAG, TWO MODULES WIDE')
    g=skeleton(); draw_qr(d,100,70,22,g,lambda r,c:False,'#ddd')
    path=[]
    col=S-1; up=True
    cnt=0
    while col>0 and len(path)<40:
        if col==6: col-=1
        rows=range(S-1,-1,-1) if up else range(S)
        for r in rows:
            for c in (col,col-1):
                if g[r][c] is None: path.append((r,c))
        up=not up; col-=2
    pts=[(100+c*22+11,70+r*22+11) for r,c in path[:34]]
    for i in range(len(pts)-1): d.line(pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],stroke='#d33',sw=2)
    d.circle(pts[0][0],pts[0][1],5,YELLOW)
    d.text(660,200,'START AT THE BOTTOM-RIGHT.\nGO UP A 2-WIDE COLUMN,\nTHEN DOWN THE NEXT.\nSKIP THE FINDERS, TIMING\nAND FORMAT MODULES.',13,'start')
    F['zigzag']=d
    # 18 masks
    d=D(1200,620); d.title('THE EIGHT MASK PATTERNS (0 TO 7)')
    for k,mk in enumerate(MASKS):
        x=70+(k%4)*285; y=80+(k//4)*260
        for i in range(12):
            for j in range(12): d.rect(x+j*18,y+i*18,18,18,'#111' if mk(i,j) else '#fff','#ccc',0.5)
        d.rect(x,y,216,216,'none',BLACK,1); d.text(x+108,y+240,'MASK %d'%k,12)
    F['masks']=d
    # 19 masking effect
    d=D(1200,460); d.title('MASKING BREAKS UP AWKWARD PATTERNS')
    data=lambda i,j: i<6
    for k,(nm,fn) in enumerate([('RAW DATA: BIG BLOCKS',data),('XOR MASK 0',lambda i,j:data(i,j)^MASKS[0](i,j)),('XOR MASK 3',lambda i,j:data(i,j)^MASKS[3](i,j))]):
        x=60+k*390
        for i in range(12):
            for j in range(12): d.rect(x+j*26,100+i*26,26,26,'#111' if fn(i,j) else '#fff','#ccc',0.5)
        d.rect(x,100,312,312,'none',BLACK,1); d.text(x+156,435,nm,12)
    d.text(600,75,'',1)
    F['maskeffect']=d
    # 20 ECC levels
    d=D(1200,420); d.title('FOUR ERROR CORRECTION LEVELS')
    for i,(lv,p) in enumerate([('L',7),('M',15),('Q',25),('H',30)]):
        y=90+i*70; d.box(100,y,60,50,lv,YELLOW,18); d.rect(190,y+8,p*20,34,LGREEN if p<20 else PINK); d.text(200+p*20,y+32,'%d%%'%p,14,'start')
    d.text(900,200,'MORE CORRECTION\nMEANS LESS ROOM\nFOR DATA, SO A\nBIGGER CODE.',13,'start')
    F['ecc']=d
    # 21 codeword block
    d=D(1200,380); d.title('DATA CODEWORDS PLUS ERROR CORRECTION CODEWORDS')
    d.rect(100,120,600,80,LBLUE); d.text(400,170,'DATA CODEWORDS (YOUR MESSAGE)',14); d.rect(700,120,300,80,LGREEN); d.text(850,170,'EC CODEWORDS (REDUNDANCY)',13)
    d.text(600,260,'EACH CODEWORD IS 8 BITS. THE EC PART IS COMPUTED FROM THE DATA BY REED-SOLOMON MATHS.',12)
    d.text(600,295,'THE SCANNER RECOMPUTES AND COMPARES. MISMATCHES LET IT LOCATE AND FIX THE DAMAGE.',12)
    F['codewords']=d
    # 22 polynomial analogy
    d=D(1200,460); d.title('THE IDEA BEHIND REED-SOLOMON: POINTS DETERMINE A CURVE')
    d.axes(100,70,500,300,'','')
    xs=[0.1,0.3,0.5,0.7,0.9]; f=lambda t:0.2+0.6*t
    d.plot(100,70,500,300,f,0,1,0,1,stroke='#bbb',sw=2)
    for i,xv in enumerate(xs):
        yv=f(xv); cx=100+500*xv; cy=70+300*(1-yv)
        d.circle(cx,cy,8,'#A8F0C0' if i!=2 else PINK); 
    d.text(350,430,'ONE POINT LOST OR WRONG: THE REST STILL DEFINE THE SAME LINE',12)
    d.text(700,170,'TWO POINTS FIX A LINE.\nSEND MORE THAN TWO AND\nYOU CAN LOSE SOME.',13,'start'); d.text(700,290,'REED-SOLOMON DOES THIS\nWITH POLYNOMIALS OVER\nA FINITE FIELD, ON BYTES.',13,'start')
    F['poly']=d
    # 23 logo damage
    d=D(1200,560); d.title('WHY A LOGO IN THE MIDDLE STILL SCANS')
    g=skeleton(); draw_qr(d,100,70,22,g,rnd(4))
    d.rect(100+6*22,70+6*22,9*22,9*22,'#FFF1A8',BLACK,2); d.text(100+10.5*22,70+10.5*22+4,'LOGO',16)
    d.text(660,160,'THE LOGO COVERS 81 OF 441 MODULES (18%).',13,'start'); d.text(660,210,'THOSE ARE JUST MISSING SYMBOLS.\nREED-SOLOMON REBUILDS THEM, AS\nLONG AS DAMAGE STAYS BELOW\nTHE LEVEL: 7, 15, 25 OR 30%.',13,'start')
    d.text(660,330,'FINDERS, TIMING AND FORMAT\nMODULES STAY CLEAR.',13,'start')
    F['logo']=d
    # 24 format info
    d=D(1200,500); d.title('FORMAT INFORMATION: HOW TO READ THE REST')
    d.box(100,90,300,60,'ERROR LEVEL\n(2 BITS)',LBLUE,13); d.box(420,90,300,60,'MASK NUMBER\n(3 BITS)',LCYAN,13); d.box(740,90,300,60,'10 BCH ERROR\nCORRECTION BITS',LGREEN,13)
    d.text(600,210,'15 BITS, STORED TWICE, AROUND THE FINDER PATTERNS.',13)
    d.text(600,260,'THE METADATA HAS ITS OWN ERROR CORRECTION: IF IT FAILS, EVERYTHING FAILS.',12)
    g=skeleton(); draw_qr(d,480,300,8,g,None) if False else None
    F['format']=d
    # 25 pipeline
    d=D(1200,420); d.title('FROM TEXT TO QR CODE')
    d.flow(20,120,['TEXT','ENCODE\nBITS','ADD\nREED-SOLOMON','PLACE ZIGZAG\nIN GRID','PICK BEST\nMASK','ADD FORMAT\n+ FINDERS'],165,100,18,[LBLUE,LCYAN,YELLOW,LGREEN,LPINK,GREY],11)
    F['encodeflow']=d
    # 26 history
    d=D(1200,360); d.title('TWO GENERATIONS OF PRINTED DATA')
    ev=[('1974','FIRST UPC SCAN'),('1994','DENSO WAVE INVENTS THE QR CODE\nTO TRACK CAR PARTS'),('TODAY','THE WORLD\'S WAY OF POINTING AT A URL')]
    d.line(100,180,1100,180,sw=2)
    for i,(y,n) in enumerate(ev):
        x=200+i*400; d.circle(x,180,10,YELLOW); d.text(x,150,y,14); d.text(x,225,n,11)
    F['history']=d
    return F
