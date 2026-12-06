from dg import *
from dg import _flow
import math

def lines(d,x,y0,w,items):
    for yy,lab,col in items:
        d.line(x,yy,x+w,yy,sw=1.5,stroke=col)
        d.text(x-12,yy+4,lab,11,'end',fill=col)

def figs():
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
