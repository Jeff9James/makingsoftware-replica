from dg import *
import math as m
def node(d,x,y,t,fill=WHITE,r=28,size=13):
    d.circle(x,y,r,fill); d.text(x,y+5,t,size)
def figs():
    F={}
    # 1 two routes
    d=D(1200,460); d.title('TWO ROUTES FROM SOURCE TO A RUNNING PROGRAM')
    d.box(80,190,200,80,'SOURCE\nCODE',LCYAN,14)
    d.box(420,70,260,80,'COMPILER\nTRANSLATES ONCE',LBLUE,13); d.box(770,70,300,80,'MACHINE CODE FILE\nRUNS ON ITS OWN',LGREEN,13)
    d.box(420,310,260,80,'INTERPRETER\nREADS AND ACTS EVERY TIME',LPINK,13); d.box(770,310,300,80,'THE RESULT',YELLOW,13)
    d.arrow(290,215,410,120); d.arrow(290,245,410,350); d.arrow(690,110,760,110); d.arrow(690,350,760,350)
    F['routes']=d
    # 2 pipeline
    d=D(1200,400); d.title('THE COMPILER PIPELINE')
    d.flow(30,140,['LEXER','PARSER','SEMANTIC\nANALYSIS','IR','OPTIMISER','BACK END','LINKER'],130,80,27,[LBLUE,LBLUE,LBLUE,YELLOW,LPINK,LGREEN,LGREEN],11)
    d.brace(30,30+3*157-27,250,'FRONT END: UNDERSTAND THE TEXT',False,12)
    d.brace(30+3*157,30+4*157-27,250,'MIDDLE',False,12)
    d.brace(30+4*157,30+7*157-27,250,'BACK END: MAKE MACHINE CODE',False,12)
    F['pipeline']=d
    # 3 syntax error vs semantic error
    d=D(1200,400); d.title('SYNTAX ERRORS VS SEMANTIC ERRORS')
    d.box(100,70,480,80,'total = (price * 3 + 2',PINK,14); d.text(340,185,'MISSING BRACKET: THE PARSER GIVES UP',12)
    d.box(620,70,480,80,'total = "hello" * true',PINK,14); d.text(860,185,'GRAMMATICAL, MEANINGLESS: SEMANTIC ANALYSIS',12)
    d.box(100,240,480,70,'"COLOURLESS GREEN IDEAS SLEEP FURIOUSLY"',LBLUE,12); d.text(340,335,'VALID ENGLISH, NO MEANING',12)
    F['errors']=d
    # 4 symbol table
    d=D(1200,430); d.title('SEMANTIC ANALYSIS KEEPS A TABLE OF NAMES')
    d.table(100,70,[['NAME','KIND','TYPE'],['price','VARIABLE','NUMBER'],['total','VARIABLE','NUMBER'],['sum_to','FUNCTION','(NUMBER) -> NUMBER']],[160,200,260],56,13)
    d.box(800,80,300,56,'total = price * "x"',WHITE,13); d.arrow(950,140,950,190); d.box(800,195,300,70,'ERROR: CANNOT MULTIPLY\nNUMBER BY TEXT',PINK,12)
    d.text(600,380,'EVERY USE OF A NAME IS CHECKED AGAINST ITS DECLARATION',12)
    F['symtab']=d
    # 5 IR translation
    d=D(1200,400); d.title('FROM THE TREE TO THREE-ADDRESS CODE')
    d.box(80,90,360,70,'total = price * 3 + 2',LCYAN,15); d.arrow(450,125,540,125)
    for i,l in enumerate(['t1 = price * 3','t2 = t1 + 2','total = t2']): d.box(550,70+i*60,300,50,l,YELLOW,14)
    d.text(1000,170,'ONE SMALL OPERATION\nPER LINE.\nUNLIMITED TEMPORARIES.',12)
    d.text(600,330,'LOOKS LIKE ASSEMBLY, BUT FOR NO PARTICULAR PROCESSOR',12)
    F['ir']=d
    # 6 N x M
    d=D(1200,500); d.title('5 LANGUAGES x 4 PROCESSORS: 20 COMPILERS, OR 9 PIECES')
    langs=['C','RUST','SWIFT','GO','JULIA']; cpus=['x86','ARM','RISC-V','WASM']
    for i,l in enumerate(langs):
        d.box(60,60+i*70,130,50,l,LBLUE,13); d.arrow(200,85+i*70,470,235)
    d.box(480,175,240,120,'ONE SHARED IR\n(LLVM)',YELLOW,15)
    for i,c in enumerate(cpus):
        d.box(1010,80+i*90,130,50,c,LGREEN,13); d.arrow(730,235,1000,105+i*90)
    d.text(600,450,'5 + 4 = 9 PIECES INSTEAD OF 5 x 4 = 20. A NEW LANGUAGE ONLY NEEDS TO EMIT IR.',12)
    F['llvm']=d
    # 7 SSA
    d=D(1200,380); d.title('STATIC SINGLE ASSIGNMENT: EVERY VARIABLE IS SET ONCE')
    d.box(120,90,300,110,'x = 1\nx = x + 1\ny = x * 2',GREY,14); d.arrow(440,145,560,145)
    d.box(580,90,300,110,'x1 = 1\nx2 = x1 + 1\ny1 = x2 * 2',LGREEN,14)
    d.text(600,290,'NOW EVERY VALUE HAS EXACTLY ONE ORIGIN. THE OPTIMISER LOVES THAT.',12)
    F['ssa']=d
    # 8 constant folding
    d=D(1200,330); d.title('CONSTANT FOLDING')
    d.box(120,100,360,80,'seconds = 60 * 60 * 24',GREY,15); d.arrow(500,140,640,140); d.box(660,100,300,80,'seconds = 86400',LGREEN,15)
    d.text(600,250,'THE MULTIPLICATION HAPPENS WHILE COMPILING, NOT WHILE RUNNING',12)
    F['fold']=d
    # 9 dead code
    d=D(1200,380); d.title('DEAD CODE ELIMINATION')
    d.box(100,70,420,200,'a = compute()\nb = a * 2     <- NEVER USED\nif (false) { log() }\nreturn a',GREY,13)
    d.arrow(540,170,660,170)
    d.box(680,70,420,200,'a = compute()\nreturn a',LGREEN,14)
    F['dead']=d
    # 10 CSE
    d=D(1200,380); d.title('COMMON SUBEXPRESSION ELIMINATION')
    d.box(100,70,420,130,'p = (a + b) * 2\nq = (a + b) * 3',GREY,14); d.arrow(540,135,660,135)
    d.box(680,70,420,130,'t = a + b\np = t * 2\nq = t * 3',LGREEN,14)
    d.text(600,280,'COMPUTE IT ONCE, REUSE THE RESULT',13)
    F['cse']=d
    # 11 inlining
    d=D(1200,460); d.title('INLINING: PASTE THE FUNCTION INTO ITS CALLER')
    d.box(60,70,500,170,'',GREY); d.text(310,95,'BEFORE',11)
    d.text(80,140,'function sq(x) { return x * x }',12,'start',caps=False); d.text(80,175,'y = sq(a) + 1',12,'start',caps=False)
    d.text(80,215,'CALL, JUMP, STACK FRAME, RETURN',11,'start')
    d.arrow(580,150,640,150)
    d.box(660,70,480,170,'',LGREEN); d.text(900,95,'AFTER',11); d.text(680,150,'y = a * a + 1',14,'start',caps=False)
    d.text(680,200,'NO CALL. AND NOW EVERYTHING ELSE CAN OPTIMISE ACROSS IT.',11,'start')
    d.text(600,330,'THE SAVED JUMP IS THE SMALL WIN. VISIBILITY ACROSS THE BOUNDARY IS THE BIG ONE.',12)
    F['inline']=d
    # 12 loop invariant
    d=D(1200,420); d.title('LOOP-INVARIANT CODE MOTION')
    d.box(80,70,480,200,'for i in 0..1000:\n    k = width * height\n    a[i] = i * k',GREY,13); d.arrow(580,170,660,170)
    d.box(680,70,460,200,'k = width * height\nfor i in 0..1000:\n    a[i] = i * k',LGREEN,13)
    d.text(320,310,'k IS RECOMPUTED 1000 TIMES',12); d.text(910,310,'k IS COMPUTED ONCE',12)
    F['licm']=d
    # 13 unrolling
    d=D(1200,420); d.title('LOOP UNROLLING')
    d.box(80,70,480,200,'for i in 0..8:\n    work(i)\n(8 TESTS, 8 JUMPS)',GREY,13); d.arrow(580,170,660,170)
    d.box(680,70,460,200,'for i in 0..8 step 4:\n    work(i) work(i+1)\n    work(i+2) work(i+3)\n(2 TESTS, 2 JUMPS)',LGREEN,13)
    d.text(600,330,'FEWER JUMPS, MORE INSTRUCTIONS IN A ROW FOR THE PROCESSOR TO OVERLAP',12)
    F['unroll']=d
    # 14 vectorisation
    d=D(1200,420); d.title('VECTORISATION: ADD FOUR AT A TIME')
    d.text(300,70,'SCALAR: 1 ADD PER STEP',13); d.text(900,70,'SIMD: 4 ADDS PER STEP',13)
    for i in range(4): d.box(130,95+i*55,160,44,'a%d + b%d'%(i,i),GREY,12); d.text(325,125+i*55,'STEP %d'%(i+1),11,'start')
    d.box(740,95,300,180,'a0..a3 + b0..b3',LGREEN,14); d.text(890,300,'STEP 1',11)
    d.text(600,380,'ONE INSTRUCTION, FOUR OR EIGHT LANES',12)
    F['simd']=d
    # 15 sum loop to formula
    d=D(1200,420); d.title('THE COMPILER RECOGNISES WHAT A LOOP COMPUTES')
    d.box(80,70,480,200,'total = 0\nfor i = 1 to n:\n    total += i\nreturn total',GREY,14); d.arrow(580,170,660,170)
    d.box(680,70,460,200,'return n * (n + 1) / 2',LGREEN,15)
    d.text(320,310,'N STEPS',13); d.text(910,310,'3 INSTRUCTIONS',13)
    d.text(600,380,'WRITE CLEAR CODE. THE OPTIMISER WILL DO THE CLEVERNESS.',12)
    F['sumloop']=d
    # 16 as-if rule
    d=D(1200,380); d.title('THE AS-IF RULE')
    d.box(120,100,360,100,'WHAT THE SOURCE SAYS',LBLUE,14); d.box(720,100,360,100,'WHAT THE MACHINE DOES',LGREEN,14)
    d.line(480,150,720,150,sw=2); d.text(600,130,'SAME OBSERVABLE RESULT',12)
    d.text(600,270,'REORDER, MERGE, DELETE: ALLOWED, AS LONG AS NOBODY CAN TELL.',12); d.text(600,305,'THAT IS WHY OPTIMISED BUILDS ARE HARD TO DEBUG.',12)
    F['asif']=d
    # 17 instruction selection
    d=D(1200,380); d.title('INSTRUCTION SELECTION: SPOT THE PATTERN')
    d.box(100,90,320,100,'t1 = a * b\nt2 = t1 + c',GREY,14); d.arrow(440,140,540,140)
    d.box(560,90,340,100,'fma r1, a, b, c\n(ONE MULTIPLY-ADD)',LGREEN,13)
    d.text(600,290,'ONE INSTRUCTION INSTEAD OF TWO, IF THE CHIP OFFERS IT',12)
    F['isel']=d
    # 18 register allocation graph
    d=D(1200,500); d.title('REGISTER ALLOCATION IS MAP COLOURING')
    pts={'a':(300,160),'b':(550,110),'c':(800,160),'d':(420,330),'e':(680,330)}
    cols={'a':LBLUE,'b':LPINK,'c':LBLUE,'d':LPINK,'e':YELLOW}
    edges=[('a','b'),('b','c'),('a','d'),('b','d'),('b','e'),('c','e'),('d','e'),('a','e')]
    for u,v in edges: d.line(*pts[u],*pts[v])
    for k,(x,y) in pts.items(): node(d,x,y,k,cols[k],30,16)
    d.text(1000,220,'TWO VALUES\nALIVE AT ONCE\nGET AN EDGE',12,'start'); d.text(1000,320,'COLOUR = REGISTER',12,'start')
    d.text(600,450,'RUN OUT OF COLOURS AND A VALUE SPILLS TO MEMORY',12)
    F['regalloc']=d
    # 19 scheduling
    d=D(1200,420); d.title('INSTRUCTION SCHEDULING: START SLOW LOADS EARLY')
    d.text(300,70,'BEFORE: CPU WAITS',13); d.text(900,70,'AFTER: CPU STAYS BUSY',13)
    for i,(l,f,w) in enumerate([('load x',PINK,0),('(wait)',GREY,0),('(wait)',GREY,0),('use x',LBLUE,0)]): d.box(150,95+i*60,300,48,l,f,12)
    for i,(l,f) in enumerate([('load x',PINK),('other work',LGREEN),('other work',LGREEN),('use x',LBLUE)]): d.box(750,95+i*60,300,48,l,f,12)
    d.text(600,370,'SAME INSTRUCTIONS, BETTER ORDER',12)
    F['sched']=d
    # 20 linker
    d=D(1200,400); d.title('THE LINKER JOINS THE PIECES')
    d.box(80,70,240,60,'main.o',LBLUE,14); d.box(80,150,240,60,'util.o',LBLUE,14); d.box(80,230,240,60,'libc, other libraries',LCYAN,12)
    for y in (100,180,260): d.arrow(330,y,470,y if False else 190)
    d.box(480,140,240,100,'LINKER\nFIXES ADDRESSES',YELLOW,13); d.arrow(730,190,850,190); d.box(860,150,240,80,'EXECUTABLE',LGREEN,15)
    d.text(600,340,'CALLS BETWEEN FILES MUST POINT AT THE RIGHT PLACES',12)
    F['linker']=d
    # 21 tree-walk
    d=D(1200,480); d.title('A TREE-WALKING INTERPRETER EVALUATING price * 3 + 2')
    node(d,600,70,'+',YELLOW); node(d,420,170,'*',LCYAN); node(d,780,170,'2',LGREEN); node(d,330,280,'price',LBLUE,32,12); node(d,510,280,'3',LGREEN)
    d.line(588,92,432,150); d.line(612,92,768,150); d.line(410,192,342,260); d.line(430,192,498,260)
    d.text(900,70,'1. VISIT +. NEEDS ITS CHILDREN',11,'start'); d.text(900,110,'2. VISIT *. NEEDS ITS CHILDREN',11,'start'); d.text(900,150,'3. price: LOOK UP = 7',11,'start'); d.text(900,190,'4. 3: A NUMBER. 7 * 3 = 21',11,'start'); d.text(900,230,'5. 2: A NUMBER. 21 + 2 = 23',11,'start')
    d.text(600,430,'EVERY STEP CHECKS THE NODE KIND AND FOLLOWS POINTERS. THAT IS THE COST.',12)
    F['treewalk']=d
    # 22 REPL
    d=D(1200,380); d.title('THE REPL: READ, EVAL, PRINT, LOOP')
    d.flow(70,140,['READ','EVAL','PRINT'],240,80,70,[LBLUE,YELLOW,LGREEN],16)
    d.line(910,180,1000,180); d.line(1000,180,1000,300); d.line(1000,300,190,300); d.line(190,300,190,222,arrow=True)
    d.text(600,350,'NO BUILD STEP. TYPE A LINE, SEE THE RESULT.',12)
    F['repl']=d
    # 23 speed ladder
    d=D(1200,430); d.title('ROUGH RELATIVE SPEED OF EXECUTION STRATEGIES')
    rows=[('TREE-WALKING INTERPRETER',1,PINK),('BYTECODE VM',5,ORANGE),('JIT COMPILED',40,YELLOW),('AHEAD-OF-TIME COMPILED',60,GREEN)]
    for i,(l,v,c) in enumerate(rows):
        y=80+i*80; d.rect(380,y,v*12,50,c); d.text(365,y+30,l,12,'end')
    d.text(600,400,'ILLUSTRATIVE, NOT A BENCHMARK. THE ORDER IS THE POINT.',11)
    F['speed']=d
    # 24 bytecode stack
    d=D(1200,520); d.title('A STACK MACHINE RUNNING price * 3 + 2  (price = 7)')
    steps=[('LOAD price',[7]),('PUSH 3',[7,3]),('MUL',[21]),('PUSH 2',[21,2]),('ADD',[23]),('STORE total',[])]
    for i,(ins,st) in enumerate(steps):
        x=60+i*185
        d.box(x,80,170,50,ins,LBLUE,12)
        d.rect(x+30,170,110,200,WHITE)
        for j,v in enumerate(st): d.box(x+30,370-(j+1)*44,110,44,str(v),YELLOW,16)
        d.text(x+85,400,'STACK',10)
    d.text(600,470,'EACH INSTRUCTION POPS ITS ARGUMENTS AND PUSHES ITS RESULT. NO REGISTERS NEEDED.',12)
    F['stackvm']=d
    # 25 interpreter loop
    d=D(1200,420); d.title('THE HEART OF A BYTECODE VM: ONE BIG LOOP')
    d.box(120,80,420,260,'',GREY)
    d.text(140,115,'while true:',13,'start',caps=False); d.text(170,150,'op = code[pc]; pc += 1',13,'start',caps=False); d.text(170,185,'switch op:',13,'start',caps=False)
    for i,l in enumerate(['case PUSH: ...','case MUL: ...','case ADD: ...']): d.text(200,220+i*35,l,13,'start',caps=False)
    d.box(640,100,420,70,'.pyc FILES = CPYTHON BYTECODE',LBLUE,12); d.box(640,190,420,70,'.class FILES = JAVA BYTECODE (JVM)',LCYAN,12); d.box(640,280,420,70,'.NET ASSEMBLIES = C# BYTECODE',LGREEN,12)
    F['vmloop']=d
    # 26 compiled vs interpreted blur
    d=D(1200,420); d.title('"COMPILED" OR "INTERPRETED" DESCRIBES AN IMPLEMENTATION')
    d.flow(60,120,['PYTHON SOURCE','COMPILE TO BYTECODE','INTERPRET BYTECODE'],300,90,70,[LCYAN,LBLUE,LPINK],13)
    d.text(600,280,'PYTHON IS COMPILED AND INTERPRETED. SO ARE JAVA AND C#.',13)
    d.text(600,320,'YOU CAN FIND A C INTERPRETER AND A PYTHON COMPILER.',12)
    F['blur']=d
    # 27 JIT tiers
    d=D(1200,460); d.title('JIT TIERS: CODE MOVES UP AS IT GETS HOT')
    tiers=[('IGNITION: INTERPRETER','STARTS INSTANTLY',LPINK),('BASELINE COMPILER','QUICK, BASIC MACHINE CODE',YELLOW),('TURBOFAN: OPTIMISING','BETS ON OBSERVED TYPES',GREEN)]
    for i,(a,b,c) in enumerate(tiers):
        x=80+i*100; y=300-i*110; d.box(x,y,450,80,'',c); d.text(x+225,y+32,a,13); d.text(x+225,y+60,b,11)
    d.arrow(60,390,60,70)
    d.text(80,415,'RUN COUNT GOES UP',11,'start')
    d.text(900,130,'V8 (CHROME, NODE)',12); d.text(900,160,'JAVA HOTSPOT WORKS THE SAME WAY',11)
    F['jit']=d
    # 28 speculation + guard
    d=D(1200,500); d.title('SPECULATIVE OPTIMISATION AND THE GUARD')
    d.box(60,70,300,70,'add(a, b)\nSEEN: ALWAYS INTEGERS',GREY,12); d.arrow(370,105,460,105)
    d.box(470,70,300,70,'COMPILE: ASSUME INTEGERS\nONE MACHINE INSTRUCTION',LGREEN,12)
    d.box(470,200,300,60,'GUARD: ARE BOTH INTEGERS?',YELLOW,13); d.arrow(620,145,620,195)
    d.arrow(620,265,620,320); d.text(645,300,'YES',12,'start'); d.box(470,325,300,60,'FAST PATH RUNS',LGREEN,13)
    d.arrow(775,230,880,230); d.text(826,215,'NO',12); d.box(890,190,260,80,'DEOPTIMISE:\nBACK TO THE INTERPRETER',PINK,12)
    d.text(600,450,'ALWAYS CORRECT. FAST WHENEVER THE GUESS HOLDS, WHICH IS NEARLY ALWAYS.',12)
    F['guard']=d
    # 29 AOT vs JIT
    d=D(1200,430); d.title('AHEAD-OF-TIME VS JUST-IN-TIME')
    rows=[['','AHEAD-OF-TIME','JIT / INTERPRETER'],['STARTUP','FAST','WARM-UP NEEDED'],['SPEED','PREDICTABLE','TUNED TO REAL USE'],['MEMORY','LOW','HIGHER'],['SHIPS','ONE BINARY PER TARGET','ONE PROGRAM, EVERYWHERE'],['EXAMPLES','C, C++, RUST, GO','JAVASCRIPT, JAVA, PYTHON']]
    d.table(120,60,rows,[200,360,360],54,13,fills=lambda r,c:LGREEN if c==1 and r>0 else (LBLUE if c==2 and r>0 else WHITE))
    F['aotjit']=d
    # 30 bootstrap
    d=D(1200,400); d.title('BOOTSTRAPPING A COMPILER')
    d.flow(40,130,['TINY COMPILER\nIN ASSEMBLY','BETTER COMPILER\nIN THE LANGUAGE','FULL COMPILER\nCOMPILES ITSELF'],300,100,70,[GREY,LBLUE,LGREEN],12)
    d.text(600,290,'THE RUST COMPILER IS WRITTEN IN RUST. GCC IS MOSTLY C AND C++.',12)
    F['bootstrap']=d
    # 31 trusting trust
    d=D(1200,500); d.title('REFLECTIONS ON TRUSTING TRUST (KEN THOMPSON, 1984)')
    d.box(60,70,340,80,'COMPILER BINARY\nRECOGNISES login AND ITSELF',PINK,12)
    d.box(430,70,340,80,'CLEAN COMPILER SOURCE\nNO TRACE OF THE TRICK',LGREEN,12)
    d.arrow(260,160,260,230); d.arrow(600,160,300,230)
    d.box(60,235,340,80,'NEW COMPILER BINARY\nSTILL INFECTED',PINK,12)
    d.box(430,235,340,80,'login BINARY\nWITH A BACK DOOR',PINK,12); d.arrow(410,275,425,275)
    d.text(900,140,'NOTHING IN ANY\nSOURCE TO FIND',12,'start'); d.text(600,400,'YOU CANNOT VERIFY A SYSTEM BY READING ITS SOURCE ALONE.',12); d.text(600,435,'FIXES: REPRODUCIBLE BUILDS, DIVERSE DOUBLE-COMPILING.',12)
    F['trust']=d
    return F
