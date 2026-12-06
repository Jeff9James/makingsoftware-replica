from dg import *
from dg import _flow
import math

def lines(d,x,y0,w,items):
    for yy,lab,col in items:
        d.line(x,yy,x+w,yy,sw=1.5,stroke=col)
        d.text(x-12,yy+4,lab,11,'end',fill=col)

def figs_a():
    F={}
    # vertical metrics lines w/ letters
    d=D(1200,420,'vmetrics'); d.text(600,26,'THE HORIZONTAL LINES EVERY LATIN TYPEFACE IS BUILT ON',15)
    ys={'ASCENDER':80,'CAP HEIGHT':110,'X-HEIGHT':170,'BASELINE':260,'DESCENDER':330}
    cols={'ASCENDER':'#2244CC','CAP HEIGHT':'#CC3333','X-HEIGHT':'#22AA55','BASELINE':'#000','DESCENDER':'#CC9933'}
    lines(d,200,0,800,[(v,k,cols[k]) for k,v in ys.items()])
    for i,(ch,top,bot) in enumerate([('b',80,260),('H',110,260),('x',170,260),('g',170,330),('d',80,260)]):
        x=300+i*120
        d.text(x,(bot-34) if bot==260 else 262,ch,64,fill='#444')
    d.text(600,385,'ON A 1000-UNIT EM: BASELINE 0, X-HEIGHT ~520, CAP HEIGHT ~700, ASCENDER ~750, DESCENDER ~-200.',11)
    F['vmetrics']=d
    # em square
    d=D(1200,420,'emsquare'); d.text(600,26,'THE EM SQUARE: A 1000 x 1000 UNIT CANVAS',15)
    d.rect(400,60,300,300,WHITE,BLACK,2)
    d.line(400,300,700,300,sw=1.5,stroke='#CC3333'); d.text(390,304,'BASELINE (Y=0)',11,'end',fill='#CC3333')
    d.line(400,270,700,270,sw=1,dash='4 3',stroke='#22AA55')
    d.rect(450,150,200,150,'#D9E1FF',BLACK,1.5); d.text(550,235,'GLYPH',14)
    d.text(550,380,'1000 UNITS',12); d.text(740,200,'1000\nUNITS',12,'start')
    d.text(250,200,'UPM SET IN\nTHE head TABLE',12)
    F['emsquare']=d
    # overshoot computed
    d=D(1200,420,'overshoot'); d.text(600,26,'OVERSHOOT: ROUND LETTERS MUST POKE OUT TO LOOK EQUAL',15)
    d.rect(200,100,300,160,'#CCCCCC',BLACK,1)
    d.line(150,100,1050,100,sw=1,dash='4 3',stroke='#CC3333'); d.line(150,260,1050,260,sw=1,dash='4 3',stroke='#CC3333')
    d.text(150,92,'CAP HEIGHT',10,'start',fill='#CC3333'); d.text(150,278,'BASELINE',10,'start',fill='#CC3333')
    d.text(350,185,'H',90,fill='#fff') if False else None
    d.rect(200,100,300,160,'#999',None,0)
    d.text(350,320,'GEOMETRICALLY EXACT H',11)
    cx,cy=800,180
    d.path('M %d %d A 80 80 0 1 1 %d %d A 80 80 0 1 1 %d %d'%(cx-80,cy,cx+80,cy,cx-80,cy),fill='#999',stroke=BLACK,sw=1)
    d.text(800,320,'EXACT O: LOOKS SMALLER',11)
    d.text(600,370,'THE EYE READS CURVES AS SHORTER, SO THE O IS DRAWN ~1-2% TALLER THAN THE H.',11)
    F['overshoot']=d
    d=D(1200,400,'overshoot2'); d.text(600,26,'THE FIX: A CURVE TOUCHES THE LINE ONLY AT ONE POINT, SO IT GOES PAST',15)
    d.line(150,120,1050,120,sw=1,dash='4 3',stroke='#CC3333'); d.line(150,260,1050,260,sw=1,dash='4 3',stroke='#CC3333')
    d.rect(250,120,240,140,'#999',None,0)
    d.path('M 650 190 A 90 78 0 1 1 830 190 A 90 78 0 1 1 650 190',fill='#999',stroke=BLACK,sw=1)
    d.path('M 650 190 A 90 78 0 1 1 830 190 A 90 78 0 1 1 650 190',fill='none',stroke='#2244CC',sw=1.5,dash='3 3')
    d.text(740,110,'OVERSHOOT ABOVE',10,fill='#2244CC'); d.text(740,282,'AND BELOW',10,fill='#2244CC')
    d.text(600,340,'TYPICALLY 10-15 UNITS ON A 1000 EM. SQUARE SHAPES DON\'T NEED IT - POINTS AND CURVES DO.',11)
    F['overshoot2']=d
    # glyph drawing: extremes
    d=D(1200,420,'extremes'); d.text(600,26,'DRAWING AN O: ON-CURVE POINTS AT THE EXTREMES, HANDLES STRAIGHT',15)
    cx,cy,r=600,210,130; k=0.5523*r
    pts=[(cx,cy-r),(cx+r,cy),(cx,cy+r),(cx-r,cy)]
    d.path('M %d %d C %.1f %d %d %.1f %d %.1f C %.1f %d %d %.1f %d %.1f'%(cx,cy-r,cx+k,cy-r,cx+r,cy-k,cx+r,cy, cx+r,cy+k,cx+k,cy+r,cx,cy+r),fill='none',stroke=BLACK,sw=2)
    d.path('M %d %d C %.1f %d %d %.1f %d %.1f C %.1f %d %d %.1f %d %.1f'%(cx,cy+r,cx-k,cy+r,cx-r,cy+k,cx-r,cy,cx-r,cy-k,cx-k,cy-r,cx,cy-r),fill='none',stroke=BLACK,sw=2)
    hs=[((cx-k,cy-r),(cx+k,cy-r)),((cx+r,cy-k),(cx+r,cy+k)),((cx+k,cy+r),(cx-k,cy+r)),((cx-r,cy+k),(cx-r,cy-k))]
    for (a,b),p in zip(hs,pts):
        d.line(a[0],a[1],b[0],b[1],sw=1,stroke='#2244CC')
        d.circle(a[0],a[1],4,'#2244CC','#2244CC'); d.circle(b[0],b[1],4,'#2244CC','#2244CC')
        d.rect(p[0]-6,p[1]-6,12,12,'#FFF','#CC3333',2)
    d.text(600,390,'FOUR POINTS. HANDLES HORIZONTAL OR VERTICAL. EVERY EXTREME IS A POINT - SO FONT TOOLS CAN FIND THE TRUE BOUNDS.',11)
    F['extremes']=d
    d=D(1200,360,'fewpoints'); d.text(600,26,'AS FEW POINTS AS YOU CAN',15)
    d.box(120,80,400,150,'12 POINTS\nBUMPY, HARD TO EDIT,\nBREAKS WHEN INTERPOLATED',PINK,13)
    d.box(680,80,400,150,'4 POINTS\nSMOOTH, EDITABLE,\nSAME SHAPE',GREEN,13)
    d.text(600,290,'EVERY EXTRA POINT IS A PLACE FOR A LUMP TO HIDE.',12)
    F['fewpoints']=d
    d=D(1200,360,'smoothjoin'); d.text(600,26,'SMOOTH WHERE IT SHOULD BE SMOOTH: COLLINEAR HANDLES',15)
    d.path('M 150 250 C 250 80 350 80 450 160',fill='none',stroke=BLACK,sw=2)
    d.path('M 450 160 C 530 230 600 250 700 120',fill='none',stroke=BLACK,sw=2)
    d.path('M 750 250 C 850 80 950 80 1050 160',fill='none',stroke=BLACK,sw=2)
    d.path('M 1050 160 C 1030 260 1100 280 1100 120',fill='none',stroke=BLACK,sw=2)
    d.line(380,120,520,200,sw=1,stroke='#2244CC'); d.circle(450,160,5,'#fff','#CC3333',2)
    d.text(450,310,'HANDLES IN A STRAIGHT LINE: A SMOOTH JOIN',11)
    d.text(900,310,'HANDLES KINKED: A VISIBLE CORNER',11)
    F['smoothjoin']=d
    # cubic vs quad
    d=D(1200,360,'cubicquad'); d.text(600,26,'CUBIC (POSTSCRIPT/CFF) VS QUADRATIC (TRUETYPE) CURVES',15)
    d.path('M 120 260 C 160 60 440 60 480 260',fill='none',stroke=BLACK,sw=2.5)
    for p in [(120,260),(480,260)]: d.circle(p[0],p[1],5,'#fff','#CC3333',2)
    for p in [(160,60),(440,60)]: d.circle(p[0],p[1],4,'#2244CC','#2244CC')
    d.line(120,260,160,60,sw=1,stroke='#2244CC'); d.line(480,260,440,60,sw=1,stroke='#2244CC')
    d.text(300,310,'CUBIC: 2 CONTROL POINTS PER SEGMENT',11)
    d.path('M 720 260 Q 840 80 960 260',fill='none',stroke=BLACK,sw=2.5)
    for p in [(720,260),(960,260)]: d.circle(p[0],p[1],5,'#fff','#CC3333',2)
    d.circle(840,80,4,'#2244CC','#2244CC'); d.line(720,260,840,80,sw=1,stroke='#2244CC'); d.line(840,80,960,260,sw=1,stroke='#2244CC')
    d.text(840,310,'QUADRATIC: 1 CONTROL POINT PER SEGMENT',11)
    F['cubicquad']=d
    # stems rhythm
    d=D(1200,360,'stems'); d.text(600,26,'STEMS: THE SAME THICKNESS ACROSS n, m, h, i, l',15)
    for i,(x,w) in enumerate([(170,40),(300,40),(430,40),(540,40),(650,40)]):
        d.rect(x,80,w,180,'#333',None,0)
    for x in [170,300,430,540,650]:
        pass
    d.text(190,285,'n',16);d.text(320,285,'m',16);d.text(450,285,'h',16);d.text(560,285,'i',16);d.text(670,285,'l',16)
    d.rect(800,80,60,180,'#CC3333',None,0)
    d.text(830,285,'TOO FAT',11,fill='#CC3333')
    d.text(600,330,'UNEVEN STEMS READ AS A STRIPED, FLICKERING LINE OF TEXT.',11)
    F['stems']=d
    d=D(1200,380,'contrast'); d.text(600,26,'CONTRAST: THICK AND THIN STROKES (OPTIONALLY WITH SERIFS)',15)
    d.rect(130,80,400,150,WHITE,BLACK,1); d.text(330,155,'LOW CONTRAST\nSTROKES ~ EQUAL\n(MOST SANS)',13)
    d.rect(670,80,400,150,WHITE,BLACK,1); d.text(870,155,'HIGH CONTRAST\nTHICK STEMS, THIN HAIRLINES\n(DIDONE, BODONI)',13)
    d.text(600,290,'CONTRAST ORIGINATES IN THE PEN: A BROAD NIB MAKES THICK DOWNSTROKES AND THIN UPSTROKES.',11)
    F['contrast']=d
    d=D(1200,400,'serifterm'); d.text(600,26,'THE SMALL DETAILS: SERIFS AND TERMINALS',15)
    rows=[['PART','WHAT IT IS'],['SERIF','SMALL STROKE AT THE END OF A STEM'],['TERMINAL','HOW A STROKE ENDS: CUT, ROUNDED, TEAR-SHAPED'],['BRACKET','CURVE JOINING A SERIF TO ITS STEM'],['APERTURE','OPENING OF C, E, S']]
    d.table(150,70,rows,[260,640],48,13)
    d.text(600,360,'CONSISTENCY ACROSS THESE DETAILS IS WHAT MAKES 26 LETTERS READ AS ONE FAMILY.',11)
    F['serifterm']=d
    d=D(1200,380,'hamburg'); d.text(600,26,'TEST THE RHYTHM WITH A HANDFUL OF LETTERS: HAMBURGEFONSTIV',15)
    d.text(600,160,'HAMBURGEFONSTIV',70)
    d.text(600,230,'hamburgefonstiv',70)
    d.text(600,330,'ROUND, STRAIGHT, DIAGONAL, ASCENDER, DESCENDER: EVERY SHAPE FAMILY IN ONE LINE.',11)
    F['hamburg']=d
    # spacing: bearings
    d=D(1200,420,'bearings'); d.text(600,26,'SPACING: ADVANCE WIDTH = LSB + GLYPH + RSB',15)
    d.rect(300,100,420,200,'#F5F5F5',BLACK,1.5)
    d.rect(300,100,70,200,'#DDE6FF',None,0); d.rect(650,100,70,200,'#DDE6FF',None,0)
    d.text(510,220,'n',140,fill='#333')
    d.line(300,330,720,330,both=True,sw=1.5); d.text(510,352,'ADVANCE WIDTH (hmtx)',12)
    d.text(335,90,'LSB',12); d.text(685,90,'RSB',12)
    d.text(900,200,'EACH GLYPH CARRIES\nITS OWN WIDTH AND\nSIDEBEARINGS.\nTHEY ARE THE WHOLE\nSPACING MODEL.',12)
    F['bearings']=d
    d=D(1200,400,'whitespace'); d.text(600,26,'EVEN RHYTHM OF WHITE: SPACE BETWEEN, NOT JUST BETWEEN EDGES',15)
    d.text(300,170,'nnnn',90); d.text(300,300,'EVEN: STEM-TO-STEM = SAME',12)
    d.text(900,170,'nn  nn',90); d.text(900,300,'UNEVEN: FLICKERS',12)
    d.text(600,360,'THE GAP BETWEEN TWO STRAIGHT STEMS IS THE REFERENCE. ROUND AND DIAGONAL LETTERS NEED LESS.',11)
    F['whitespace']=d
    d=D(1200,380,'spaceorder'); d.text(600,26,'SPACE THE SIMPLE LETTERS FIRST, THEN DERIVE THE REST',15)
    _flow(d,80,100,['n AND o\nSET BY HAND','h, m, u, i\nINHERIT FROM n','b, d, p, q\nINHERIT FROM o','v, w, y, T, A\nTUNED BY EYE'],w=230,h=100,gap=40,size=12,fills=[YELLOW,LBLUE,LBLUE,PINK])
    d.text(600,260,'DIAGONAL AND OPEN SHAPES BREAK THE RULE - THEY NEED KERNING AS WELL.',11)
    F['spaceorder']=d
    # kerning AV computed
    d=D(1200,400,'kernav'); d.text(600,26,'KERNING: PAIRS THAT LOOK WRONG EVEN WITH PERFECT SIDEBEARINGS',15)
    d.text(270,170,'A',110); d.text(340,170,'V',110); d.text(300,260,'UNKERNED: A GAP YAWNS UNDER THE A-V DIAGONAL',11)
    d.text(880,170,'A',110); d.text(925,170,'V',110); d.text(900,260,'KERNED -80: THE LETTERS TUCK TOGETHER',11)
    d.arrow(820,210,870,210,sw=2,both=True)
    d.text(600,340,'GPOS STORES A LIST: A V -80, T o -60, L T -100, ...',12)
    F['kernav']=d
    d=D(1200,420,'kernpairs'); d.text(600,26,'KERNING PAIRS EXPLODE QUADRATICALLY',15)
    for i,n in enumerate([26,52,100,200]):
        x=150+i*250
        d.rect(x,80,200,200*(n*n/40000)**0.5/1,'#C8D2FF' if False else LBLUE,BLACK,1) if False else None
    d.bars(150,70,880,220,[26*26,52*52,100*100,200*200],fill=PINK,labels=['26 LETTERS','52 GLYPHS','100 GLYPHS','200 GLYPHS'],size=11)
    d.text(600,330,'200 LETTERS = 40,000 POSSIBLE PAIRS. DESIGNERS KERN BY CLASS, NOT ONE PAIR AT A TIME.',11)
    d.text(600,360,'(BARS: 676 / 2,704 / 10,000 / 40,000 PAIRS)',10)
    F['kernpairs']=d
    d=D(1200,360,'kernclass'); d.text(600,26,'CLASS KERNING: ONE RULE FOR A WHOLE FAMILY OF SHAPES',15)
    d.box(100,90,300,70,'LEFT CLASS: A, A-ACUTE,\nA-GRAVE, A-TILDE...',LBLUE,12)
    d.box(800,90,300,70,'RIGHT CLASS: V, W, Y\n(ALL DIAGONAL TOPS)',YELLOW,12)
    d.arrow(400,125,800,125,sw=2); d.text(600,110,'-80',14)
    d.text(600,220,'ONE NUMBER FILLS HUNDREDS OF PAIRS.',12)
    F['kernclass']=d
    # features
    d=D(1200,400,'ligatures'); d.text(600,26,'LIGATURES: GSUB SWAPS A COLLIDING PAIR FOR ONE DRAWN GLYPH',15)
    d.text(300,170,'f i',110); d.text(300,250,'COLLISION: THE f HOOK HITS THE i DOT',11)
    d.text(900,170,'fi',110); d.text(900,250,'liga: sub f i by f_i;',12)
    d.arrow(480,160,720,160,sw=2)
    d.text(600,330,'THE TEXT STAYS f + i; ONLY THE GLYPH DRAWN CHANGES.',11)
    F['ligatures']=d
    d=D(1200,420,'features'); d.text(600,26,'OPENTYPE FEATURES: LOOKUPS IN GSUB AND GPOS',15)
    rows=[['TAG','WHAT IT DOES','EXAMPLE'],['liga','COMMON LIGATURES','f i -> fi'],['smcp','SMALL CAPITALS','a -> A (SMALL)'],['onum/lnum','OLD-STYLE / LINING FIGURES','1234 <-> 1234'],['tnum/pnum','TABULAR / PROPORTIONAL','FIXED OR VARIABLE WIDTH'],['frac','FRACTIONS','1/2 -> 1/2'],['ss01-ss20','STYLISTIC SETS','ALTERNATE a, ZERO'],['calt','CONTEXTUAL ALTERNATES','SCRIPT CONNECTIONS']]
    d.table(120,60,rows,[200,420,360],44,12)
    F['features']=d
    d=D(1200,380,'lookup'); d.text(600,26,'EVERY FEATURE IS A LOOKUP: IF YOU SEE THIS SEQUENCE, REPLACE IT',15)
    _flow(d,80,100,['GLYPHS: f, i','FEATURE TABLE:\nliga ENABLED?','LOOKUP:\nsub f i by f_i','GLYPHS: f_i'],w=230,h=100,gap=40,size=12,fills=[LBLUE,YELLOW,YELLOW,GREEN])
    d.text(600,260,'SCRIPTS LIKE ARABIC AND DEVANAGARI DEPEND ON THIS MACHINERY FOR EVERY WORD.',11)
    F['lookup']=d
    # variable: masters + interpolation computed
    d=D(1200,420,'masters'); d.text(600,26,'VARIABLE FONTS: DRAW THE MASTERS, INTERPOLATE THE REST',15)
    d.rect(100,80,260,200,WHITE,BLACK,1); d.text(230,185,'LIGHT\nMASTER',16)
    d.rect(470,80,260,200,'#DDE',BLACK,1); d.text(600,185,'REGULAR\n(COMPUTED)',16)
    d.rect(840,80,260,200,'#999',BLACK,1); d.text(970,185,'BOLD\nMASTER',16,fill='#fff')
    d.arrow(360,180,470,180,sw=2); d.arrow(840,180,730,180,sw=2)
    d.text(600,330,'WEIGHT AXIS: 100 -> 900. ANY VALUE IN BETWEEN IS A WEIGHTED BLEND.',11)
    F['masters']=d
    d=D(1200,420,'interp'); d.text(600,26,'LINEAR INTERPOLATION: ONE POINT, TWO MASTERS',15)
    d.axes(150,70,900,200,'WEIGHT','POINT X')
    d.line(150+0,270-0.25*200,150+900,270-0.75*200,sw=3,stroke='#2244CC')
    d.circle(150,220,7,'#fff','#CC3333',2); d.circle(1050,120,7,'#fff','#CC3333',2)
    d.text(170,240,'x=100 (LIGHT)',11,'start'); d.text(1030,100,'x=140 (BOLD)',11,'end')
    d.circle(600,170,7,'#2244CC','#2244CC'); d.text(600,150,'x=120 AT HALF WEIGHT',11)
    d.text(600,340,'x = 100 + t x (140 - 100). SAME FORMULA FOR EVERY POINT IN EVERY GLYPH.',11)
    d.text(600,370,'REQUIRES THE SAME POINTS IN THE SAME ORDER IN EVERY MASTER.',11)
    F['interp']=d
    d=D(1200,380,'incompat'); d.text(600,26,'INCOMPATIBLE MASTERS: THE INTERPOLATION FALLS APART',15)
    d.box(100,90,400,150,'LIGHT: 24 POINTS\nBOLD: 24 POINTS\nSAME ORDER -> SMOOTH BLEND',GREEN,13)
    d.box(700,90,400,150,'LIGHT: 24 POINTS\nBOLD: 27 POINTS\nOR DIFFERENT ORDER ->\nGARBLED OUTLINES',PINK,13)
    d.text(600,300,'THIS IS WHY THE RULES ABOUT MINIMAL POINTS AND CLEAN EXTREMES MATTER.',11)
    F['incompat']=d
    d=D(1200,420,'gvar'); d.text(600,26,'WHAT THE FILE STORES: A DEFAULT MASTER + DELTAS',15)
    d.box(100,90,300,100,'DEFAULT MASTER\nfull outlines (glyf/CFF)',YELLOW,12)
    d.box(500,90,260,100,'DELTAS\ngvar (TrueType)\nCFF2 blend (PostScript)',LBLUE,12)
    d.box(860,90,240,100,'ANY INSTANCE\ndefault + t x delta',GREEN,12)
    d.arrow(400,140,500,140,sw=2); d.arrow(760,140,860,140,sw=2)
    d.text(600,250,'ONE FILE REPLACES A DOZEN STATIC FONTS. FILE SIZE DROPS; CHOICE EXPLODES.',11)
    F['gvar']=d
    d=D(1200,400,'intermediate'); d.text(600,26,'INTERMEDIATE MASTERS: FIXING A CURVE THAT STRAIGHT BLENDING GETS WRONG',15)
    d.axes(150,70,900,200,'WEIGHT','SHAPE')
    d.plot(150,70,900,200,lambda t:t,0,1,0,1,stroke='#CC3333',sw=2)
    d.plot(150,70,900,200,lambda t:t**0.6,0,1,0,1,stroke='#2244CC',sw=2.5)
    d.text(700,230,'LINEAR: TOO THIN IN THE MIDDLE',11,fill='#CC3333')
    d.text(450,110,'WITH A MIDDLE MASTER: CORRECT',11,fill='#2244CC')
    d.text(600,340,'ADD A DRAWN MASTER AT WEIGHT 500 AND THE BLEND BENDS THROUGH IT.',11)
    F['intermediate']=d
    # pipeline
    d=D(1200,420,'pipeline'); d.text(600,26,'FROM DRAWING TO FONT FILE',15)
    _flow(d,50,100,['DRAW\nGLYPHS IN\nGLYPHS/\nFONTFORGE','SPACING\n+ KERNING','FEATURE\nCODE\n(.fea)','COMPILE\nfontmake','OTF / TTF /\nWOFF2'],w=190,h=110,gap=40,size=11,fills=[LBLUE,LBLUE,YELLOW,YELLOW,GREEN])
    d.text(600,290,'THE COMPILER TURNS OUTLINES AND RULES INTO glyf/CFF, cmap, hmtx, GSUB, GPOS...',11)
    d.text(600,320,'WOFF2 WRAPS IT FOR THE WEB: THE SAME TABLES, COMPRESSED.',11)
    F['pipeline']=d
    d=D(1200,380,'testing'); d.text(600,26,'TESTING: SPECIMEN TEXT, STRESS WORDS, EVERY SIZE',15)
    rows=[['TEST','WHAT IT CATCHES'],['HAMBURGEFONSTIV','RHYTHM OF STEMS AND WHITE'],['AVATAR / TOYOTA / WAVE','MISSING KERNING'],['11px, 16px, 32px, 96px','HINTING AND OPTICAL SIZE ISSUES'],['LONG PARAGRAPHS','TEXTURE, COLOR OF A PAGE']]
    d.table(150,70,rows,[400,500],48,13)
    d.text(600,350,'A FONT IS NEVER FINISHED. IT\'S RELEASED.',12)
    F['testing']=d
    # earlier sections
    d=D(1200,440,'tables'); d.text(600,26,'A FONT FILE IS A DATABASE OF TABLES',15)
    rows=[['TABLE','HOLDS'],['glyf / CFF','THE OUTLINES'],['loca','BYTE OFFSET OF EACH GLYPH'],['cmap','UNICODE -> GLYPH ID'],['head','UPM AND GLOBAL BOUNDS'],['hhea / hmtx','METRICS AND PER-GLYPH WIDTHS'],['GSUB / GPOS','SUBSTITUTIONS AND POSITIONING'],['OS/2 / name','CROSS-PLATFORM METRICS, NAMES']]
    d.table(150,60,rows,[260,640],44,12)
    F['tables']=d
    d=D(1200,380,'formats'); d.text(600,26,'DECADES OF FORMATS, ONE CONTAINER',15)
    _flow(d,50,100,['POSTSCRIPT\nTYPE 1\nCUBIC','TRUETYPE\nQUADRATIC\n+ HINTING','OPENTYPE\nEITHER\nOUTLINE','VARIABLE\nFONTS\nONE FILE'],w=240,h=110,gap=45,size=12,fills=[LBLUE,YELLOW,GREEN,PINK])
    d.text(600,270,'1980s -> 1991 -> 1990s -> 2016',11)
    F['formats']=d
    d=D(1200,440,'shapingflow'); d.text(600,26,'TEXT SHAPING: FROM CHARACTERS TO POSITIONED GLYPHS',15)
    _flow(d,75,90,['UNICODE\nTEXT','SEGMENT\nINTO RUNS','cmap:\nCODE -> ID','GSUB:\nSUBSTITUTE','GPOS:\nPOSITION','RASTERISE'],w=155,h=90,gap=24,size=11,fills=[LBLUE,LBLUE,YELLOW,YELLOW,YELLOW,GREEN])
    d.text(600,230,'EACH RUN IS SHAPED SEPARATELY - A GREEK LETTER IN A LATIN RUN COULD NEVER KERN WITH ITS NEIGHBOUR.',11)
    d.text(600,260,'IT\'S THE SAME PIPELINE AS HTML + CSS: THE FONT IS THE STYLESHEET.',11)
    F['shapingflow']=d
    d=D(1200,420,'hinting'); d.text(600,26,'HINTING: SNAPPING OUTLINES TO THE PIXEL GRID',15)
    for i,(x,lab,snap) in enumerate([(160,'UNHINTED',False),(720,'HINTED',True)]):
        for c in range(8):
            for r in range(8):
                d.rect(x+c*42,70+r*34,42,34,WHITE,'#CCC',0.5)
        if snap:
            d.rect(x+42*2,70+34,42,34*6,'#222',None,0); d.rect(x+42*5,70+34,42,34*6,'#222',None,0)
        else:
            d.rect(x+42*2+16,70+34,42,34*6,'#777',None,0); d.rect(x+42*5+20,70+34,42,34*6,'#999',None,0)
            for rr in range(6):
                pass
        d.text(x+168,375,lab,12)
    d.text(600,405,'AT 11PX A STEM LANDS BETWEEN PIXELS AND GOES GREY. HINTING NUDGES IT TO A CLEAN COLUMN.',11)
    F['hinting']=d
    d=D(1200,360,'hintkinds'); d.text(600,26,'TWO HINTING PHILOSOPHIES',15)
    d.box(100,90,440,140,'TRUETYPE: PROGRAMS\nbytecode in fpgm, prep, glyf\nTHE FONT SAYS EXACTLY HOW TO MOVE POINTS',YELLOW,12)
    d.box(660,90,440,140,'CFF: DECLARATIONS\nMARKS STEMS AND ALIGNMENT ZONES\nTHE RASTERISER DECIDES',LBLUE,12)
    d.text(600,290,'HIGH-DPI SCREENS HAVE MADE BOTH LESS IMPORTANT.',11)
    F['hintkinds']=d
    d=D(1200,380,'recap'); d.text(600,26,'SO WHAT IS A FONT?',15)
    rows=[['LAYER','WHAT IT IS'],['SHAPES','VECTOR OUTLINES AT THE EM SQUARE'],['SPACE','BEARINGS AND KERNING'],['RULES','GSUB / GPOS LOOKUPS'],['RANGE','VARIABLE AXES AND MASTERS']]
    d.table(150,70,rows,[260,640],48,13)
    d.text(600,340,'A SMALL PROGRAM FOR TURNING TEXT INTO PICTURES.',13)
    F['recap']=d
    return F


