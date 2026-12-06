from dg import *
from dg import _flow
import math

def P(d,x,y,dd,fill='none',stroke=BLACK,sw=2,extra=''):
    d.raw('<path transform="translate(%s,%s)" d="%s" fill="%s" stroke="%s" stroke-width="%s" %s/>'%(x,y,dd,fill,stroke,sw,extra))

def figs_a():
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


def figs():
    F=figs_a(); F.update(figs_b()); return F

def figs_b():
    F={}
    # 1 joins
    d=D(1200,360,'joins'); d.text(600,26,'stroke-linejoin: HOW TWO SEGMENTS MEET AT A CORNER',15)
    for i,(n,j) in enumerate([('miter','miter'),('round','round'),('bevel','bevel')]):
        x=110+i*370
        d.raw('<polyline points="%d,230 %d,110 %d,230" fill="none" stroke="#000" stroke-width="34" stroke-linejoin="%s"/>'%(x,x+90,x+180,j))
        d.raw('<polyline points="%d,230 %d,110 %d,230" fill="none" stroke="#FF9A9A" stroke-width="2"/>'%(x,x+90,x+180))
        d.text(x+90,290,n,14)
    d.text(600,335,'THE PINK LINE IS THE PATH ITSELF. THE JOIN DECIDES WHAT HAPPENS ON THE OUTSIDE OF THE CORNER.',11)
    F['joins']=d
    # 2 miterlimit
    d=D(1200,360,'miterlimit'); d.text(600,26,'SHARP CORNERS GROW A SPIKE: miterlimit CUTS IT OFF',15)
    for i,(a,lim) in enumerate([(90,4),(40,4),(25,4)]):
        x=100+i*370; h=140; w=h*math.tan(math.radians(a/2))
        r=1/math.sin(math.radians(a/2)); cut=r>lim
        d.raw('<polyline points="%.1f,250 %d,%d %.1f,250" fill="none" stroke="#000" stroke-width="22" stroke-linejoin="miter" stroke-miterlimit="%d"/>'%(x+90-w,x+90,250-h,x+90+w,lim))
        d.text(x+90,300,'ANGLE %d DEG\nMITER RATIO %.1f'%(a,r),12)
        d.text(x+90,336,'BEVELLED' if cut else 'MITRED',12,fill='#c00' if cut else '#000')
    d.text(600,60,'DEFAULT miterlimit = 4: MITER LENGTH / STROKE WIDTH ABOVE 4 FALLS BACK TO A BEVEL',11)
    F['miterlimit']=d
    # 3 dasharray
    d=D(1200,380,'dash'); d.text(600,26,'stroke-dasharray: A PATTERN OF DASH, GAP, DASH, GAP...',15)
    for i,(da,lab) in enumerate([('none','none'),('20','20'),('20 10','20 10'),('30 8 4 8','30 8 4 8'),('1 14','1 14 + round caps')]):
        y=80+i*55
        cap=' stroke-linecap="round"' if 'round' in lab else ''
        dd='' if da=='none' else ' stroke-dasharray="%s"'%da
        d.raw('<line x1="300" y1="%d" x2="1100" y2="%d" stroke="#000" stroke-width="%d"%s%s/>'%(y,y,6 if 'round' not in lab else 8,dd,cap))
        d.text(280,y,lab,12,anchor='end')
    d.text(600,360,'THE NUMBERS ALTERNATE BETWEEN PAINTED AND SKIPPED LENGTHS, THEN REPEAT.',11)
    F['dash']=d
    # 4 dashoffset animation
    d=D(1200,360,'dashoffset'); d.text(600,26,'DRAWING A LINE ON: stroke-dashoffset SLIDES THE PATTERN',15)
    L=700
    for i,off in enumerate([700,525,350,175,0]):
        y=80+i*52; vis=L-off
        d.line(250,y,250+L,y,sw=1,stroke='#ddd')
        if vis>0: d.line(250,y,250+vis,y,sw=6)
        d.text(230,y,'offset '+str(off),12,anchor='end')
    d.text(600,345,'SET dasharray TO THE PATH LENGTH, THEN ANIMATE dashoffset FROM LENGTH TO 0.',11)
    F['dashoffset']=d
    # 5 gradients
    d=D(1200,400,'gradients'); d.text(600,26,'GRADIENTS ARE PAINT SERVERS: DEFINE ONCE, REFERENCE BY ID',15)
    d.raw('<defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FF9A9A"/><stop offset="0.5" stop-color="#FFF1A8"/><stop offset="1" stop-color="#A0B4FF"/></linearGradient><radialGradient id="rg"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#E0B0FF"/></radialGradient></defs>')
    d.raw('<rect x="100" y="80" width="420" height="160" fill="url(#lg)" stroke="#000"/>')
    d.raw('<circle cx="860" cy="160" r="90" fill="url(#rg)" stroke="#000"/>')
    d.text(310,270,'linearGradient\nx1 y1 -> x2 y2',12); d.text(860,285,'radialGradient\ncx cy r',12)
    d.text(310,330,'<stop offset="0" .../>\n<stop offset=".5" .../>\n<stop offset="1" .../>',11)
    d.text(860,345,'fill="url(#rg)"',12)
    F['gradients']=d
    # 6 clippath
    d=D(1200,360,'clip'); d.text(600,26,'clipPath: A STENCIL. INSIDE STAYS, OUTSIDE IS CUT AWAY',15)
    d.raw('<rect x="100" y="80" width="260" height="180" fill="#A0B4FF" stroke="#000"/>')
    d.circle(230,170,70,'none','#c00',2,'6 4')
    d.text(230,290,'SHAPE + CLIP PATH',12)
    d.arrow(380,170,470,170,sw=2)
    d.raw('<defs><clipPath id="cp"><circle cx="600" cy="170" r="70"/></clipPath></defs><rect x="470" y="80" width="260" height="180" fill="#A0B4FF" clip-path="url(#cp)"/>')
    d.text(600,290,'CLIPPED: HARD EDGE',12)
    d.raw('<defs><radialGradient id="mk"><stop offset="0.3" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient><mask id="mm"><circle cx="970" cy="170" r="90" fill="url(#mk)"/></mask></defs><rect x="840" y="80" width="260" height="180" fill="#A0B4FF" mask="url(#mm)"/>')
    d.text(970,290,'MASKED: SOFT EDGE\n(GREY = PARTLY SEE-THROUGH)',12)
    d.text(600,335,'A CLIP IS ON OR OFF. A MASK USES BRIGHTNESS, SO IT CAN FADE.',11)
    F['clip']=d
    # 7 use
    d=D(1200,360,'use'); d.text(600,26,'<symbol> + <use>: DRAW ONCE, STAMP MANY TIMES',15)
    d.box(100,80,260,120,'<symbol id="star">\n  <path d="..."/>\n</symbol>',WHITE,12)
    def star(x,y,r,fill):
        pts=[]
        for k in range(10):
            a=-math.pi/2+k*math.pi/5; rr=r if k%2==0 else r*0.42
            pts.append((x+rr*math.cos(a),y+rr*math.sin(a)))
        d.poly(pts,fill,BLACK,2)
    for i,(x,y,r,c) in enumerate([(520,130,40,YELLOW),(640,140,26,PINK),(750,120,34,BLUE),(870,145,20,GREEN),(980,125,44,PURPLE)]):
        star(x,y,r,c)
    d.arrow(360,140,440,140,sw=2)
    d.text(750,230,'<use href="#star" x="..." y="..." fill="..."/>  x5',12)
    d.text(600,310,'ONE DEFINITION IN THE FILE. EACH <use> IS A TINY REFERENCE, NOT A COPY OF THE PATH DATA.',11)
    F['use']=d
    # 8 transforms
    d=D(1200,400,'transforms'); d.text(600,26,'THE FOUR BASIC TRANSFORMS, APPLIED TO THE SAME L-SHAPE',15)
    L_='M0,0 L0,70 L40,70 L40,52 L18,52 L18,0 Z'
    labs=[('original',''),('translate(60 20)','translate(60,20)'),('rotate(30)','rotate(30)'),('scale(1.5 0.7)','scale(1.5,0.7)'),('skewX(25)','skewX(25)')]
    for i,(l,t) in enumerate(labs):
        x=70+i*225
        d.rect(x-30,70,200,230,'#fafafa','#ddd',1)
        d.raw('<path d="%s" transform="translate(%d,110) %s" fill="#FFF1A8" stroke="#000" stroke-width="2"/>'%(L_,x,t))
        d.raw('<path d="%s" transform="translate(%d,110)" fill="none" stroke="#999" stroke-dasharray="3 3"/>'%(L_,x))
        d.text(x+70,325,l,11)
    d.text(600,375,'GREY DOTTED = WHERE IT STARTED. EVERY TRANSFORM IS A 2D MATRIX UNDERNEATH.',11)
    F['transforms']=d
    # 9 matrix
    d=D(1200,360,'matrix'); d.text(600,26,'transform="matrix(a b c d e f)": ALL FOUR IN ONE',15)
    d.box(120,90,300,150,'| a  c  e |\n| b  d  f |\n| 0  0  1 |',LBLUE,18)
    d.text(270,270,'THE 3x3 MATRIX (LAST ROW IS FIXED)',11)
    rows=[['TRANSFORM','a b c d e f'],['translate(tx ty)','1 0 0 1 tx ty'],['scale(sx sy)','sx 0 0 sy 0 0'],['rotate(t)','cos sin -sin cos 0 0'],['skewX(t)','1 0 tan(t) 1 0 0']]
    d.table(520,90,rows,[220,300],44,12)
    d.text(600,330,'NESTED GROUPS MULTIPLY THEIR MATRICES, OUTERMOST FIRST.',11)
    F['matrix']=d
    # 10 rx ellipse
    d=D(1200,360,'rounded'); d.text(600,26,'rx AND ry ROUND A RECT; CIRCLE IS A RECT WITH rx = HALF THE SIDE',15)
    for i,(rx,l) in enumerate([(0,'rx=0'),(14,'rx=14'),(40,'rx=40'),(80,'rx=80 (capped at half)')]):
        x=80+i*280
        d.raw('<rect x="%d" y="90" width="160" height="160" rx="%d" fill="#C7D2FF" stroke="#000" stroke-width="2"/>'%(x,rx))
        d.text(x+80,285,l,12)
    d.text(600,335,'WIDTH = HEIGHT = 160, SO rx = 80 GIVES A PERFECT CIRCLE.',11)
    F['rounded']=d
    # 11 polygon vs polyline
    d=D(1200,340,'polyline'); d.text(600,26,'<polyline> STAYS OPEN. <polygon> CLOSES ITSELF',15)
    pts='0,100 60,0 120,100 180,20 240,100'
    for i,(tag,close) in enumerate([('polyline',False),('polygon',True)]):
        x=200+i*450
        d.raw('<%s points="%s" transform="translate(%d,90)" fill="#FFF1A8" stroke="#000" stroke-width="3"/>'%(tag,pts,x))
        d.text(x+120,250,'<%s points="..."/>'%tag,12)
        d.text(x+120,280,'LAST POINT NOT JOINED TO FIRST' if not close else 'LAST POINT JOINS THE FIRST',11)
    F['polyline']=d
    # 12 H V S smooth
    d=D(1200,380,'smooth'); d.text(600,26,'S MIRRORS THE PREVIOUS CONTROL POINT, SO CURVES JOIN WITHOUT A KINK',15)
    P0,C1,C2,P1=(100,260),(180,80),(300,80),(400,200)
    C3=(2*400-300,2*200-80); C4=(640,320); P2=(700,200)
    d.path('M100,260 C180,80 300,80 400,200 C500,320 640,320 700,200',sw=3)
    for p,c in [(P0,C1),(P1,C2),(P1,C3),(P2,C4)]: d.line(p[0],p[1],c[0],c[1],dash='4 4',stroke='#888')
    for p in (P0,P1,P2): d.circle(p[0],p[1],7,YELLOW,BLACK,2)
    for p in (C1,C2,C3,C4): d.circle(p[0],p[1],6,PINK,BLACK,1)
    d.text(800,120,'C 180 80 300 80 400 200\nS 640 320 700 200',13,anchor='start')
    d.text(800,190,'THE FIRST CONTROL POINT OF S\nIS WRITTEN FOR YOU: IT IS THE\nREFLECTION OF C2 THROUGH P1.',12,anchor='start')
    d.text(600,360,'THE THREE POINTS ON ONE STRAIGHT LINE (C2, P1, C3) KEEP THE TANGENT CONTINUOUS.',11)
    F['smooth']=d
    # 13 crisp at sizes
    d=D(1200,380,'crisp'); d.text(600,26,'ONE ICON, ANY SIZE: THE RENDERER REDOES THE MATHS',15)
    def icon(x,y,sz):
        k=sz/24
        d.raw('<g transform="translate(%s,%s) scale(%s)"><circle cx="12" cy="12" r="9" fill="#FFF1A8" stroke="#000" stroke-width="1.5"/><path d="M8,13 Q12,18 16,13" fill="none" stroke="#000" stroke-width="1.5"/><circle cx="9" cy="9.5" r="1" fill="#000"/><circle cx="15" cy="9.5" r="1" fill="#000"/></g>'%(x,y,k))
    x=100
    for sz in (16,32,64,128):
        icon(x,200-sz/2,sz); d.text(x+sz/2,300,'%dpx'%sz,12); x+=sz+90
    d.text(850,170,'viewBox="0 0 24 24"',13); d.text(850,200,'SAME 3 SHAPES, SAME ~200 BYTES',12)
    d.text(600,350,'A PNG WOULD NEED ONE FILE PER SIZE, AND STILL BLUR IN BETWEEN.',11)
    F['crisp']=d
    # 14 currentColor
    d=D(1200,360,'currentcolor'); d.text(600,26,'fill="currentColor": THE ICON INHERITS THE TEXT COLOUR FROM CSS',15)
    for i,(c,l) in enumerate([('#000','color: black'),('#c0392b','color: red'),('#2d5bd8','color: blue')]):
        x=130+i*350
        d.raw('<g transform="translate(%d,100) scale(5)"><path d="M12,2 L15,9 L22,9.5 L16.5,14 L18.5,21 L12,17 L5.5,21 L7.5,14 L2,9.5 L9,9 Z" fill="%s"/></g>'%(x,c))
        d.text(x+60,290,l,13)
    d.text(600,335,'ONE SVG FILE, THEMED BY THE PAGE: LIGHT MODE, DARK MODE, HOVER STATES.',11)
    F['currentcolor']=d
    # 15 node count cost
    d=D(1200,380,'nodecost'); d.text(600,26,'WHY HUGE SVGs GET SLOW: COST GROWS WITH THE NUMBER OF ELEMENTS',15)
    d.axes(140,70,860,240,'ELEMENTS IN THE FILE','RENDER TIME')
    d.plot(140,70,860,240,lambda t:t,0,1,0,1,sw=3)
    d.line(140,310,1000,310)
    d.text(1040,150,'SVG:\nGROWS WITH\nELEMENT COUNT',12,anchor='start')
    d.raw('<line x1="140" y1="260" x2="1000" y2="260" stroke="#2d5bd8" stroke-width="3"/>')
    d.text(1040,260,'PNG: FLAT,\nDECODE COST SET\nBY PIXELS',12,anchor='start')
    for t,l in [(0.1,'LOGO'),(0.35,'CHART'),(0.9,'MAP WITH\n50k PATHS')]:
        d.circle(140+860*t,310-240*t,6,YELLOW,BLACK,2); d.text(140+860*t,310-240*t-26,l,11)
    F['nodecost']=d
    # 16 filesize crossover curve
    d=D(1200,380,'convert'); d.text(600,26,'PICK THE FORMAT BY WHAT THE IMAGE IS',15)
    rows=[['CONTENT','BEST FORMAT','WHY'],['LOGO, ICON','SVG','FEW SHAPES, SHARP AT ANY SIZE'],['CHART, DIAGRAM','SVG','TEXT STAYS TEXT, STYLABLE'],['PHOTO','JPEG / WEBP / AVIF','MILLIONS OF UNRELATED PIXELS'],['SCREENSHOT','PNG / WEBP','FLAT AREAS, EXACT PIXELS'],['ANIMATED UI ART','SVG / LOTTIE','SCRIPTABLE, SMALL']]
    d.table(110,70,rows,[260,260,500],46,12)
    F['convert']=d
    d=D(1200,360,'paintorder'); d.text(600,26,'PAINTING ORDER: LATER ELEMENTS DRAW ON TOP. THERE IS NO z-index',15)
    d.rect(110,90,160,160,BLUE,BLACK,2); d.circle(250,200,70,PINK,BLACK,2); d.poly([(210,170),(330,170),(270,260)],YELLOW,BLACK,2)
    d.text(220,290,'RECT, THEN CIRCLE,\nTHEN TRIANGLE',12)
    d.box(500,90,260,160,'<rect .../>\n<circle .../>\n<polygon .../>',WHITE,13)
    d.text(900,150,'TO MOVE A SHAPE FORWARD,\nMOVE IT LOWER IN THE FILE.',12); d.text(900,215,'ORDER IN THE DOCUMENT IS\nORDER ON THE PAGE.',12)
    d.text(600,335,'WITHIN ONE <g>, THE GROUP IS PAINTED AS A UNIT AT ITS POSITION IN THE ORDER.',11)
    F['paintorder']=d
    return F
