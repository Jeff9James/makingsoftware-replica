from dg import *
import random
def figs():
    F={}
    # 1 threshold
    d=D(1200,420); random.seed(3)
    d.rect(100,60,900,130,LCYAN,None); d.rect(100,230,900,130,LRED,None)
    d.rect(100,190,900,40,GREY,None)
    d.text(1010,125,'READ AS 1',13,'start'); d.text(1010,295,'READ AS 0',13,'start'); d.text(1010,210,'DEAD ZONE',12,'start')
    d.line(100,210,1000,210,dash='6 6')
    pts=[];v=[1,1,0,0,1,0,1,1,0,1]
    for i,b in enumerate(v):
        for k in range(30):
            x=100+i*90+k*3; base=95 if b else 325
            pts.append((x,base+random.uniform(-28,28)))
    d.poly(pts,stroke=BLACK,sw=2,close=False)
    for i,b in enumerate(v): d.text(145+i*90,40,str(b),16)
    d.text(100,395,'A NOISY SIGNAL IS STILL READ PERFECTLY AS LONG AS IT STAYS ON THE RIGHT SIDE OF THE LINE',12,'start')
    F['threshold']=d
    # 2 ten levels vs two
    d=D(1200,380)
    d.text(300,30,'TEN LEVELS',13); d.text(900,30,'TWO LEVELS',13)
    for i in range(10): d.rect(150,50+i*28,300,28,[LRED,LPINK,LBLUE,LCYAN,LGREEN][i%5]); d.text(150-20,64+i*28,str(9-i),12)
    d.rect(750,50,300,125,LCYAN); d.rect(750,175,300,30,GREY); d.rect(750,205,300,125,LRED)
    d.text(900,112,'1',22); d.text(900,268,'0',22)
    d.line(150,170,450,170,stroke='#d33',sw=2); d.text(470,170,'A TINY WOBBLE\nREADS AS A\nDIFFERENT DIGIT',11,'start')
    d.line(750,110,1050,110,stroke='#d33',sw=2); d.text(1060,110,'SAME WOBBLE,\nSAME BIT',11,'start')
    F['levels']=d
    # 3 decimal places
    d=D(1200,300)
    d.text(300,30,'DECIMAL: EACH PLACE IS WORTH 10x',13); d.text(900,30,'BINARY: EACH PLACE IS WORTH 2x',13)
    for i,(v,p) in enumerate(zip('473',['100','10','1'])):
        d.box(130+i*100,70,100,90,v,LBLUE,32); d.text(180+i*100,190,p,14)
    d.text(300,235,'4x100 + 7x10 + 3x1 = 473',13)
    for i,(v,p) in enumerate(zip('1011',['8','4','2','1'])):
        d.box(720+i*80,70,80,90,v,CYAN if v=='1' else LCYAN,32); d.text(760+i*80,190,p,14)
    d.text(900,235,'8 + 0 + 2 + 1 = 11',13)
    F['places']=d
    # 4 counting table 0-15
    d=D(1200,560)
    for n in range(16):
        r,c=n//8,n%8; x=60+c*140; y=40+r*250
        b=format(n,'04b')
        for k,ch in enumerate(b): d.box(x+k*28,y+60,28,40,ch,CYAN if ch=='1' else LCYAN,15)
        d.text(x+56,y+30,str(n),20); d.text(x+56,y+130,'0x%X'%n,12)
        d.text(x+56,y+155,'',11)
    d.text(600,300,'',10)
    F['count16']=d
    # 5 byte anatomy
    d=D(1200,360)
    bits='01001000'
    for i,ch in enumerate(bits): d.box(150+i*110,100,110,90,ch,CYAN if ch=='1' else LCYAN,30)
    for i in range(8): d.text(205+i*110,70,str(128>>i),14); d.text(205+i*110,225,'2^%d'%(7-i),12)
    d.text(205,40,'MOST SIGNIFICANT BIT',11); d.text(205+7*110,40,'LEAST SIGNIFICANT BIT',11)
    d.brace(150,1030,245,'64 + 8 = 72 = "H" IN ASCII',False,14)
    d.text(600,330,'',10)
    F['byte']=d
    # 6 size ladder
    d=D(1200,460)
    sizes=[('BIT',1,'ONE 0 OR 1'),('NIBBLE',4,'4 BITS, ONE HEX DIGIT'),('BYTE',8,'ONE LETTER'),('KILOBYTE',8e3,'A SHORT EMAIL'),('MEGABYTE',8e6,'A PHOTO'),('GIGABYTE',8e9,'A FILM'),('TERABYTE',8e12,'A LIBRARY')]
    for i,(n,b,e) in enumerate(sizes):
        w=30+ (math.log10(b)+0.1)*55
        d.rect(220,40+i*55,w,38,[PINK,ORANGE,YELLOW,GREEN,CYAN,BLUE,PURPLE][i]); d.text(200,59+i*55,n,12,'end'); d.text(230+w,59+i*55,e,11,'start')
    d.text(220,440,'BAR LENGTH IS LOGARITHMIC: EACH STEP IS ROUGHLY 1000x BIGGER',11,'start')
    F['ladder']=d
    # 7 KB vs KiB
    d=D(1200,330)
    d.table(100,60,[['PREFIX','POWER OF 10','PREFIX','POWER OF 2'],['KB','1,000','KiB','1,024'],['MB','1,000,000','MiB','1,048,576'],['GB','1,000,000,000','GiB','1,073,741,824'],['TB','10^12 BYTES','TiB','1,099,511,627,776']],[160,300,160,380],44,13)
    d.text(600,300,'A "500 GB" DRIVE HOLDS 500,000,000,000 BYTES, WHICH YOUR OS REPORTS AS ABOUT 465 GiB',12)
    F['units']=d
    # 8 hex
    d=D(1200,420)
    d.text(600,30,'ONE BYTE = TWO NIBBLES = TWO HEX DIGITS',13)
    for i,ch in enumerate('11010110'): d.box(310+i*70,70,70,70,ch,CYAN if ch=='1' else LCYAN,24)
    d.brace(310,590,145,'1101 = 13',False); d.brace(590,870,145,'0110 = 6',False)
    d.arrow(450,215,450,255); d.arrow(730,215,730,255)
    d.box(390,255,120,70,'D',PINK,32); d.box(670,255,120,70,'6',PINK,32)
    d.text(600,370,'0xD6 = 214',16)
    d.table(60,60,[['HEX','BIN'],['0','0000'],['5','0101'],['9','1001'],['A','1010'],['F','1111']],[60,80],0,10) if False else None
    F['hex']=d
    # 9 hex digits chart
    d=D(1200,300)
    for i in range(16):
        x=40+i*70; d.box(x,50,64,50,'%X'%i,[PINK if i>9 else LBLUE][0],20); d.box(x,100,64,50,str(i),WHITE,16); d.text(x+32,190,format(i,'04b'),12)
    d.text(40,230,'DIGITS A-F STAND FOR 10-15',12,'start')
    F['hexdigits']=d
    # 10 colour
    d=D(1200,380)
    d.text(600,28,'#FF6600',22)
    for i,(c,n,h,v) in enumerate([('#FF0000','RED','FF','255'),('#660000','GREEN','66','102'),('#000000','BLUE','00','0')]):
        pass
    cols=[('#FF0000','RED','FF',255),('#00A000','GREEN','66',102),('#2020FF','BLUE','00',0)]
    for i,(c,n,h,v) in enumerate(cols):
        x=100+i*340; d.rect(x,70,300,150,{0:'#FF0000',1:'#66FF66',2:'#000'}[i] if False else ['#FF0000','#006600','#000000'][i]); d.text(x+150,95,n,13,fill='#fff'); d.box(x,230,300,50,'0x'+h+' = '+str(v),WHITE,14)
    d.rect(100,310,1020,50,'#FF6600',None); d.text(610,335,'THE MIXED RESULT',12,fill='#fff')
    F['hexcolour']=d
    # 11 overflow
    d=D(1200,330)
    seq=['253','254','255','0','1']
    for i,v in enumerate(seq):
        x=60+i*220; d.box(x,70,150,70,v,PINK if v=='0' else LBLUE,24)
        b=format(int(v),'08b'); d.text(x+75,170,b,11)
        if i<4: d.arrow(x+155,105,x+215,105)
    d.path('M355,60 C 500,20 850,20 920,60',stroke='#d33',arrow=True)
    d.text(640,30,'255 + 1 WRAPS AROUND TO 0 IN 8 BITS',12)
    d.text(60,230,'11111111 + 1 = 100000000, BUT ONLY 8 BITS FIT, SO THE NINTH BIT FALLS OFF',12,'start')
    F['overflow']=d
    # 12 two's complement ring 3 bit
    d=D(1000,520)
    cx,cy,R=500,260,190
    vals=[(0,'000'),(1,'001'),(2,'010'),(3,'011'),(-4,'100'),(-3,'101'),(-2,'110'),(-1,'111')]
    for i,(v,b) in enumerate(vals):
        a=-math.pi/2+i*2*math.pi/8; x=cx+R*math.cos(a); y=cy+R*math.sin(a)
        d.box(x-55,y-30,110,60,b+'\n= '+str(v),LBLUE if v>=0 else LRED,13)
    d.circle(cx,cy,R-60,WHITE,BLACK,1,'4 4'); d.text(cx,cy,'3-BIT\nTWO\'S\nCOMPLEMENT',13)
    F['ring']=d
    # 13 negate
    d=D(1200,360)
    steps=[('5','00000101',LBLUE),('FLIP EVERY BIT','11111010',LPINK),('ADD 1','11111011',LCYAN),('-5','11111011',PINK)]
    for i,(l,b,f) in enumerate(steps):
        x=40+i*290; d.text(x+120,40,l,13)
        for k,ch in enumerate(b): d.box(x+k*30,70,30,50,ch,f,14)
        if i<3: d.arrow(x+245,95,x+285,95)
    d.text(600,200,'-5 + 5 = 11111011 + 00000101 = 1 00000000 (THE CARRY FALLS OFF) = 0',13)
    d.text(600,250,'THE ADDER NEVER NEEDS TO KNOW IT IS SUBTRACTING',12)
    F['negate']=d
    # 14 range table
    d=D(1200,420)
    rows=[['BITS','UNSIGNED','SIGNED'],['8','0 TO 255','-128 TO 127'],['16','0 TO 65,535','-32,768 TO 32,767'],['32','0 TO 4,294,967,295','-2,147,483,648 TO 2,147,483,647'],['64','0 TO 1.8x10^19','-9.2x10^18 TO 9.2x10^18']]
    d.table(80,70,rows,[160,360,500],54,14)
    d.text(600,370,'ONE EXTRA BIT DOUBLES HOW MANY VALUES YOU CAN NAME',12)
    F['ranges']=d
    # 15 binary addition
    d=D(1200,420)
    A='0110';B='0011';S='1001'
    d.text(130,90,'CARRY',12,'start')
    for k,ch in enumerate('0110'): d.box(250+k*70,60,70,50,ch if False else ['1','1','0','0'][k],LPINK,16)
    for k,ch in enumerate(A): d.box(250+k*70,130,70,50,ch,LBLUE,20)
    for k,ch in enumerate(B): d.box(250+k*70,180,70,50,ch,LBLUE,20)
    d.text(220,155,'  ',10); d.text(210,205,'+',20)
    d.line(240,240,540,240,sw=2)
    for k,ch in enumerate(S): d.box(250+k*70,250,70,50,ch,CYAN,20)
    d.text(700,155,'6',20,'start'); d.text(700,205,'+ 3',20,'start'); d.text(700,275,'= 9',20,'start')
    d.text(600,360,'1+1 = 10: WRITE 0, CARRY 1. EXACTLY LIKE 9+1 IN DECIMAL.',13)
    F['addition']=d
    # 16 float layout
    d=D(1200,380)
    parts=[('SIGN',1,PINK),('EXPONENT',8,YELLOW),('MANTISSA',23,LCYAN)]
    x=60
    d.text(60,30,'32-BIT FLOAT',13,'start')
    for n,b,c in parts:
        w=max(b*34,90) if n!='MANTISSA' else 23*34*0.62; 
        d.box(x,50,w,60,str(b)+' BIT'+('S' if b>1 else ''),c,13); d.text(x+w/2,135,n,12); x+=w
    d.text(60,200,'VALUE = (-1)^SIGN x 1.MANTISSA x 2^(EXPONENT-127)',14,'start')
    d.text(60,250,'EXAMPLE: 6.5 = 110.1 BINARY = 1.101 x 2^2',13,'start')
    x=60
    for ch,c in zip(['0','10000001']+['10100000000000000000000'],[PINK,YELLOW,LCYAN]): pass
    bits=['0','10000001','10100000000000000000000']
    xx=60
    for bs,c in zip(bits,[PINK,YELLOW,LCYAN]):
        for ch in bs: d.box(xx,290,34 if False else 31,36,ch,c,11); xx+=31
    F['float']=d
    # 17 float density
    d=D(1200,320)
    d.axes(80,60,1020,180,'',''); 
    for k in range(5):
        x0=100+k*190
        n=2**(4-k)+3 if False else 22-k*4
        for j in range(n): 
            x=x0+j*(180/ n); d.line(x,200,x,240,stroke='#000')
        d.text(x0+90,270,'%d-%d'%(2**k,2**(k+1)) if k<4 else '16-32',12)
    d.text(100,40,'REPRESENTABLE FLOATS BETWEEN POWERS OF TWO: SAME COUNT EACH STEP, SO THE GAPS DOUBLE',12,'start')
    F['floatgaps']=d
    # 18 0.1
    d=D(1200,300)
    d.text(600,40,'0.1 IN BINARY NEVER ENDS',15)
    s='0.0001 1001 1001 1001 1001 1001 1001 1001 1001 ...'
    d.text(600,100,s,20)
    d.text(600,160,'STORED (ROUNDED): 0.1000000000000000055511151231257827...',13)
    d.text(600,200,'0.1 + 0.2 = 0.30000000000000004',16)
    d.text(600,250,'JUST AS 1/3 NEVER ENDS IN DECIMAL: 0.3333...',12)
    F['pointone']=d
    # 19 ascii grid
    d=D(1200,500)
    d.text(600,12,'ASCII: 128 CODES. EACH CHARACTER IS ONE NUMBER',12)
    for r in range(8):
        d.text(40,60+r*52+22,str(r*16),11,'end')
        for c in range(16):
            n=r*16+c; ch=chr(n) if 32<=n<127 else ('' if n<32 or n==127 else '')
            if n<32: ch='^'
            f=LPINK if n<32 else (LBLUE if chr(n).isdigit() else (LCYAN if 65<=n<=90 else (LGREEN if 97<=n<=122 else WHITE))) if n<127 else LPINK
            d.rect(50+c*65,60+r*52 if False else 45+r*52,65,52,f); d.text(82+c*65,71+r*52,('NUL' if n==0 else ('DEL' if n==127 else ('CTL' if n<32 else ch))),13,caps=False)
    for c in range(16): d.text(82+c*65,32,'%X'%c,11)
    F['ascii']=d
    # 20 case bit
    d=D(1200,360)
    for row,(ch,b) in enumerate([('A','01000001'),('a','01100001')]):
        y=60+row*120; d.text(80,y+30,ch,34)
        for k,bb in enumerate(b): d.box(160+k*90,y,90,60,bb,PINK if (k==2 and row==1) else (CYAN if bb=='1' else LCYAN),22)
        d.text(950,y+30,str(65+32*row),22,'start')
    d.text(205+90*2,50,'BIT 5 (WORTH 32)',11)
    d.text(600,310,'LOWERCASE IS UPPERCASE + 32: ONE BIT DIFFERENCE',13)
    F['casebit']=d
    # 21 utf8 table
    d=D(1200,420)
    rows=[['CODE POINTS','BYTE 1','BYTE 2','BYTE 3','BYTE 4'],['U+0000 - U+007F','0xxxxxxx','','',''],['U+0080 - U+07FF','110xxxxx','10xxxxxx','',''],['U+0800 - U+FFFF','1110xxxx','10xxxxxx','10xxxxxx',''],['U+10000 - U+10FFFF','11110xxx','10xxxxxx','10xxxxxx','10xxxxxx']]
    d.table(40,60,rows,[260,220,220,220,220],58,13,lambda r,c:LCYAN if c==1 else (LBLUE if c>1 else WHITE))
    d.text(600,390,'THE LEADING BITS TELL A DECODER HOW MANY BYTES THIS CHARACTER USES',12)
    F['utf8table']=d
    # 22 utf8 euro
    d=D(1200,420)
    d.text(600,30,'ENCODING THE EURO SIGN',13); d.text(200,100,'= U+20AC =',16,'start'); d.text(380,100,'0010 0000 1010 1100',18,'start')
    d.text(120,100,'\u20ac',40,caps=False)
    d.text(600,160,'FILL THE x BITS OF THE 3-BYTE TEMPLATE FROM THE RIGHT',12)
    for i,(b,f,t) in enumerate([('1110','0010',LPINK),('10','000010',LBLUE),('10','101100',LCYAN)]):
        x=160+i*320
        d.box(x,200,60,50,b,t,16 if False else 14); d.box(x+60,200,200,50,f,WHITE if False else LGREEN,16)
        d.text(x+130,285,['0xE2','0x82','0xAC'][i],15)
    d.text(600,360,'THREE BYTES: E2 82 AC',14)
    F['utf8euro']=d
    # 23 same bytes different meaning
    d=D(1200,500)
    d.text(600,30,'THE SAME FOUR BYTES, FIVE MEANINGS',13)
    for i,b in enumerate(['41','42','43','44']): d.box(420+i*90,60,90,60,b,LBLUE,22)
    L=[('AS AN INTEGER','1,094,861,636'),('AS TEXT','"ABCD"'),('AS A FLOAT','12.14...'),('AS A COLOUR','#414243 (DARK GREY) + ALPHA 44'),('AS A MACHINE INSTRUCTION','"INC ECX / INC EDX" ON x86 (0x41 0x42...)')]
    for i,(a,b) in enumerate(L):
        y=170+i*60; d.line(600,125,600,y-15,dash='3 5'); d.box(150,y,320,44,a,LGREEN,12); d.box(480,y,570,44,b,WHITE,13)
    F['samebytes']=d
    # 24 bitmap smiley
    d=D(1200,420)
    art=['..####..','.#....#.','#.#..#.#','#......#','#.#..#.#','#..##..#','.#....#.','..####..']
    d.pix(60,40,art,40,{'#':'#000','.':WHITE})
    for r,row in enumerate(art):
        b=''.join('1' if c=='#' else '0' for c in row); d.text(430,60+r*40,b,16,'start'); d.text(600,60+r*40,'0x%02X'%int(b,2),16,'start')
    d.text(500,25,'EIGHT BYTES = ONE PICTURE',13)
    F['bitmap']=d
    # 25 sound
    d=D(1200,420)
    d.axes(80,60,1000,240,'TIME','PRESSURE')
    d.plot(80,60,1000,240,lambda t:0.5+0.35*math.sin(t)+0.12*math.sin(3*t),0,12,0,1)
    for k in range(40):
        t=k*12/39; v=0.5+0.35*math.sin(t)+0.12*math.sin(3*t); x=80+1000*k/39; y=60+240-v*240
        d.line(x,300,x,y,stroke='#d33'); d.circle(x,y,4,'#d33','#000')
    d.text(80,350,'SAMPLE THE AIR PRESSURE THOUSANDS OF TIMES A SECOND. STORE EACH READING AS A NUMBER.',12,'start')
    d.text(80,380,'CD AUDIO: 44,100 SAMPLES PER SECOND, 16 BITS PER SAMPLE',12,'start')
    F['sound']=d
    # 26 bitwise
    d=D(1200,540)
    ops=[('AND','&',['0','0','0','1']),('OR','|',['0','1','1','1']),('XOR','^',['0','1','1','0']),('NOT','~',['1','0'])]
    for i,(n,sym,out) in enumerate(ops):
        x=60+i*285
        d.text(x+110,30,n,15)
        if n!='NOT':
            rows=[['A','B',n]]+[[a,b,o] for (a,b),o in zip([(0,0),(0,1),(1,0),(1,1)],out)]
            d.table(x,50,rows,[70,70,70],40,13)
        else:
            d.table(x,50,[['A','NOT A'],['0','1'],['1','0']],[90,90],40,13)
    d.text(60,330,'MASKING: KEEP ONLY THE LOW 4 BITS',13,'start')
    for k,ch in enumerate('11010110'): d.box(60+k*40,350,40,40,ch,LBLUE,14)
    d.text(400,370,'&',18)
    for k,ch in enumerate('00001111'): d.box(430+k*40,350,40,40,ch,LPINK,14)
    d.text(770,370,'=',18)
    for k,ch in enumerate('00000110'): d.box(800+k*40,350,40,40,ch,CYAN if ch=='1' else LCYAN,14)
    d.text(60,450,'SETTING A BIT: x | 0b00100000     CLEARING: x & ~0b00100000     FLIPPING: x ^ 0b00100000',12,'start')
    F['bitwise']=d
    # 27 flags
    d=D(1200,380)
    d.text(600,30,'ONE BYTE CAN HOLD EIGHT YES/NO FLAGS: UNIX FILE PERMISSIONS',13)
    lab=['','','','','','r','w','x']
    names=['OWNER r','OWNER w','OWNER x','GROUP r','GROUP w','GROUP x','OTHER r','OTHER x']
    v='11110100'
    for i,ch in enumerate('111101100'[:9]):
        d.box(100+i*110,80,110,70,ch,CYAN if ch=='1' else LCYAN,24)
    nm=['r','w','x','r','w','x','r','w','x']
    for i,n in enumerate(nm): d.text(155+i*110,175,n,16)
    d.brace(100,430,205,'OWNER: 7',False); d.brace(430,760,205,'GROUP: 6',False); d.brace(760,1090,205,'OTHER: 4',False)
    d.text(600,310,'111 101 100 = 0o754 = rwxr-xr--',14)
    F['flags']=d
    # 28 endianness
    d=D(1200,420)
    d.text(600,30,'STORING 0x12345678 IN FOUR BYTES OF MEMORY',13)
    for r,(n,order) in enumerate([('BIG-ENDIAN',['12','34','56','78']),('LITTLE-ENDIAN',['78','56','34','12'])]):
        y=90+r*140; d.text(150,y+30,n,13,'end')
        for i,b in enumerate(order): d.box(180+i*150,y,150,60,b,[LPINK,LBLUE,LCYAN,LGREEN][int(['12','34','56','78'].index(b))],22); d.text(255+i*150,y+85,'ADDR +%d'%i,11)
    F['endian']=d
    # 29 fetch decode
    d=D(1200,460)
    d.rect(80,60,300,330,LBLUE); d.text(230,80,'MEMORY',13)
    mem=['B8 05 00 00 00','83 C0 03','C3','...']
    for i,m in enumerate(mem): d.box(110,110+i*60,240,50,m,WHITE,13)
    d.rect(560,60,560,330,LCYAN); d.text(840,80,'CPU',13)
    d.box(600,120,200,60,'FETCH',WHITE,14); d.box(840,120,240,60,'DECODE',WHITE,14); d.box(600,230,480,60,'EXECUTE',WHITE,14)
    d.arrow(350,135,596,150); d.arrow(804,150,836,150); d.arrow(960,185,960,225)
    d.path('M840,295 C 840,340 520,340 480,330 L 360,300',stroke='#000',arrow=True,dash='5 4')
    d.text(840,360,'NEXT ADDRESS',11)
    F['fetch']=d
    # 30 tower
    d=D(1200,520)
    L=[('APPS','',PURPLE),('OPERATING SYSTEM','',BLUE),('MACHINE CODE','BYTES THE CPU READS',CYAN),('LOGIC GATES','AND, OR, NOT',LCYAN),('TRANSISTORS','SWITCHES',LGREEN),('VOLTAGES','HIGH OR LOW',YELLOW)]
    for i,(a,b,c) in enumerate(L):
        d.box(300,40+i*70,600,70,a+('\n'+b if b else ''),c,14)
    d.arrow(960,440,960,60); d.text(1000,250,'ABSTRACTION',12,rot=90)
    F['tower']=d
    return F