def figs():
    F=figs_a(); F.update(figs_b()); return F

def big(d,x,y,ch,size=120,fill='#222',fam='DejaVu Serif, serif',w=400,anchor='middle'):
    d.raw('<text x="%s" y="%s" font-size="%s" font-family="%s" font-weight="%s" text-anchor="%s" fill="%s">%s</text>'%(x,y,size,fam,w,anchor,fill,ch))

def figs_b():
    F={}
    d=D(1200,460,'anatomy'); d.text(600,26,'PARTS OF A LETTER: A SMALL GLOSSARY, ON A DRAWN n',15)
    d.path('M300,360 L300,160 L350,160 L350,190 Q380,150 450,150 Q540,150 540,240 L540,360 L490,360 L490,250 Q490,200 440,200 Q350,200 350,260 L350,360 Z',fill='#C7D2FF',sw=3)
    for (x1,y1,x2,y2,t,al) in [(325,300,170,300,'STEM','end'),(440,170,440,110,'SHOULDER (ARCH)','middle'),(420,290,700,290,'COUNTER (THE OPEN SPACE\nINSIDE OR BESIDE A STROKE)','start'),(515,355,700,375,'TERMINAL / FOOT','start'),(300,160,170,160,'X-HEIGHT LINE','end')]:
        d.line(x1,y1,x2,y2,stroke='#c00'); d.text(x2+(8 if al=='start' else -8),y2-(0 if al!='middle' else 14),t,12,anchor=al,fill='#c00')
    d.line(250,360,600,360,sw=2); d.text(630,360,'BASELINE',11,'start')
    d.text(600,430,'THE VOCABULARY COMES FROM METAL TYPE. A TYPEFACE NAMES EVERY PART SO DESIGNERS CAN TALK ABOUT THEM.',11)
    F['anatomy']=d
    d=D(1200,380,'casting'); d.text(600,26,'WHERE "FONT" COMES FROM: A CASE OF CAST METAL SORTS',15)
    d.rect(100,70,380,200,'#F3E7CF',BLACK,2)
    for i,ch in enumerate('ABCDEFGH'):
        r,c=divmod(i,4); x=125+c*90; y=95+r*80
        d.rect(x,y,70,64,'#d8d8d8',BLACK,1); big(d,x+35,y+48,ch,48,'#111',w=700)
    d.text(290,300,'A CASE: ONE SORT PER CHARACTER,\nMANY COPIES OF EACH',12)
    d.arrow(500,170,590,170,sw=2)
    d.rect(600,100,480,80,'#eee',BLACK,1)
    for i,ch in enumerate('FONT'): 
        d.rect(620+i*105,110,95,60,'#d8d8d8',BLACK,1); big(d,620+i*105+47,160,ch,52,'#111',w=700)
    d.text(840,215,'COMPOSED INTO A LINE',12)
    d.text(600,345,'FONDRE = TO MELT. A FONT WAS ONE SIZE AND STYLE OF TYPE: 12PT BASKERVILLE, 12PT ITALIC...',11)
    F['casting']=d
    d=D(1200,380,'leading'); d.text(600,26,'LEADING: STRIPS OF LEAD BETWEEN LINES OF TYPE',15)
    for i,(lh,lab) in enumerate([(26,'TIGHT (100%)'),(34,'NORMAL (130%)'),(46,'LOOSE (175%)')]):
        x=80+i*380
        d.rect(x,60,330,260,'#fafafa','#ddd',1)
        for k in range(5):
            y=100+k*lh
            d.line(x+20,y,x+310,y,sw=3 if False else 2,stroke='#333')
            d.rect(x+20,y-18,290,1,'#eee','#eee',0)
        d.text(x+165,345,lab,12)
    d.text(600,372,'CSS line-height IS THE SAME IDEA: THE DISTANCE FROM ONE BASELINE TO THE NEXT.',11)
    F['leading']=d
    d=D(1200,420,'cmapflow'); d.text(600,26,'cmap: CHARACTER CODE TO GLYPH ID',15)
    d.box(80,100,160,70,'"A"',WHITE,22); d.box(340,100,200,70,'U+0041',LBLUE,18); d.box(640,100,180,70,'cmap',YELLOW,18); d.box(920,100,200,70,'GLYPH ID 36',LCYAN,16)
    for a,b in [(240,340),(540,640),(820,920)]: d.arrow(a+4,135,b-4,135,sw=2)
    d.table(340,220,[['CODE POINT','GLYPH ID'],['U+0041','36'],['U+0042','37'],['U+00C4 (A WITH DIAERESIS)','170']],[260,160],32,11)
    d.text(600,395,'THE FONT NUMBERS ITS OWN GLYPHS. cmap IS THE PHONE BOOK FROM UNICODE TO THOSE NUMBERS.',11)
    F['cmapflow']=d
    d=D(1200,400,'bidi'); d.text(600,26,'TEXT RUNS: THE LINE IS SPLIT BY DIRECTION AND SCRIPT BEFORE SHAPING',15)
    runs=[('HELLO','LTR / LATIN',BLUE,150),('שלום','RTL / HEBREW',PINK,150),('WORLD 42','LTR / LATIN',BLUE,190)]
    x=100
    for t,l,c,w in runs:
        d.box(x,100,w*1.6,70,t,c,22); d.text(x+w*0.8,200,l,12); x+=w*1.6+20
    d.arrow(600,230,600,280,sw=2)
    d.text(600,310,'EACH RUN IS SHAPED AS ITS OWN ISOLATED UNIT, THEN THE RUNS ARE REORDERED FOR DISPLAY.',12)
    d.text(600,360,'STRONG CHARACTERS (LETTERS) SET THE DIRECTION; WEAK ONES (DIGITS, SPACES) JOIN A NEIGHBOUR.',11)
    F['bidi']=d
    d=D(1200,420,'ttpoints'); d.text(600,26,'TRUETYPE POINTS: ON-CURVE POINTS AND OFF-CURVE CONTROL POINTS',15)
    on=[(150,300),(150,120),(450,120)]
    d.path('M150,300 L150,160 Q150,100 210,100 L330,100 Q390,100 390,160 L390,300 Z',fill='#EEF1FF',sw=2)
    pts=[(150,300,1),(150,160,1),(150,100,0),(210,100,1),(330,100,1),(390,100,0),(390,160,1),(390,300,1)]
    for x,y,o in pts:
        d.circle(x,y,7,YELLOW if o else PINK,BLACK,2)
    d.text(270,350,'LINE: TWO ON-CURVE POINTS IN A ROW',12)
    d.table(600,100,[['FLAG','MEANING'],['ON','POINT ON THE OUTLINE'],['OFF','QUADRATIC CONTROL POINT'],['OFF, OFF','IMPLIED ON-POINT BETWEEN THEM']],[140,300],40,12)
    d.text(790,300,'ONE OFF POINT BETWEEN TWO ON POINTS = ONE QUADRATIC CURVE.',11)
    F['ttpoints']=d
    d=D(1200,360,'loca'); d.text(600,26,'loca: A TABLE OF OFFSETS INTO glyf',15)
    d.table(100,70,[['GLYPH ID','OFFSET'],['0','0'],['1','52'],['2','140'],['3','260']],[110,110],40,12)
    xs=[0,52,140,260,330]; names=['.notdef','space','A','B']
    for i,nm in enumerate(names):
        x=500+xs[i]*1.8; w=(xs[i+1]-xs[i])*1.8
        d.box(x,120,w,100,nm,[LBLUE,LCYAN,YELLOW,LPINK][i],12)
    d.text(790,260,'glyf: GLYPH DATA, ONE AFTER THE OTHER',12)
    for i in range(4): d.arrow(210,130+i*40-10 if i else 130,500+xs[i]*1.8,150,sw=1)
    d.text(600,330,'GLYPH N STARTS AT loca[N] AND ENDS AT loca[N+1]. NO SEARCHING.',11)
    F['loca']=d
    d=D(1200,420,'sidebearings'); d.text(600,26,'ADVANCE WIDTH = LSB + GLYPH WIDTH + RSB',15)
    d.rect(300,80,300,260,'#F7F7F7',BLACK,1)
    d.rect(360,110,180,230,'#C7D2FF',BLACK,1); big(d,450,330,'H',250,'#333')
    d.line(300,340,600,340,sw=2)
    d.dim(300,370,360,370,'LSB'); d.dim(360,370,540,370,'GLYPH'); d.dim(540,370,600,370,'RSB')
    d.dim(300,395,600,395,'ADVANCE WIDTH',12)
    d.text(850,170,'NEXT GLYPH STARTS AT\nPEN + ADVANCE WIDTH',12); d.arrow(720,170,610,200,sw=1)
    d.line(600,70,600,350,dash='4 3',stroke='#c00')
    d.text(600,60,'PEN MOVES HERE',11,fill='#c00')
    F['sidebearings']=d
    d=D(1200,380,'winding'); d.text(600,26,'CONTOUR DIRECTION: OUTER SHAPES AND HOLES TURN OPPOSITE WAYS',15)
    d.circle(300,180,110,LBLUE,BLACK,2); d.circle(300,180,50,WHITE,BLACK,2)
    d.raw('<path d="M300,60 A120,120 0 0,1 420,180" fill="none" stroke="#c00" stroke-width="3" marker-end="url(#ar)"/>')
    d.raw('<path d="M300,230 A50,50 0 0,0 250,180" fill="none" stroke="#2d5bd8" stroke-width="3" marker-end="url(#ar)"/>')
    d.text(300,330,'OUTER: CLOCKWISE (TRUETYPE)\nINNER: COUNTER-CLOCKWISE',12)
    d.table(600,100,[['FORMAT','OUTER CONTOUR'],['TRUETYPE','CLOCKWISE'],['POSTSCRIPT / CFF','COUNTER-CLOCKWISE']],[180,260],44,12)
    d.text(820,270,'WRONG DIRECTION = THE HOLE FILLS IN\nUNDER THE NONZERO RULE.',12)
    F['winding']=d
    d=D(1200,380,'overlap'); d.text(600,26,'OVERLAPPING CONTOURS: FINE TO DRAW, FIXED BEFORE SHIPPING',15)
    d.rect(110,110,140,160,BLUE,BLACK,2); d.rect(180,170,200,70,PINK,BLACK,2)
    d.text(245,300,'AS DRAWN: TWO SHAPES\nOVERLAP',12)
    d.arrow(420,190,520,190,sw=2); d.text(470,165,'REMOVE\nOVERLAP',11)
    d.path('M580,110 L720,110 L720,170 L850,170 L850,240 L720,240 L720,270 L580,270 Z',fill=PURPLE,sw=2)
    d.text(715,300,'MERGED: ONE OUTLINE',12)
    d.text(1000,190,'WHY IT MATTERS:\nVARIABLE FONTS AND SOME\nRENDERERS MISHANDLE\nOVERLAPS',11)
    F['overlap']=d
    d=D(1200,380,'woff2'); d.text(600,26,'PACKAGING FOR THE WEB: SAME FONT, SMALLER FILE',15)
    vals=[100,62,38,30]; labs=['TTF (RAW)','WOFF (ZLIB)','WOFF2 (BROTLI)','WOFF2 SUBSET (LATIN)']
    for i,v in enumerate(vals):
        d.rect(300,80+i*60,v*6,40,[GREY,LBLUE,YELLOW,GREEN][i],BLACK,1); d.text(290,100+i*60,labs[i],12,'end'); d.text(310+v*6,100+i*60,'~%d%%'%v,12,'start')
    d.text(600,345,'NUMBERS ARE ILLUSTRATIVE. WOFF2 ALSO TRANSFORMS glyf DATA BEFORE COMPRESSING IT.',11)
    F['woff2']=d
    d=D(1200,420,'coverage'); d.text(600,26,'COVERAGE: ONE FONT, MANY SCRIPTS (ILLUSTRATIVE GLYPH COUNTS)',15)
    rows=[('BASIC LATIN',95),('LATIN EXTENDED',600),('GREEK',150),('CYRILLIC',350),('ARABIC (WITH SHAPING FORMS)',700),('DEVANAGARI (WITH CONJUNCTS)',900),('CJK IDEOGRAPHS',20000)]
    import math
    for i,(n,v) in enumerate(rows):
        w=40+math.log10(v)*190-190
        d.rect(360,70+i*46,max(w,8),30,[BLUE,CYAN,PINK,YELLOW,GREEN,PURPLE,ORANGE][i],BLACK,1)
        d.text(350,85+i*46,n,12,'end'); d.text(370+max(w,8),85+i*46,'~%d'%v,12,'start')
    d.text(600,405,'LOG SCALE. SCRIPTS WITH SHAPING AND JOINING NEED MANY MORE GLYPHS THAN LETTERS.',11)
    F['coverage']=d
    d=D(1200,420,'designspace'); d.text(600,26,'A TWO-AXIS DESIGN SPACE: WEIGHT x WIDTH',15)
    d.axes(200,70,700,260,'WEIGHT (wght)','WIDTH (wdth)')
    for i,(x,y) in enumerate([(200,330),(900,330),(200,70),(900,70)]):
        d.circle(x,y,12,YELLOW,BLACK,2)
    d.text(200,355,'LIGHT NARROW',11); d.text(900,355,'BOLD NARROW',11); d.text(200,50,'LIGHT WIDE',11); d.text(900,50,'BOLD WIDE',11)
    d.circle(550,200,9,PINK,BLACK,2); d.text(550,225,'wght 500, wdth 75: BLENDED FROM ALL FOUR',11)
    d.text(600,395,'EVERY POINT IN THE RECTANGLE IS A VALID FONT. FOUR MASTERS DEFINE THE WHOLE SURFACE.',11)
    F['designspace']=d
    d=D(1200,420,'featuresample'); d.text(600,26,'OPENTYPE FEATURES, BEFORE AND AFTER',15)
    rows=[('liga','office fi fl','office ﬁ ﬂ'),('smcp','Small Caps','ꜱᴍᴀʟʟ ᴄᴀᴘꜱ'),('frac','1/2 3/4','½ ¾'),('onum','2026 1984','2026 1984 (OLD-STYLE)'),('tnum','1111 / 8888','TABULAR: EQUAL WIDTH')]
    d.table(120,60,[['FEATURE','OFF','ON']]+[[a,b,c] for a,b,c in rows],[160,380,420],54,13)
    d.text(600,400,'ON = THE FONT SWAPPED GLYPHS USING A GSUB LOOKUP. THE TEXT STAYS THE SAME.',11)
    F['featuresample']=d
    d=D(1200,420,'xheightcmp'); d.text(600,26,'SAME FONT SIZE, DIFFERENT X-HEIGHT: WHY 16PX IS NOT 16PX',15)
    for i,(xh,lab) in enumerate([(0.45,'LOW X-HEIGHT (0.45 EM)'),(0.52,'TYPICAL (0.52 EM)'),(0.58,'TALL (0.58 EM)')]):
        x=100+i*370; base=300; em=200
        d.line(x,base,x+320,base); d.line(x,base-em*xh,x+320,base-em*xh,stroke='#22AA55',dash='4 3')
        d.line(x,base-em*0.7,x+320,base-em*0.7,stroke='#CC3333',dash='4 3')
        for k,ch in enumerate('nxo'):
            d.raw('<rect x="%d" y="%.1f" width="70" height="%.1f" fill="#C7D2FF" stroke="#000"/>'%(x+20+k*100,base-em*xh,em*xh))
        d.text(x+160,340,lab,12)
    d.text(600,395,'GREEN: X-HEIGHT. RED: CAP HEIGHT. A BIGGER X-HEIGHT READS LARGER AT THE SAME POINT SIZE.',11)
    F['xheightcmp']=d
    return F
