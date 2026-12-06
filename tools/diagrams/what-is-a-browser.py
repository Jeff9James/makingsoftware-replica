from dg import *
import math as m
def node(d,x,y,t,fill=WHITE,r=28,size=12):
    d.circle(x,y,r,fill); d.text(x,y+4,t,size)
def figs():
    F={}
    # 1 architecture
    d=D(1200,520); d.title('THE PARTS OF A BROWSER')
    d.box(80,60,1040,60,'USER INTERFACE: ADDRESS BAR, TABS, BACK BUTTON',LPINK,13)
    d.box(80,150,1040,60,'BROWSER ENGINE: NAVIGATION AND HISTORY',LBLUE,13)
    d.box(80,240,330,110,'RENDERING ENGINE\nBLINK / WEBKIT / GECKO\nHTML + CSS -> PIXELS',LCYAN,12); d.box(435,240,330,110,'JAVASCRIPT ENGINE\nV8 / JAVASCRIPTCORE /\nSPIDERMONKEY',YELLOW,12); d.box(790,240,330,110,'NETWORKING\nHTTP, CACHE, COOKIES, TLS',LGREEN,12)
    d.box(80,380,1040,60,'STORAGE: COOKIES, LOCAL STORAGE, INDEXEDDB, CACHE',GREY,13)
    d.text(600,480,'THE UI IS THE SMALLEST PART. THE HARD PART IS RUNNING CODE FROM STRANGERS SAFELY.',12)
    F['arch']=d
    # 2 engines table
    d=D(1200,360); d.title('THREE FAMILIES OF ENGINE')
    rows=[['BROWSER','RENDERING','JAVASCRIPT'],['CHROME, EDGE, OPERA','BLINK','V8'],['SAFARI','WEBKIT','JAVASCRIPTCORE'],['FIREFOX','GECKO','SPIDERMONKEY']]
    d.table(150,60,rows,[360,260,330],58,14)
    F['engines']=d
    # 3 click to pixels overview
    d=D(1200,330); d.title('FROM ENTER KEY TO PIXELS')
    d.flow(25,120,['URL','NETWORK','HTML BYTES','DOM + CSSOM','LAYOUT','PAINT','COMPOSITE'],130,80,29,[LCYAN,LBLUE,LBLUE,LGREEN,YELLOW,LPINK,PINK],11)
    d.text(600,250,'EVERYTHING BELOW FOLLOWS ONE PAGE THROUGH THIS CHAIN',12)
    F['journey']=d
    # 4 URL parts
    d=D(1200,380); d.title('ANATOMY OF A URL')
    parts=[('https://',LBLUE,'SCHEME'),('example.com',LGREEN,'HOST'),(':443',YELLOW,'PORT'),('/blog/post',LCYAN,'PATH'),('?id=7',LPINK,'QUERY'),('#intro',GREY,'FRAGMENT')]
    x=50
    for t,f,l in parts:
        w=len(t)*17+24; d.box(x,120,w,70,t,f,14); d.text(x+w/2,225,l,12); x+=w+6
    d.text(600,310,'IF YOU TYPE JUST example.com THE BROWSER ADDS https:// FOR YOU',12)
    F['url']=d
    # 5 cache
    d=D(1200,420); d.title('THE CHEAPEST REQUEST IS THE ONE YOU DON\'T MAKE')
    d.box(80,160,200,80,'REQUEST',LCYAN,14); d.arrow(290,200,400,200); d.box(410,160,240,80,'IN CACHE AND\nSTILL FRESH?',YELLOW,13)
    d.arrow(660,180,800,110); d.text(730,125,'YES',12); d.box(810,70,300,70,'USE IT. NO NETWORK.',LGREEN,13)
    d.arrow(660,220,800,290); d.text(730,285,'NO',12); d.box(810,260,300,70,'GO TO THE SERVER',LPINK,13)
    F['cache']=d
    # 6 network setup
    d=D(1200,500); d.title('SETTING UP A CONNECTION')
    d.box(120,60,200,50,'BROWSER',LCYAN,14); d.box(880,60,200,50,'SERVER',LGREEN,14)
    d.line(220,110,220,440,dash='4 4'); d.line(980,110,980,440,dash='4 4')
    steps=[(150,'DNS: WHAT IS THE IP OF example.com?','L'),(210,'TCP HANDSHAKE (SYN, SYN-ACK, ACK)','B'),(280,'TLS HANDSHAKE: AGREE ON ENCRYPTION','B'),(350,'HTTP REQUEST: GET /','R'),(410,'HTTP RESPONSE: HTML STARTS FLOWING','L')]
    for y,l,dr in steps:
        if dr=='R': d.arrow(230,y,970,y)
        elif dr=='L': d.arrow(970,y,230,y)
        else: d.arrow(230,y,970,y,both=True)
        d.text(600,y-10,l,11)
    F['conn']=d
    # 7 HTTP anatomy
    d=D(1200,440); d.title('AN HTTP EXCHANGE')
    d.box(60,70,520,260,'',LBLUE); d.text(320,95,'REQUEST',13)
    for i,l in enumerate(['GET / HTTP/2','Host: example.com','Accept: text/html','Accept-Encoding: gzip, br','Cookie: session=abc123']): d.text(90,140+i*38,l,13,'start',caps=False)
    d.box(620,70,520,260,'',LGREEN); d.text(880,95,'RESPONSE',13)
    for i,l in enumerate(['HTTP/2 200 OK','Content-Type: text/html','Cache-Control: max-age=3600','','<!DOCTYPE html> ...']): d.text(650,140+i*38,l,13,'start',caps=False)
    d.text(600,390,'THE BROWSER STARTS WORKING ON THE FIRST BYTES. IT DOES NOT WAIT FOR THE END.',12)
    F['http']=d
    # 8 bytes -> tokens -> nodes -> DOM
    d=D(1200,330); d.title('FROM BYTES TO THE DOM')
    d.flow(30,120,['BYTES','CHARACTERS','TOKENS\n<h1>, TEXT, </h1>','NODES','DOM TREE'],190,80,40,[GREY,LBLUE,LCYAN,LGREEN,YELLOW],12)
    d.text(600,260,'DECODE THE ENCODING, THEN TOKENISE, MUCH LIKE A COMPILER\'S LEXER',12)
    F['htmlpipe']=d
    # 9 DOM tree
    d=D(1200,520); d.title('THE DOM: HTML AS A TREE')
    d.box(80,90,360,200,'',GREY)
    for i,l in enumerate(['<html>','  <body>','    <h1>Hello</h1>','    <p>Some <em>text</em></p>','  </body>','</html>']): d.text(100,125+i*30,l,12,'start',caps=False)
    d.arrow(450,190,540,190)
    node(d,800,80,'html',YELLOW,30); node(d,800,170,'body',LBLUE,30)
    node(d,680,270,'h1',LCYAN,26); node(d,920,270,'p',LCYAN,26)
    node(d,680,370,'"Hello"',WHITE,38,10); node(d,840,370,'"Some "',WHITE,38,10); node(d,1000,370,'em',LGREEN,26)
    node(d,1000,460,'"text"',WHITE,36,10)
    for a,b in [((800,110),(800,140)),((780,195),(690,246)),((820,195),(910,246)),((680,296),(680,332)),((905,294),(850,333)),((935,293),(990,345)),((1000,396),(1000,424))]: d.line(*a,*b)
    F['dom']=d
    # 10 error recovery
    d=D(1200,380); d.title('HTML NEVER REJECTS A PAGE')
    d.box(80,90,400,120,'<p>one\n<p>two\n<b>bold <i>both</b> italic</i>',PINK,13); d.arrow(500,150,640,150)
    d.box(660,90,440,120,'THE SPEC DESCRIBES EXACTLY\nHOW TO REPAIR IT, SO EVERY\nBROWSER BUILDS THE SAME TREE',LGREEN,12)
    d.text(600,290,'OLD PAGES DEPENDED ON SLOPPY PARSING. THE STANDARD KEPT IT.',12)
    F['forgive']=d
    # 11 preload scanner
    d=D(1200,420); d.title('THE PRELOAD SCANNER RUNS AHEAD OF THE PARSER')
    d.rect(80,100,1040,40,GREY); d.text(600,125,'HTML STREAM',12)
    d.rect(80,100,300,40,LBLUE); d.text(230,125,'PARSER IS HERE',11)
    d.rect(380,100,420,40,LGREEN); d.text(590,125,'SCANNER IS HERE, LOOKING FOR URLS',11)
    for x,l in [(450,'style.css'),(580,'logo.png'),(710,'app.js')]: d.arrow(x,145,x,215); d.box(x-60,220,120,44,l,YELLOW,11)
    d.text(600,330,'DOWNLOADS START AS SOON AS A URL IS SPOTTED, SO THE NETWORK IS NEVER IDLE',12)
    F['preload']=d
    # 12 script blocking
    d=D(1200,480); d.title('A PLAIN SCRIPT STOPS THE PARSER')
    d.text(60,75,'PLAIN',12,'start'); d.text(60,185,'DEFER',12,'start'); d.text(60,295,'ASYNC',12,'start')
    # plain
    d.rect(150,60,200,36,LBLUE); d.rect(350,60,250,36,PINK); d.text(475,83,'DOWNLOAD + RUN',10); d.rect(600,60,300,36,LBLUE); d.text(250,83,'PARSE',10); d.text(750,83,'PARSE',10)
    d.rect(150,170,650,36,LBLUE); d.text(475,193,'PARSE',10); d.rect(250,214,400,20,PINK); d.text(450,229,'DOWNLOAD IN PARALLEL',9); d.rect(800,170,100,36,YELLOW); d.text(850,193,'RUN',10)
    d.rect(150,280,650,36,LBLUE); d.text(475,303,'PARSE',10); d.rect(250,324,300,20,PINK); d.text(400,339,'DOWNLOAD',9); d.rect(550,280,100,36,YELLOW); d.text(600,303,'RUN',10)
    d.text(600,420,'DEFER: RUN AFTER PARSING. ASYNC: RUN THE MOMENT IT ARRIVES.',12)
    F['scripts']=d
    # 13 CSSOM cascade
    d=D(1200,460); d.title('THE CASCADE DECIDES WHICH RULE WINS')
    d.box(80,80,320,60,'BROWSER DEFAULT\np { color: black }',GREY,12); d.box(80,170,320,60,'PAGE STYLESHEET\n.note { color: gray }',LBLUE,12); d.box(80,260,320,60,'INLINE / ID\n#intro { color: red }',LPINK,12)
    for y in (110,200,290): d.arrow(410,y,540,200)
    d.box(550,150,260,100,'SORT BY:\n1 IMPORTANCE\n2 SPECIFICITY\n3 ORDER',YELLOW,12); d.arrow(820,200,920,200); d.box(930,160,200,80,'COMPUTED\ncolor: red',LGREEN,13)
    d.text(600,390,'#id BEATS .class BEATS tag. UNSET PROPERTIES MAY BE INHERITED.',12)
    F['cascade']=d
    # 14 specificity
    d=D(1200,360); d.title('SPECIFICITY: HOW PRECISELY A SELECTOR POINTS')
    rows=[['SELECTOR','WEIGHT'],['p','LOW'],['.note','MEDIUM'],['#intro','HIGH'],['style="..."','HIGHEST']]
    d.table(250,50,rows,[420,260],50,14,fills=lambda r,c:[WHITE,LGREEN,LCYAN,LBLUE,LPINK][r] if c==1 else WHITE)
    F['spec']=d
    # 15 selector matching
    d=D(1200,420); d.title('SELECTORS ARE MATCHED RIGHT TO LEFT')
    d.box(80,70,300,60,'.nav a',YELLOW,18)
    d.text(80,190,'1. FIND EVERY a',13,'start'); d.text(80,230,'2. FOR EACH, DOES IT HAVE A .nav ANCESTOR?',13,'start')
    for i,(l,f) in enumerate([('nav',LBLUE),('ul',GREY),('li',GREY),('a',LGREEN)]): d.box(700+i*0,80+i*68,160,50,l,f,13) ; 
    for i in range(3): d.arrow(780,132+i*68,780,146+i*68)
    d.text(900,110,'CHECK UPWARDS',11,'start'); d.arrow(900,330,900,120) if False else None
    d.text(600,390,'MOST ELEMENTS FAIL FAST AT THE FIRST STEP, WHICH IS WHY THIS IS QUICK',12)
    F['selector']=d
    # 16 CSS render blocking
    d=D(1200,380); d.title('CSS BLOCKS RENDERING. HTML DOES NOT.')
    d.text(60,100,'HTML',12,'start'); d.rect(150,80,500,40,LBLUE); d.text(60,200,'CSS',12,'start'); d.rect(150,180,700,40,LPINK)
    d.line(850,70,850,250,sw=3,stroke='#d33'); d.text(850,270,'FIRST PAINT',12)
    d.text(600,320,'WITHOUT THIS RULE YOU WOULD SEE THE UNSTYLED PAGE, THEN A JUMP',12)
    F['cssblock']=d
    # 17 render tree
    d=D(1200,460); d.title('THE RENDER TREE: ONLY WHAT WILL BE DRAWN')
    d.text(300,60,'DOM',13); d.text(900,60,'RENDER TREE',13)
    node(d,300,110,'html',YELLOW); node(d,200,210,'head',PINK); node(d,400,210,'body',LBLUE)
    node(d,330,320,'div\nnone',PINK,34,9); node(d,470,320,'p',LGREEN)
    for a,b in [((290,135),(210,185)),((310,135),(390,185)),((385,235),(340,290)),((410,235),(460,295))]: d.line(*a,*b)
    d.arrow(560,200,700,200)
    node(d,900,130,'body',LBLUE); node(d,900,240,'p',LGREEN); node(d,1040,240,'::before',LCYAN,40,9); d.line(900,158,900,212); d.line(915,215,1020,215) if False else None
    d.text(900,330,'HEAD AND display:none ARE LEFT OUT',12); d.text(900,365,'::before AND ::after APPEAR HERE',12)
    F['rendertree']=d
    # 18 box model
    d=D(1200,500); d.title('THE BOX MODEL')
    d.rect(250,60,700,340,LPINK); d.text(280,85,'MARGIN',12,'start')
    d.rect(300,110,600,240,YELLOW); d.text(330,135,'BORDER',12,'start')
    d.rect(350,160,500,140,LGREEN); d.text(380,185,'PADDING',12,'start')
    d.rect(420,200,360,60,LBLUE); d.text(600,236,'CONTENT',14)
    d.text(600,450,'EVERY ELEMENT BECOMES NESTED RECTANGLES',12)
    F['boxmodel']=d
    # 19 layout pass
    d=D(1200,480); d.title('LAYOUT: WIDTH FLOWS DOWN, HEIGHT FLOWS UP')
    d.box(120,80,400,300,'',GREY); d.text(320,105,'PARENT',13); d.box(150,140,340,80,'CHILD 1',LBLUE,13); d.box(150,240,340,80,'CHILD 2',LBLUE,13)
    d.arrow(580,120,580,220); d.text(600,170,'"YOU HAVE 340px OF WIDTH"',12,'start')
    d.arrow(580,330,580,250); d.text(600,300,'"I NEED 80px OF HEIGHT"',12,'start')
    d.text(600,430,'TEXT IS THE EXPENSIVE PART: HEIGHT DEPENDS ON WHERE EACH LINE BREAKS',12)
    F['layoutflow']=d
    # 20 flexbox & grid
    d=D(1200,460); d.title('FLEXBOX AND GRID')
    d.text(300,60,'FLEXBOX: ONE AXIS',13); d.text(900,60,'GRID: TWO AXES',13)
    for i,w in enumerate([100,180,120]): d.box(110+sum([100,180,120][:i])+i*10,100,w,70,'',[LBLUE,LGREEN,YELLOW][i])
    d.text(300,215,'ITEMS GROW AND SHRINK TO FILL THE ROW',11)
    d.grid(700,100,3,3,70,lambda r,c:([LBLUE,LGREEN,YELLOW,LPINK,LCYAN][(r*3+c)%5],''),size=11)
    d.text(805,335,'TRACKS SIZED BY CONSTRAINTS',11)
    F['flexgrid']=d
    # 21 reflow ripple
    d=D(1200,440); d.title('ONE CHANGE CAN RIPPLE THROUGH THE WHOLE PAGE')
    d.box(120,70,280,60,'IMAGE GETS TALLER',PINK,12)
    for i,l in enumerate(['HEADING','PARAGRAPH','BUTTON','FOOTER']): d.box(120,160+i*55,280,45,l,GREY,11)
    d.arrow(430,200,560,200); 
    for i,l in enumerate(['HEADING','PARAGRAPH','BUTTON','FOOTER']): d.box(600,205+i*55,280,45,l,LBLUE,11)
    d.box(600,70,280,100,'IMAGE (TALLER)',PINK,12)
    d.text(1000,200,'EVERYTHING BELOW\nMOVES DOWN',12)
    F['reflow']=d
    # 22 layout thrash
    d=D(1200,380); d.title('FORCED SYNCHRONOUS LAYOUT')
    d.box(80,80,300,60,'CHANGE A STYLE',LPINK,13); d.arrow(390,110,480,110); d.box(490,80,300,60,'READ offsetHeight',YELLOW,13); d.arrow(800,110,890,110); d.box(900,80,220,60,'LAYOUT NOW',PINK,13)
    d.text(600,200,'THE BROWSER MUST RE-RUN LAYOUT IMMEDIATELY TO GIVE A CORRECT ANSWER',12)
    d.text(600,240,'DO THAT IN A LOOP AND THE PAGE CRAWLS',12); d.text(600,300,'FIX: READ ALL THE VALUES FIRST, THEN WRITE ALL THE CHANGES',13)
    F['thrash']=d
    # 23 paint records
    d=D(1200,440); d.title('PAINT: A LIST OF DRAWING INSTRUCTIONS')
    d.box(80,70,420,240,'',GREY)
    for i,l in enumerate(['DRAW RECT (0,0,800,60) #1E3A8A','DRAW TEXT "Hello" AT (20,40)','DRAW IMAGE logo.png AT (700,8)','CLIP TO ROUNDED CORNER','DRAW RECT (0,60,800,500) #FFF']): d.text(100,105+i*42,l,11,'start')
    d.arrow(520,190,640,190)
    d.box(650,120,400,140,'DISPLAY LIST\nA RECIPE. NO PIXELS YET.',YELLOW,14)
    F['paint']=d
    # 24 stacking
    d=D(1200,460); d.title('STACKING: BACK TO FRONT')
    for i,(l,f) in enumerate([('BACKGROUNDS',LPINK),('BORDERS',LBLUE),('CONTENT',LGREEN),('HIGHER z-index',YELLOW)]):
        d.box(180+i*60,70+i*65,420,60,l,f,12)
    d.text(900,200,'THE PAINTER\'S ALGORITHM:\nFAR THINGS FIRST,\nNEAR THINGS ON TOP',12,'start')
    F['stacking']=d
    # 25 raster
    d=D(1200,420); d.title('RASTERISATION: DISPLAY LIST TO PIXELS')
    d.box(60,130,300,100,'DISPLAY LIST',YELLOW,14); d.arrow(370,180,460,180); d.box(470,130,300,100,'GRAPHICS LIBRARY\nSKIA / CORE GRAPHICS',LBLUE,12); d.arrow(780,180,870,180); d.box(880,130,260,100,'PIXELS\nFILL SHAPES, ANTI-ALIAS,\nDRAW GLYPH OUTLINES',LGREEN,11)
    d.text(600,300,'THE SAME TECHNIQUES FROM THE RASTERISATION CHAPTER',12)
    F['raster']=d
    # 26 layers+tiles
    d=D(1200,480); d.title('LAYERS AND TILES')
    d.rect(100,70,300,260,WHITE); d.text(250,50,'PAGE',12)
    for i in range(3):
        for j in range(4): d.rect(100+i*100,70+j*65,100,65,LBLUE if (i+j)%2 else LCYAN)
    d.rect(100,70,300,130,'none',BLACK,2); d.text(250,355,'VISIBLE TILES ARE DRAWN FIRST',11)
    d.box(520,100,240,70,'LAYER: PAGE',LBLUE,13); d.box(560,190,240,70,'LAYER: FIXED HEADER',LPINK,13); d.box(600,280,240,70,'LAYER: ANIMATED CARD',YELLOW,13)
    d.text(1000,200,'EACH LAYER IS A\nTEXTURE ON THE GPU',12)
    F['layers']=d
    # 27 compositing
    d=D(1200,430); d.title('COMPOSITING: STACK THE LAYERS')
    d.box(60,70,220,80,'LAYER 1',LBLUE,13); d.box(60,170,220,80,'LAYER 2',LPINK,13); d.box(60,270,220,80,'LAYER 3',YELLOW,13)
    for y in (110,210,310): d.arrow(290,y,460,210)
    d.box(470,150,260,120,'GPU COMPOSITOR\nPOSITION, TRANSFORM,\nOPACITY',LCYAN,12); d.arrow(740,210,880,210); d.box(890,160,240,100,'FINAL IMAGE',LGREEN,14)
    d.text(600,390,'SCROLLING JUST SLIDES TEXTURES. NO LAYOUT, NO PAINT.',13)
    F['composite']=d
    # 28 pipeline cost
    d=D(1200,500); d.title('WHAT EACH KIND OF CHANGE FORCES')
    rows=[['CHANGE','LAYOUT','PAINT','COMPOSITE','COST'],['width, top','YES','YES','YES','HIGH'],['color, background','no','YES','YES','MEDIUM'],['transform, opacity','no','no','YES','LOW']]
    d.table(80,70,rows,[300,150,150,180,200],64,14,fills=lambda r,c:(PINK if v_(rows,r,c)=='YES' else LGREEN if v_(rows,r,c) in('no','LOW') else YELLOW if v_(rows,r,c)=='MEDIUM' else WHITE) if r>0 and c>0 else WHITE)
    d.text(600,390,'ANIMATE transform AND opacity, NOT top OR width',14)
    F['costtable']=d
    # 29 event loop
    d=D(1200,480); d.title('THE EVENT LOOP')
    d.flow(60,90,['TASK QUEUE\nCLICKS, TIMERS,\nNETWORK','RUN ONE\nTASK','RUN\nMICROTASKS','RENDER IF\nIT IS TIME'],220,100,60,[LBLUE,YELLOW,LCYAN,LGREEN],12)
    d.line(1050,240,1050,330); d.line(1050,330,170,330); d.line(170,330,170,192,arrow=True)
    d.text(600,400,'ONE MAIN THREAD. ONE THING AT A TIME. EVERYTHING ELSE WAITS ITS TURN.',13)
    F['eventloop']=d
    # 30 long task jank
    d=D(1200,440); d.title('A LONG TASK FREEZES THE PAGE')
    d.text(60,100,'GOOD',12,'start'); d.text(60,220,'BAD',12,'start')
    for i in range(8): d.rect(130+i*120,80,30,36,LBLUE); d.rect(160+i*120,80,90,36,LGREEN); 
    d.rect(130,200,100,36,LBLUE); d.rect(230,200,500,36,PINK); d.text(480,224,'200 ms SCRIPT',12); d.rect(730,200,100,36,LGREEN)
    d.text(780,170,'CLICKS AND ANIMATION WAIT',11); d.text(600,320,'KEEP TASKS UNDER ABOUT 50 ms',13)
    F['longtask']=d
    # 31 frame budget
    d=D(1200,420); d.title('16 MILLISECONDS PER FRAME AT 60 HZ')
    d.rect(100,120,1000,70,GREY)
    for l,w,f in [('SCRIPT',300,LBLUE),('STYLE',120,LCYAN),('LAYOUT',200,YELLOW),('PAINT',150,LPINK),('COMPOSITE',100,LGREEN)]:
        pass
    x=100
    for l,w,f in [('SCRIPT',280,LBLUE),('STYLE',120,LCYAN),('LAYOUT',200,YELLOW),('PAINT',200,LPINK),('COMPOSITE',120,LGREEN)]:
        d.box(x,120,w,70,l,f,11); x+=w
    d.text(100,230,'0 ms',11,'start'); d.text(1100,230,'16.6 ms',11,'end')
    d.text(600,290,'MISS THE DEADLINE AND THE FRAME IS SKIPPED: JANK',13)
    d.text(600,330,'requestAnimationFrame RUNS YOUR CODE AT THE START OF EACH FRAME',12)
    F['frame']=d
    # 32 same origin
    d=D(1200,480); d.title('THE SAME-ORIGIN POLICY')
    d.box(80,80,380,100,'https://example.com:443\nSCHEME + HOST + PORT = ORIGIN',LGREEN,12)
    d.box(80,230,380,60,'evil.com PAGE',PINK,13); d.arrow(470,260,640,260); d.box(650,230,450,60,'LOAD IMAGES, SCRIPTS, STYLES: ALLOWED',LGREEN,11)
    d.arrow(470,330,640,330); d.box(650,300,450,60,'READ mail.example.com DATA: BLOCKED',PINK,11)
    d.text(600,420,'PAGES CAN USE OTHER SITES\' RESOURCES, BUT NOT READ THEIR DATA',12)
    F['origin']=d
    # 33 site isolation
    d=D(1200,480); d.title('MULTI-PROCESS BROWSER AND SANDBOXES')
    d.box(430,60,340,70,'BROWSER PROCESS\nUI, NETWORK, DISK',LBLUE,12)
    for i,(l,f) in enumerate([('TAB: example.com',LGREEN),('TAB: mail.com',LCYAN),('TAB: evil.com',PINK)]):
        x=80+i*380; d.box(x,230,340,120,'',f); d.text(x+170,260,l,13); d.text(x+170,300,'OWN PROCESS',11); d.text(x+170,325,'SANDBOXED: NO FILES, NO OS CALLS',10)
        d.arrow(600,135,x+170,225)
    d.text(600,420,'IF ONE RENDERER IS HIJACKED, THE DAMAGE STAYS INSIDE ITS SANDBOX',12)
    F['isolation']=d
    # 34 Spectre
    d=D(1200,380); d.title('SPECTRE: SPECULATION LEAKS THROUGH TIMING')
    d.flow(60,110,['CPU SPECULATES\nPAST A CHECK','LEAVES A TRACE\nIN THE CACHE','JS TIMER\nMEASURES IT','SECRET\nLEAKS'],240,90,50,[LBLUE,YELLOW,LPINK,PINK],12)
    d.text(600,260,'BROWSER FIXES: COARSER TIMERS, STRICTER PROCESS ISOLATION',12)
    F['spectre']=d
    # 35 HTTPS chain
    d=D(1200,380); d.title('HTTPS PROTECTS THE JOURNEY')
    d.box(60,110,200,70,'YOU',LCYAN,14); d.box(480,110,240,70,'WI-FI / ISP\n(CAN SEE ENCRYPTED BYTES)',GREY,11); d.box(940,110,200,70,'SERVER',LGREEN,14)
    d.line(260,145,480,145,sw=3,stroke='#2244ff'); d.line(720,145,940,145,sw=3,stroke='#2244ff')
    d.text(600,230,'CERTIFICATES PROVE IT IS THE REAL SERVER. ENCRYPTION STOPS READING OR EDITING.',12)
    F['https']=d
    # 36 everything in a browser
    d=D(1200,500); d.title('A BROWSER IS ALL OF THESE AT ONCE')
    items=['HTML PARSER','CSS ENGINE','LAYOUT ENGINE','GRAPHICS LIBRARY','FONT RENDERER','JS VM + JIT','NETWORK STACK','MEDIA PLAYER','CRYPTO LIBRARY','DATABASE','SANDBOX','UI']
    for i,l in enumerate(items):
        x=70+(i%4)*270; y=80+(i//4)*110; d.box(x,y,240,80,l,[LBLUE,LGREEN,YELLOW,LPINK][(i+i//4)%4],13)
    d.text(600,440,'AND IT HAS TO BE FAST, ON A PHONE, ON A BAD CONNECTION, WITH A HUNDRED SCRIPTS RUNNING',12)
    F['everything']=d
    return F
def v_(rows,r,c): return rows[r][c]
