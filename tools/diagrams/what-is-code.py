from dg import *
def figs():
    F={}

    # 1. bytes -> instruction decode
    d=D(1200,420)
    d.title('ONE INSTRUCTION, AS BYTES')
    bs=['B8','05','00','00','00']
    for i,b in enumerate(bs):
        d.box(180+i*120,90,100,70,b,LBLUE if i==0 else WHITE,18)
        d.text(230+i*120,190,'BYTE %d'%i,11)
    d.brace(180,280,205,'OPCODE: mov',False,12)
    d.brace(300,780,205,'OPERAND: 5 AS 4 BYTES, LITTLE-ENDIAN',False,12)
    d.arrow(840,125,950,125)
    d.box(960,80,220,90,'PUT THE NUMBER 5\nIN REGISTER EAX',LGREEN,13)
    d.text(600,300,'THE PROCESSOR READS A BYTE, DECODES WHAT IT MEANS, DOES IT, MOVES ON',12)
    d.text(600,340,'B8 05 00 00 00  IS  mov eax, 5',14)
    F['decode']=d

    # 2. fetch-decode-execute cycle
    d=D(1200,460)
    d.title('THE ONLY LOOP A PROCESSOR KNOWS')
    pos=d.flow(180,160,['FETCH\nNEXT INSTRUCTION','DECODE\nWHAT IT ASKS','EXECUTE\nDO IT'],240,80,70,[LBLUE,YELLOW,LGREEN],13)
    d.line(1020,200,1100,200,sw=1); d.line(1100,200,1100,340,sw=1); d.line(1100,340,140,340,sw=1); d.line(140,340,140,240,arrow=True)
    d.text(600,400,'REPEAT BILLIONS OF TIMES PER SECOND. THE PROGRAM COUNTER REMEMBERS WHERE WE ARE.',12)
    F['cycle']=d

    # 3. registers
    d=D(1200,440)
    d.title('REGISTERS: A HANDFUL OF BOXES THE CPU CAN HOLD')
    regs=['EAX','EBX','ECX','EDX']
    for i,r in enumerate(regs):
        d.box(180+i*160,110,140,70,r,GREY,14)
        d.text(250+i*160,215,'?',14)
    d.box(820,60,330,60,'mov eax, 5',WHITE,15)
    d.arrow(985,130,985,185); d.arrow(985,185,340,185)
    d.text(250,250,'5',20)
    d.box(820,300,330,60,'add eax, 3',WHITE,15)
    d.text(600,395,'MACHINE CODE WORKS BY SHUFFLING NUMBERS BETWEEN THESE BOXES AND MEMORY',12)
    F['registers']=d

    # 4. assembly maps 1:1 to machine code
    d=D(1200,420)
    d.title('ASSEMBLY IS MACHINE CODE WITH NAMES')
    asm=['mov eax, 5','add eax, 3','ret']
    mc=[['B8','05','00','00','00'],['83','C0','03'],['C3']]
    for i,(a,row) in enumerate(zip(asm,mc)):
        y=80+i*110
        d.box(90,y,220,56,a,YELLOW,14)
        d.arrow(320,y+28,420,y+28)
        for j,b in enumerate(row):
            d.box(430+j*95,y,80,56,b,LBLUE,14)
    d.text(600,405,'EVERY LINE BECOMES EXACTLY ONE INSTRUCTION. THE ASSEMBLER JUST LOOKS UP THE BYTES.',12)
    F['asmmap']=d

    # 5. labels resolve addresses
    d=D(1200,430)
    d.title('THE ASSEMBLER DOES THE BOOKKEEPING')
    lines=['start:','    mov eax, 5','    add eax, 3','    jmp start']
    for i,l in enumerate(lines):
        d.text(150,90+i*50,l,14,'start',caps=False)
    d.text(150,90+4*50+10,'',10)
    d.text(560,90,'0x00',13,'start'); d.text(560,140,'0x05',13,'start'); d.text(560,190,'0x08',13,'start'); d.text(560,240,'0x0B',13,'start')
    d.arrow(700,240,700,105,dash='4 4')
    d.text(730,175,'jmp start BECOMES\njmp 0x00. ADD A LINE AND\nTHE ASSEMBLER RECOMPUTES\nEVERY ADDRESS FOR YOU.',12,'start')
    d.text(150,360,'WRITING ADDRESSES BY HAND WAS THE WORST PART OF PROGRAMMING IN RAW BYTES',12,'start')
    F['labels']=d

    # 6. x86 vs ARM: rewrite
    d=D(1200,430)
    d.title('ASSEMBLY BELONGS TO ONE PROCESSOR FAMILY')
    d.box(120,70,380,260,'',WHITE)
    d.text(310,105,'x86 (INTEL / AMD)',13)
    for i,l in enumerate(['mov eax, 5','add eax, 3','ret']): d.text(310,150+i*45,l,14,caps=False)
    d.box(700,70,380,260,'',WHITE)
    d.text(890,105,'ARM (PHONES, APPLE SILICON)',13)
    for i,l in enumerate(['mov w0, #5','add w0, w0, #3','ret']): d.text(890,150+i*45,l,14,caps=False)
    d.line(520,200,680,200,sw=2); d.line(520,160,680,240,sw=2); d.line(520,240,680,160,sw=2)
    d.text(600,300,'NO TRANSLATION',12)
    d.text(600,380,'SAME PROGRAM, DIFFERENT INSTRUCTION SET: YOU WOULD HAVE TO REWRITE IT BY HAND',12)
    F['rewrite']=d

    # 7. one FORTRAN line fans out
    d=D(1200,480)
    d.title('ONE LINE OF A HIGH-LEVEL LANGUAGE BECOMES MANY INSTRUCTIONS')
    d.box(120,60,520,70,'X = (-B + SQRT(B**2 - 4.0*A*C)) / (2.0*A)',LCYAN,13)
    ins=['load B','square it','load 4, A, C','multiply','subtract','call sqrt','add','load 2, A','multiply','divide','store X','...']
    for i,l in enumerate(ins):
        x=740+(i%2)*220; y=40+(i//2)*62
        d.box(x,y,200,48,l,GREY,11)
    for yy in (64,126,188,250):
        d.arrow(650,95,735,yy+24,dash='3 3')
    d.text(350,180,'THE COMPILER PICKS\nREGISTERS, ORDER,\nAND SHORTCUTS',12,'start')
    d.text(600,450,'DOZENS OF INSTRUCTIONS PER LINE - AND THE COMPILER, NOT YOU, KEEPS TRACK',12)
    F['fanout']=d

    # 8. abstraction stack
    d=D(1200,500)
    d.title('EACH LAYER HIDES THE MESS BELOW IT')
    L=[('WHAT YOU WANT','the problem, in your head',LPINK),
       ('HIGH-LEVEL LANGUAGE','variables, loops, functions',LCYAN),
       ('ASSEMBLY','named instructions and labels',YELLOW),
       ('MACHINE CODE','raw bytes',LBLUE),
       ('SILICON','gates and electrons',LGREEN)]
    for i,(a,b,c) in enumerate(L):
        y=50+i*78
        d.box(300,y,600,66,'',c)
        d.text(600,y+28,a,14)
        d.text(600,y+52,b,11)
    d.arrow(940,80,940,420,both=True)
    d.text(975,250,'ABSTRACTION',13,'start')
    F['layers']=d

    # 9. closeness-to-machine spectrum
    d=D(1200,430)
    d.title('EVERY LANGUAGE PICKS A SPOT ON THE SAME TRADE-OFF')
    d.line(150,220,1050,220,arrow=True,both=True,sw=2)
    d.text(150,180,'CLOSE TO THE MACHINE',13,'start')
    d.text(1050,180,'CLOSE TO THE PROBLEM',13,'end')
    pts=[('C',200,LBLUE,'CONTROL OVER EVERY BYTE'),('C++',330,LBLUE,''),('RUST',470,LGREEN,'SPEED + SAFETY CHECKS'),('GO',600,LGREEN,''),('JAVA',730,YELLOW,''),('PYTHON',880,LCYAN,'WRITE LESS, RUN SLOWER'),('SQL',990,LCYAN,'')]
    for name,x,c,note in pts:
        d.circle(x,220,9,c,BLACK,2); d.text(x,255,name,12)
        if note: d.text(x,290,note,10)
    d.text(600,360,'NONE OF THESE IS "BEST". EACH HIDES SOMETHING DIFFERENT, ON PURPOSE.',12)
    F['spectrum']=d

    # 10. paradigms table
    d=D(1200,430)
    d.title('FOUR WAYS OF THINKING ABOUT THE SAME MACHINE')
    rows=[['PARADIGM','YOU WRITE...','EXAMPLE'],
          ['IMPERATIVE','A SEQUENCE OF STEPS THAT CHANGE STATE','C, PYTHON'],
          ['OBJECT-ORIENTED','OBJECTS THAT BUNDLE DATA WITH OPERATIONS','JAVA, C#'],
          ['FUNCTIONAL','FUNCTIONS FROM INPUTS TO OUTPUTS, NO STATE','HASKELL'],
          ['DECLARATIVE','THE RESULT YOU WANT; THE SYSTEM FINDS THE HOW','SQL, HTML']]
    d.table(90,60,rows,[280,560,200],64,12)
    F['paradigms']=d

    # 11. same four bytes, three readings
    d=D(1200,430)
    d.title('THE SAME BYTES, THREE MEANINGS')
    for i,b in enumerate(['01000011','01101111','01100100','01100101']):
        d.box(430+i*95,70,85,56,b,LBLUE,12)
    d.arrow(660,140,660,180)
    d.box(140,200,300,80,'AS AN INTEGER\n1,131,792,485',YELLOW,13)
    d.box(470,200,300,80,'AS TEXT\n"Code"',LGREEN,13)
    d.box(800,200,300,80,'AS A FLOAT\n1.5863 x 10^28',LCYAN,13)
    for x in (290,620,950): d.arrow(x,200,660,180) if False else d.line(660,180,x,200,arrow=True)
    d.text(600,340,'A TYPE IS THE LABEL THAT SAYS WHICH READING IS MEANT. THE BYTES DO NOT CARE.',12)
    F['fourbytes']=d

    # 12. static vs dynamic: when the error surfaces
    d=D(1200,440)
    d.title('WHEN DOES A TYPE MISTAKE GET CAUGHT?')
    d.box(90,70,240,60,'WRITE THE CODE',GREY,12); d.box(430,70,240,60,'COMPILE',GREY,12); d.box(770,70,240,60,'RUN',GREY,12)
    d.arrow(340,100,420,100); d.arrow(680,100,760,100)
    d.box(430,170,240,56,'STATIC: ERROR HERE,\nBEFORE ANYONE RUNS IT',LGREEN,11)
    d.line(550,130,550,170,arrow=True)
    d.box(770,260,240,56,'DYNAMIC: ERROR HERE,\nMAYBE AT 3AM, IN PRODUCTION',PINK,11)
    d.line(890,130,890,260,dash='4 4',arrow=True)
    d.text(600,370,'STATIC TYPES CATCH BUGS EARLY. DYNAMIC TYPES LET YOU MOVE FAST. LANGUAGES KEEP MEETING IN THE MIDDLE.',12)
    F['typetime']=d

    # 13. lexing
    d=D(1200,380)
    d.title('STEP 1: LEXING - CHOP THE TEXT INTO TOKENS')
    d.box(300,50,600,56,'total = price * 3 + 2',WHITE,16)
    d.arrow(600,110,600,150)
    toks=[('total','NAME',LBLUE),('=','ASSIGN',YELLOW),('price','NAME',LBLUE),('*','TIMES',LCYAN),('3','NUMBER',LGREEN),('+','PLUS',LCYAN),('2','NUMBER',LGREEN)]
    x=70
    for t,k,c in toks:
        w=max(90,len(t)*14+30)
        d.box(x,160,w,50,t,c,15); d.text(x+w/2,240,k,10)
        x+=w+24
    d.text(600,310,'WHITESPACE IS THROWN AWAY; EVERY CHUNK GETS A LABEL',12)
    F['lex']=d

    # 14. parsing -> AST
    d=D(1200,470)
    d.title('STEP 2: PARSING - ARRANGE TOKENS INTO A TREE')
    d.circle(600,90,26,YELLOW); d.text(600,95,'=',16)
    d.circle(440,190,26,LBLUE); d.text(440,195,'total',13)
    d.circle(760,190,26,LCYAN); d.text(760,195,'+',16)
    d.circle(660,300,26,LCYAN); d.text(660,305,'*',16)
    d.circle(860,300,26,LGREEN); d.text(860,305,'2',16)
    d.circle(570,400,26,LBLUE); d.text(570,405,'price',12)
    d.circle(750,400,26,LGREEN); d.text(750,405,'3',16)
    d.line(585,112,458,172); d.line(615,112,742,172)
    d.line(745,212,675,278); d.line(775,212,845,278)
    d.line(648,322,583,378); d.line(672,322,737,378)
    d.text(150,150,'MULTIPLICATION\nBINDS TIGHTER,\nSO IT SITS DEEPER\nIN THE TREE',12,'start')
    d.text(1000,150,'THE TREE, NOT\nTHE TEXT, IS\nWHAT EVERYTHING\nELSE WORKS WITH',12,'start')
    F['ast']=d

    # 15. precedence: two readings
    d=D(1200,400)
    d.title('THE GRAMMAR SETTLES WHICH READING IS RIGHT')
    d.box(150,60,380,60,'(price * 3) + 2',LGREEN,15)
    d.box(670,60,380,60,'price * (3 + 2)',PINK,15)
    d.box(150,170,380,60,'price x 3, THEN add 2',WHITE,12)
    d.box(670,170,380,60,'3 + 2 FIRST - WRONG',WHITE,12)
    d.text(340,280,'WHAT THE GRAMMAR SAYS',12)
    d.text(860,280,'WHAT IT RULES OUT',12)
    d.text(600,340,'WITHOUT PRECEDENCE RULES, EVERY EXPRESSION WOULD BE A GUESS',12)
    F['precedence']=d

    # 16. building blocks
    d=D(1200,430)
    d.title('NEARLY EVERY LANGUAGE IS BUILT FROM THE SAME FEW PIECES')
    bl=[('VALUES + VARIABLES','hold data',LBLUE),('EXPRESSIONS','compute new values',LCYAN),('CONDITIONALS','choose between actions',YELLOW),('LOOPS','repeat',LGREEN),('FUNCTIONS','name a piece of work, reuse it',LPINK),('DATA STRUCTURES','lists, maps, trees',LRED)]
    for i,(a,b,c) in enumerate(bl):
        x=110+(i%3)*340; y=60+(i//3)*150
        d.box(x,y,300,120,'',c)
        d.text(x+150,y+45,a,13); d.text(x+150,y+85,b,11)
    d.text(600,390,'LEARN THESE ONCE; THEY TRAVEL WITH YOU TO EVERY LANGUAGE',12)
    F['blocks']=d

    # 17. Turing completeness
    d=D(1200,440)
    d.title('TURING COMPLETE: SAME POWER, DIFFERENT CONVENIENCE')
    d.circle(600,230,170,LBLUE,BLACK,1); d.circle(600,230,120,LCYAN,BLACK,1); d.circle(600,230,70,YELLOW,BLACK,1)
    d.text(600,110,'EVERY PROGRAMMABLE LANGUAGE',13)
    d.text(600,230,'PYTHON\nC\nJAVA',11)
    d.text(600,235,'',10)
    d.text(180,340,'IF A LANGUAGE HAS CONDITIONALS,\nLOOPS AND SOME MEMORY, IT CAN\nCOMPUTE ANYTHING ANY OTHER\nLANGUAGE CAN',12,'start')
    d.text(1020,340,'THEY DIFFER IN HOW PLEASANT\nTHE COMPUTING IS, NOT IN\nWHAT IS COMPUTABLE',12,'end')
    F['turing']=d

    # 18. stored program
    d=D(1200,470)
    d.title('THE STORED-PROGRAM IDEA: CODE IS JUST MORE DATA')
    d.box(120,90,720,280,'',GREY)
    d.text(480,120,'ONE MEMORY',13)
    d.rect(150,145,300,90,LBLUE); d.text(300,195,'INSTRUCTIONS\n(THE PROGRAM)',12)
    d.rect(480,145,300,90,LGREEN); d.text(630,195,'DATA\n(WHAT IT WORKS ON)',12)
    d.rect(150,255,630,90,LCYAN); d.text(465,305,'ANOTHER PROGRAM, A PHOTO,\nA DOCUMENT - ALL JUST BYTES',12)
    d.box(940,160,200,120,'CPU',YELLOW,16)
    d.line(840,200,940,200,arrow=True,both=True)
    d.text(890,180,'READS BOTH',10)
    d.text(600,430,'WHY YOU CAN DOWNLOAD A PROGRAM, AND WHY A COMPILER CAN BE A PROGRAM',12)
    F['stored']=d

    # 19. chain of translators
    d=D(1200,330)
    d.title('FROM WHAT YOU WROTE TO WHAT THE MACHINE DOES')
    d.flow(60,120,['SOURCE\nTEXT','TOKENS','SYNTAX\nTREE','MACHINE\nCODE','BYTES THE\nCPU RUNS'],190,80,40,[WHITE,LBLUE,LCYAN,YELLOW,LGREEN],12)
    d.text(600,270,'THE NEXT CHAPTER FOLLOWS THIS CHAIN IN DETAIL',12)
    F['chain']=d

    return F
