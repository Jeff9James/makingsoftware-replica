from dg import *
from dg import _flow
import math

def P(d,x,y,dd,fill='none',stroke=BLACK,sw=2,extra=''):
    d.raw('<path transform="translate(%s,%s)" d="%s" fill="%s" stroke="%s" stroke-width="%s" %s/>'%(x,y,dd,fill,stroke,sw,extra))

def figs():
    F={}
    d=D(1200,320,'timeline'); d.text(600,26,'AN INCOMPLETE HISTORY OF WEB VECTOR GRAPHICS',15)
    d.line(100,160,1100,160,sw=2)
    for x,y,t in [(150,'1996','FLASH\n(PLUGIN)'),(380,'1998','VML + PGML\nSUBMITTED'),(610,'1999','W3C SVG\nWORKING GROUP'),(840,'2001','SVG 1.0\nRECOMMENDATION'),(1050,'2011','INLINE SVG\nIN HTML5')]:
        d.circle(x,160,8,YELLOW,BLACK,2); d.text(x,130,y,13); d.text(x,200,t,11)
    d.text(600,280,'EVERY BROWSER VENDOR WANTED A VECTOR FORMAT - NOBODY WANTED TO USE SOMEONE ELSE\'S.',11)
    F['timeline']=d
    d=D(1200,340,'xmlnode'); d.text(600,26,'WHY XML: A TEXT FILE THAT BECOMES A TREE OF ELEMENTS',15)
    d.box(80,70,400,190,'<svg viewBox="0 0 24 24">\n  <g>\n    <circle cx="12" cy="12" r="8"/>\n    <path d="M4 4 L20 20"/>\n  </g>\n</svg>',WHITE,12)
    d.arrow(480,165,640,165,sw=2)
    d.box(800,60,120,40,'svg',LBLUE,12); d.box(800,130,120,40,'g',LBLUE,12); d.box(700,210,120,40,'circle',YELLOW,12); d.box(900,210,120,40,'path',YELLOW,12)
    d.line(860,100,860,130); d.line(860,170,760,210); d.line(860,170,960,210)
    d.text(600,310,'EACH ELEMENT BECOMES A DOM NODE: SCRIPTABLE, STYLABLE WITH CSS, SEARCHABLE.',11)
    F['xmlnode']=d
    d=D(1200,340,'embedding'); d.text(600,26,'HOW SVG GOT ONTO THE PAGE',15)
    rows=[['ERA','HOW'],['EARLY','<object>, <embed> or <iframe> POINTING AT A FILE'],['HTML5','PARSER UNDERSTANDS <svg>: PASTE IT INLINE'],['NOW','<img src="x.svg"> OR INLINE FOR CSS/JS ACCESS']]
    d.table(150,70,rows,[200,700],52,13)
    d.text(600,300,'INLINE SVG MEANS NO EXTRA REQUEST AND FULL STYLING FROM YOUR OWN CSS.',11)
    F['embedding']=d
    d=D(1200,380,'vpvb'); d.text(600,26,'VIEWPORT VS VIEWBOX',15)
    d.rect(150,70,360,220,'#EEE',BLACK,2); d.text(330,60,'VIEWPORT: THE SPACE ON THE PAGE',11)
    d.rect(700,70,360,220,WHITE,BLACK,2); d.text(880,60,'VIEWBOX: THE COORDINATE WINDOW',11)
    d.rect(740,110,150,100,'#C8D2FF',BLACK,1)
    d.text(330,180,'width=\"40\" height=\"24\"\nCSS PIXELS ON SCREEN',12)
    d.text(880,250,'viewBox="0 0 40 24"\nUSER UNITS INSIDE',12)
    d.text(600,345,'THE VIEWPORT SAYS HOW BIG. THE VIEWBOX SAYS WHICH PART OF THE DRAWING, AND HOW MANY UNITS.',11)
    F['vpvb']=d
    d=D(1200,340,'vbnums'); d.text(600,26,'viewBox = "MIN-X  MIN-Y  WIDTH  HEIGHT"',15)
    for i,(n,t) in enumerate([('MIN-X','LEFT EDGE OF\nTHE WINDOW'),('MIN-Y','TOP EDGE OF\nTHE WINDOW'),('WIDTH','UNITS ACROSS'),('HEIGHT','UNITS DOWN')]):
        x=100+i*270; d.box(x,90,230,60,n,[LBLUE,LBLUE,YELLOW,YELLOW][i],15); d.text(x+115,190,t,12)
    d.text(600,270,'THE FIRST TWO PAN THE WINDOW. THE LAST TWO SET THE SCALE.',12)
    F['vbnums']=d
    d=D(1200,380,'vbscale'); d.text(600,26,'CHANGING THE VIEWBOX SCALES EVERYTHING INSIDE',15)
    for i,(w,lab,sc) in enumerate([(160,'viewBox 80 wide\nSHAPES LOOK 2x BIGGER',2),(240,'viewBox 160 wide\nSHAPES AT 1x',1),(320,'viewBox 320 wide\nSHAPES LOOK 0.5x',0.5)]):
        x=100+i*370; d.rect(x,90,320,200,WHITE,BLACK,1)
        r=40*sc; d.circle(x+160,190,r,'#C8D2FF',BLACK,2); d.text(x+160,325,lab,11)
    d.text(600,365,'SMALLER WINDOW = ZOOM IN. LARGER WINDOW = ZOOM OUT. THE VIEWPORT NEVER CHANGES.',11)
    F['vbscale']=d
    d=D(1200,400,'aspect'); d.text(600,26,'preserveAspectRatio="xMidYMid meet": FIT INSIDE, STAY CENTERED',15)
    d.rect(150,70,400,260,'#EEE',BLACK,2); d.rect(190,110,320,180,'#C8D2FF',BLACK,1); d.text(350,200,'VIEWBOX\n(KEEPS ITS SHAPE)',12)
    d.text(350,360,'meet: WHOLE VIEWBOX VISIBLE, BARS LEFT OVER',11)
    d.rect(650,70,400,260,'#EEE',BLACK,2); d.rect(650,70,400,260,'#C8D2FF',BLACK,1); d.text(850,200,'VIEWBOX FILLS\nEVERYTHING, EDGES CROPPED',12)
    d.text(850,360,'slice: VIEWPORT FULL, OVERFLOW CLIPPED',11)
    F['aspect']=d
    d=D(1200,470,'anchors'); d.text(600,26,'THE NINE ANCHOR POSITIONS: xMin / xMid / xMax x YMin / YMid / YMax',15)
    for r,yn in enumerate(['YMin','YMid','YMax']):
        for c,xn in enumerate(['xMin','xMid','xMax']):
            x=330+c*180; y=70+r*125
            d.rect(x,y,160,90,'#EEE',BLACK,1)
            bx=x+[0,40,80][c]; by=y+[0,15,30][r]
            d.rect(bx,by,80,60,'#C8D2FF',BLACK,1)
            d.text(x+80,y+108,xn+yn,10)
    F['anchors']=d
    # shapes
    d=D(1200,360,'primitives'); d.text(600,26,'THE SEVEN SVG PRIMITIVES',15)
    cx=[120,290,460,630,800,970,1100]
    d.rect(100,90,100,70,'#C8D2FF',BLACK,2); d.text(150,200,'rect',12)
    d.circle(290,125,40,'#C8D2FF',BLACK,2); d.text(290,200,'circle',12)
    d.raw('<ellipse cx="460" cy="125" rx="55" ry="35" fill="#C8D2FF" stroke="#000" stroke-width="2"/>'); d.text(460,200,'ellipse',12)
    d.line(560,160,640,90,sw=3); d.text(600,200,'line',12)
    d.poly([(700,160),(740,90),(800,130),(840,100),(860,160)],fill='#C8D2FF',sw=2); d.text(780,200,'polygon',12)
    d.poly([(900,160),(930,100),(970,140),(1000,90)],fill='none',sw=2,close=False); d.text(950,200,'polyline',12)
    P(d,1060,90,'M0 70 C 10 0 60 0 70 70','none',BLACK,2); d.text(1095,200,'path',12)
    d.text(600,290,'SIX FIXED SHAPES. ONE ARBITRARY ONE - AND path CAN DRAW ALL THE OTHERS.',12)
    F['primitives']=d
    d=D(1200,380,'pathequiv'); d.text(600,26,'path CAN RECREATE ANY PRIMITIVE',15)
    rows=[['PRIMITIVE','THE SAME THING AS A PATH'],['<rect x=10 y=10 width=40 height=20>','M10 10 H50 V30 H10 Z'],['<line x1=0 y1=0 x2=30 y2=20>','M0 0 L30 20'],['<polygon points="0,0 20,0 10,15">','M0 0 L20 0 L10 15 Z'],['<circle r=10>','M-10 0 A10 10 0 1 0 10 0 A10 10 0 1 0 -10 0 Z']]
    d.table(80,70,rows,[480,560],52,12)
    F['pathequiv']=d
    d=D(1200,360,'pen'); d.text(600,26,'A PATH IS A SET OF INSTRUCTIONS FOR A PEN',15)
    pts=[(150,250),(150,110),(300,60),(450,110),(450,250)]
    d.poly(pts,fill='#E6ECFF',sw=2)
    for i,(x,y) in enumerate(pts): d.circle(x,y,6,YELLOW,BLACK,2); d.text(x,y-16 if i else y+26,'%d'%(i+1),11)
    d.text(780,120,'M 150 250   (1) PUT THE PEN DOWN',12,'start'); d.text(780,155,'L 150 110   (2) DRAW UP',12,'start')
    d.text(780,190,'L 300 60    (3) DRAW TO THE PEAK',12,'start'); d.text(780,225,'L 450 110   (4)',12,'start'); d.text(780,260,'L 450 250 Z (5) AND CLOSE',12,'start')
    F['pen']=d
    d=D(1200,400,'mline'); d.text(600,26,'M (MOVE) LIFTS THE PEN. L, H, V DRAW STRAIGHT LINES',15)
    d.line(150,300,150,300)
    d.raw('<path d="M 150 250 L 350 250 L 350 120" stroke="#000" stroke-width="3" fill="none"/>')
    d.text(250,285,'M 150 250  H 350  V 120',11)
    d.raw('<path d="M 600 120 L 600 250 M 760 120 L 900 250" stroke="#000" stroke-width="3" fill="none"/>')
    d.text(750,285,'M 600 120 V 250  M 760 120 L 900 250',11)
    d.text(600,350,'TWO M COMMANDS = TWO SEPARATE SUBPATHS IN ONE <path>.',11)
    F['mline']=d
    d=D(1200,420,'cubic'); d.text(600,26,'C: A CUBIC BEZIER. TWO CONTROL POINTS STEER THE CURVE',15)
    d.path('M 150 300 C 250 60 550 60 650 300',fill='none',stroke=BLACK,sw=3)
    d.line(150,300,250,60,stroke='#2244CC'); d.line(650,300,550,60,stroke='#2244CC')
    for p in [(250,60),(550,60)]: d.circle(p[0],p[1],6,'#2244CC','#2244CC')
    for p in [(150,300),(650,300)]: d.rect(p[0]-6,p[1]-6,12,12,WHITE,'#CC3333',2)
    d.text(400,350,'M 150 300  C 250 60, 550 60, 650 300',12)
    d.text(900,160,'CONTROL POINTS ARE MAGNETS:\nTHE CURVE LEANS TOWARD THEM\nBUT NEVER TOUCHES THEM.',12)
    F['cubic']=d
    d=D(1200,400,'quad'); d.text(600,26,'Q: QUADRATIC (ONE CONTROL POINT). S AND T: SMOOTH CONTINUATIONS',15)
    d.path('M 100 280 Q 300 100 500 280',fill='none',stroke=BLACK,sw=3); d.circle(300,100,6,'#2244CC','#2244CC'); d.line(100,280,300,100,stroke='#2244CC'); d.line(300,100,500,280,stroke='#2244CC')
    d.text(300,330,'M 100 280  Q 300 100, 500 280',11)
    d.path('M 650 280 C 700 100, 800 100, 850 200 S 1000 300, 1050 120',fill='none',stroke=BLACK,sw=3)
    d.text(850,330,'...  C ... S 1000 300, 1050 120',11)
    d.text(850,355,'S REFLECTS THE PREVIOUS CONTROL POINT: A GUARANTEED-SMOOTH JOIN.',10)
    F['quad']=d
    # arcs computed: 4 combos
    d=D(1200,440,'arcs'); d.text(600,26,'A: ONE PAIR OF POINTS, FOUR POSSIBLE ARCS (THE TWO FLAGS)',15)
    for i,(la,sw) in enumerate([(0,0),(0,1),(1,0),(1,1)]):
        x=120+i*280
        d.rect(x-30,60,250,250,'#F7F7F7','#DDD',1)
        P(d,x,0,'M 40 190 A 70 70 0 %d %d 150 190'%(la,sw),'none','#2244CC',3)
        d.circle(x+40,190,5,'#fff',BLACK,2); d.circle(x+150,190,5,'#fff',BLACK,2)
        d.text(x+95,330,'large-arc=%d\nsweep=%d'%(la,sw),12)
    d.text(600,400,'LARGE-ARC: TAKE THE LONG WAY ROUND?   SWEEP: CLOCKWISE?   FAMOUSLY THE WORST COMMAND.',11)
    F['arcs']=d
    d=D(1200,360,'relabs'); d.text(600,26,'ABSOLUTE (CAPITAL) VS RELATIVE (lowercase) COMMANDS',15)
    d.box(80,80,480,110,'ABSOLUTE\nM 100 100 L 200 100 L 200 200\nEVERY NUMBER IS A POSITION ON THE CANVAS',LBLUE,12)
    d.box(640,80,480,110,'RELATIVE\nm 100 100 l 100 0 l 0 100\nEVERY NUMBER IS A STEP FROM THE PEN',YELLOW,12)
    d.text(600,250,'THE SAME SHAPE. RELATIVE PATHS CAN BE MOVED BY EDITING JUST THE FIRST m.',12)
    d.text(600,285,'ICON PATHS ARE MOSTLY RELATIVE - SHORTER, AND INDEPENDENT OF POSITION.',11)
    F['relabs']=d
    d=D(1200,440,'pathanno'); d.text(600,26,'READING A REAL PATH, COMMAND BY COMMAND',15)
    d.path('M 150 330 C 180 110 330 110 360 330 S 520 120 540 330 Z',fill='#E6ECFF',stroke=BLACK,sw=3)
    for x,y,t in [(150,330,'M'),(360,330,'C...'),(540,330,'S'),(150,330,'Z')]: d.circle(x,y,5,YELLOW,BLACK,2)
    d.text(700,130,'M 150 330   MOVE TO START',12,'start'); d.text(700,170,'C 180 110 330 110 360 330   CURVE',12,'start')
    d.text(700,210,'S 520 330 540 170   SMOOTH CURVE',12,'start'); d.text(700,250,'Z   CLOSE BACK TO START',12,'start')
    d.text(700,310,'FOUR COMMANDS, ONE SHAPE.',12,'start')
    F['pathanno']=d
    d=D(1200,380,'closez'); d.text(600,26,'Z: CLOSE THE SUBPATH',15)
    d.raw('<path d="M 150 300 L 350 100 L 450 300" fill="none" stroke="#000" stroke-width="3"/>'); d.text(300,350,'OPEN: NO Z (A STROKE LEAVES A GAP)',11)
    d.raw('<path d="M 750 300 L 950 100 L 1050 300 Z" fill="#E6ECFF" stroke="#000" stroke-width="3"/>'); d.text(900,350,'CLOSED: Z DRAWS THE LAST EDGE AND JOINS IT',11)
    F['closez']=d
    # transforms
    d=D(1200,420,'groups'); d.text(600,26,'<g>: ONE GROUP, MANY SHAPES, ONE TRANSFORM',15)
    d.rect(100,70,400,260,'#F7F7F7',BLACK,1)
    d.circle(200,160,30,'#C8D2FF',BLACK,2); d.rect(260,130,60,60,YELLOW,BLACK,2); d.text(300,250,'<g> ... </g>',12)
    d.arrow(520,200,680,200,sw=2); d.text(600,185,'transform=\n"translate(250 40)\nrotate(15)"',11)
    d.raw('<g transform="translate(700,70) rotate(15 150 100)"><rect x="0" y="0" width="300" height="200" fill="#F7F7F7" stroke="#000" stroke-dasharray="5 4"/><circle cx="100" cy="90" r="30" fill="#C8D2FF" stroke="#000" stroke-width="2"/><rect x="160" y="60" width="60" height="60" fill="#FFEFA8" stroke="#000" stroke-width="2"/></g>')
    d.text(600,390,'THE WHOLE GROUP MOVES AS ONE. CHILDREN STAY AT THEIR OWN COORDINATES.',11)
    F['groups']=d
    d=D(1200,440,'nest'); d.text(600,26,'TRANSFORMS NEST: EACH CHILD LIVES IN ITS PARENT\'S COORDINATE SYSTEM',15)
    d.raw('<g transform="translate(150,90)"><rect width="320" height="260" fill="#EEF2FF" stroke="#000" stroke-width="2"/><g transform="translate(40,40) rotate(10)"><rect width="200" height="170" fill="#FFF3C4" stroke="#000" stroke-width="2"/><g transform="translate(30,30) scale(0.6)"><rect width="200" height="170" fill="#C8F5D4" stroke="#000" stroke-width="2"/></g></g></g>')
    d.text(310,380,'translate > rotate > scale',12)
    d.text(800,200,'EACH LEVEL ADDS ITS OWN\nOFFSET, ROTATION, SCALE.\nTHE INNERMOST SHAPE\nINHERITS ALL THREE.',13)
    F['nest']=d
    d=D(1200,420,'tforder'); d.text(600,26,'TRANSFORM ORDER MATTERS: ROTATE-THEN-MOVE ISN\'T MOVE-THEN-ROTATE',15)
    d.line(150,330,450,330); d.line(150,330,150,80)
    d.raw('<g transform="translate(150,330)"><rect x="0" y="-60" width="80" height="60" fill="#C8D2FF" stroke="#000" stroke-width="2"/></g>')
    d.raw('<g transform="translate(150,330) translate(150,0) rotate(-30)"><rect x="0" y="-60" width="80" height="60" fill="#FFEFA8" stroke="#000" stroke-width="2"/></g>')
    d.text(300,380,'translate(150) rotate(-30)',11)
    d.line(700,330,1000,330); d.line(700,330,700,80)
    d.raw('<g transform="translate(700,330) rotate(-30) translate(150,0)"><rect x="0" y="-60" width="80" height="60" fill="#FFEFA8" stroke="#000" stroke-width="2"/></g>')
    d.text(850,380,'rotate(-30) translate(150)',11)
    F['tforder']=d
    d=D(1200,380,'fillstroke'); d.text(600,26,'EVERY SHAPE HAS A FILL (INSIDE) AND A STROKE (OUTLINE)',15)
    d.raw('<path d="M 100 280 C 150 60 350 60 400 280 Z" fill="#C8D2FF" stroke="none"/>'); d.text(250,330,'FILL ONLY',12)
    d.raw('<path d="M 500 280 C 550 60 750 60 800 280 Z" fill="none" stroke="#000" stroke-width="6"/>'); d.text(650,330,'STROKE ONLY',12)
    d.raw('<path d="M 900 280 C 940 80 1080 80 1120 280 Z" fill="#C8D2FF" stroke="#000" stroke-width="6"/>'); d.text(1010,330,'BOTH',12)
    F['fillstroke']=d
    d=D(1200,420,'strokecenter'); d.text(600,26,'THE STROKE IS CENTERED ON THE PATH EDGE',15)
    d.rect(200,100,300,160,'#C8D2FF','none',0)
    d.raw('<rect x="200" y="100" width="300" height="160" fill="none" stroke="#CC3333" stroke-width="30" opacity="0.55"/>')
    d.raw('<rect x="200" y="100" width="300" height="160" fill="none" stroke="#000" stroke-width="1.5" stroke-dasharray="5 4"/>')
    d.text(350,300,'30px STROKE: 15 INSIDE, 15 OUTSIDE',12)
    d.text(850,170,'ICON LOOKS FATTER THAN\nTHE DESIGN? THE STROKE\nGREW OUTWARD TOO.',12)
    d.text(850,260,'OUTLINE STROKES BEFORE\nEXPORTING IF SIZE MATTERS.',11)
    F['strokecenter']=d
    d=D(1200,420,'linecaps'); d.text(600,26,'STROKE TRICKS: CAPS, JOINS AND DASHES',15)
    for i,(cap,lab) in enumerate([('butt','BUTT'),('round','ROUND'),('square','SQUARE')]):
        d.raw('<path d="M %d 120 L %d 120" stroke="#000" stroke-width="30" stroke-linecap="%s" fill="none"/>'%(130+i*150,230+i*150,cap)); d.text(180+i*150,185,lab,11)
    for i,(j,lab) in enumerate([('miter','MITER'),('round','ROUND'),('bevel','BEVEL')]):
        d.raw('<path d="M %d 300 L %d 240 L %d 300" stroke="#000" stroke-width="24" stroke-linejoin="%s" fill="none"/>'%(620+i*170,665+i*170,710+i*170,j)); d.text(665+i*170,340,lab,11)
    d.raw('<path d="M 130 380 L 480 380" stroke="#000" stroke-width="6" stroke-dasharray="20 10" fill="none"/>'); d.text(305,405,'stroke-dasharray="20 10"',11)
    F['linecaps']=d
    d=D(1200,420,'fillrule'); d.text(600,26,'fill-rule: nonzero VS evenodd (A STAR WITH A PENTAGON HOLE)',15)
    star='M 150 110 L 190 230 L 80 160 L 220 160 L 110 230 Z'
    d.raw('<g transform="translate(60,40) scale(1.3)"><path d="M 150 110 L 190 230 L 80 160 L 220 160 L 110 230 Z" fill="#C8D2FF" stroke="#000" stroke-width="2" fill-rule="nonzero"/></g>')
    d.raw('<g transform="translate(560,40) scale(1.3)"><path d="M 150 110 L 190 230 L 80 160 L 220 160 L 110 230 Z" fill="#C8D2FF" stroke="#000" stroke-width="2" fill-rule="evenodd"/></g>')
    d.text(270,380,'NONZERO: THE CENTRE IS FILLED',12); d.text(770,380,'EVENODD: THE CENTRE IS EMPTY',12)
    F['fillrule']=d
    # raster vs svg
    d=D(1200,420,'qa'); d.text(600,26,'A RASTER STORES THE ANSWER. AN SVG STORES THE QUESTION',15)
    d.box(100,80,420,150,'PNG\n"PIXEL (3,4) IS #FF8800"\n... 65,536 TIMES',PINK,13)
    d.box(680,80,420,150,'SVG\n"A CIRCLE OF RADIUS 40\nAT (50,50), FILLED ORANGE"',GREEN,13)
    d.text(600,290,'THE RENDERER SOLVES THE SVG\'S QUESTION AGAIN FOR EVERY SIZE.',13)
    d.text(600,330,'NOTHING IS REUSED - SO NOTHING GETS BLURRY.',11)
    F['qa']=d
    d=D(1200,440,'zoom'); d.text(600,26,'ONE ICON, THREE SIZES: THE SVG RE-RUNS ITS DRAWING PROGRAM',15)
    for i,s in enumerate([16,48,160]):
        x=150+i*330; y=100
        d.rect(x,y,s*1.6,s*1.6,WHITE,'#CCC',1)
        d.raw('<g transform="translate(%d,%d) scale(%.3f)"><path d="M 12 3 L 15 9 L 22 10 L 17 15 L 18 22 L 12 18 L 6 22 L 7 15 L 2 10 L 9 9 Z" fill="#FFD84A" stroke="#000" stroke-width="1"/></g>'%(x,y,s*1.6/24))
        d.text(x+s*0.8,y+s*1.6+30,'%dpx'%s,12)
    d.text(600,395,'SAME 24x24 viewBox, SAME 8 COMMANDS. ONLY THE VIEWPORT CHANGES.',11)
    F['zoom']=d
    d=D(1200,450,'bytes'); d.text(600,26,'WHERE SVG WINS AND LOSES ON SIZE',15)
    d.axes(150,70,880,260,'DETAIL IN THE IMAGE','FILE SIZE')
    d.plot(150,70,880,260,lambda t:t*0.4+0.02,0,1,0,1,stroke='#CC3333',sw=3)
    d.plot(150,70,880,260,lambda t:0.5,0,1,0,1,stroke='#2244CC',sw=3)
    d.text(900,100,'SVG: GROWS WITH EVERY ELEMENT',11,'end',fill='#CC3333')
    d.text(400,110,'RASTER (FIXED BY PIXELS)',11,fill='#2244CC')
    d.circle(560,300-0.2*260+0,6,YELLOW,BLACK,2)
    d.text(600,420,'LOGO: SVG TINY. PHOTO: SVG IMPOSSIBLE. THE CROSSOVER IS "DRAWN" VS "CAPTURED".',11)
    F['bytes']=d
    d=D(1200,380,'recap'); d.text(600,26,'SVG IN ONE TABLE',15)
    rows=[['IDEA','WHAT IT MEANS'],['viewport','HOW MUCH SPACE THE PAGE GIVES THE SVG'],['viewBox','THE WINDOW ONTO ITS OWN COORDINATE SPACE'],['path','A PROGRAM FOR A PEN: M L C Q A Z'],['<g> + transform','GROUPING AND NESTED COORDINATE SYSTEMS'],['fill / stroke','INSIDE AND OUTLINE, PAINTED INDEPENDENTLY']]
    d.table(120,60,rows,[260,700],48,13)
    F['recap']=d
    return F
