from dg import *
def figs():
    F={}
    # layer stack
    d=D(1200,460)
    L=[('COVER GLASS',LCYAN),('OPTICALLY CLEAR ADHESIVE',WHITE),('ITO ELECTRODES (ROWS + COLUMNS)',YELLOW),('INSULATOR',LGREEN),('DISPLAY (OLED OR LCD)',LPINK)]
    for i,(l,c) in enumerate(L): d.box(250,60+i*62,520,52,l,c,13)
    d.arrow(800,86,800,380+0,both=True)
    d.text(840,235,'ONE\nSANDWICH',12,'start')
    d.text(900,100,'FINGER',13,'start'); d.arrow(895,100,780,100)
    d.text(250,400,'THE SENSOR IS THIN ENOUGH TO BE LAMINATED DIRECTLY ONTO THE DISPLAY',12,'start')
    F['stack']=d
    # ITO
    d=D(1200,360)
    d.text(300,30,'METAL: BLOCKS LIGHT',13); d.text(900,30,'INDIUM TIN OXIDE: A CLEAR CONDUCTOR',13)
    d.rect(120,60,360,200,'#999'); d.text(300,160,'OPAQUE',16,fill='#fff')
    d.rect(720,60,360,200,'#fff'); 
    for i in range(18): d.line(720,60+i*11,1080,60+i*11,stroke='#B3EAFF',sw=5)
    d.text(900,160,'TRANSPARENT AND CONDUCTIVE',12)
    d.text(600,310,'ITO IS ABOUT 90% TRANSPARENT AT THE THICKNESS USED IN SCREENS. GOOD ENOUGH.',12)
    F['ito']=d
    # resistive voltage divider X
    d=D(1200,420)
    d.rect(100,100,500,140,LBLUE); d.text(350,85,'',12); d.text(350,260,'BOTTOM LAYER: 5V LEFT, 0V RIGHT',12)
    d.text(80,170,'5V',16,'end'); d.text(620,170,'0V',16,'start')
    for x in range(100,601,50): d.line(x,100,x,240,stroke='#fff',sw=2)
    d.line(380,60,380,100,sw=2,arrow=True); d.text(380,45,'TOUCH',12); 
    d.line(380,240,380,330,dash='4 4'); d.box(300,330,160,50,'3.0 V',YELLOW,16)
    d.text(900,150,'VOLTAGE AT THE TOUCH\nPOINT = DISTANCE FROM\nTHE 0V EDGE',13,'start'); d.text(900,260,'3.0V OF 5.0V\n= 60% ACROSS',13,'start')
    F['divider']=d
    # X then Y measurement
    d=D(1200,380)
    d.rect(80,70,380,240,LBLUE); d.text(270,40,'STEP 1: DRIVE X, READ Y LAYER',12)
    for i,c in enumerate([LBLUE,LRED]): pass
    d.arrow(100,330,440,330); d.text(270,355,'X VOLTAGE GRADIENT',11)
    d.circle(330,160,8,'#d33'); d.text(330,185,'x',12)
    d.rect(660,70,380,240,LRED); d.text(850,40,'STEP 2: DRIVE Y, READ X LAYER',12)
    d.arrow(1070,300,1070,90); d.text(1090,200,'Y',12,'start'); d.circle(850,160,8,'#d33')
    d.text(550,190,'THEN',13)
    d.text(600,25,'',10)
    F['xy']=d
    # capacitor grid
    d=D(1200,520)
    for i in range(5):
        d.line(150,100+i*80,950,100+i*80,sw=14,stroke=LBLUE if False else '#A0B4FF')
        d.line(190+i*160,50,190+i*160,460,sw=14,stroke='#FF9A9A')
    d.rect(150-5,10,0,0)
    d.text(1010,100,'ROW ELECTRODES',12,'start'); d.text(1010,420,'COLUMN ELECTRODES',12,'start')
    for i in range(5):
        for j in range(5): d.circle(190+i*160,100+j*80,6,'#fff','#000')
    d.text(110,40,'EACH CROSSING POINT IS A TINY CAPACITOR',13,'start')
    F['grid']=d
    # mutual capacitance
    d=D(1200,460)
    d.rect(150,270,420,24,'#A0B4FF'); d.text(360,330,'DRIVE ELECTRODE (TX)',11); d.rect(630,270,420,24,'#FF9A9A'); d.text(840,330,'SENSE ELECTRODE (RX)',11)
    for k in range(4): d.path('M%d,270 C %d,170 %d,170 %d,270'%(520+0,520,700,720)) if False else None
    for k in range(3):
        d.path('M%d,268 C %d,%d %d,%d %d,268'%(540,540+k*10,200-k*30,720-k*10,200-k*30,720),stroke='#000',dash='4 4')
    d.text(630,120,'FIELD LINES',11); d.circle(0,0,0)
    d.text(630,60,'NO FINGER: FULL COUPLING',13)
    d.rect(100,400,1000,0,WHITE)
    d.text(630,420,'SIGNAL AT RX = STRONG',13)
    F['mutual']=d
    d=D(1200,460)
    d.rect(150,270,420,24,'#A0B4FF'); d.rect(630,270,420,24,'#FF9A9A')
    d.path('M540,268 C 540,200 720,200 720,268',stroke='#000',dash='4 4')
    d.path('M560,268 C 580,100 700,100 720,268',stroke='#bbb',dash='4 4')
    d.circle(630,140,50,LPINK,BLACK,1); d.text(630,140,'FINGER',12)
    d.arrow(630,195,630,250,dash='3 3'); d.text(740,215,'FIELD STOLEN\nTO GROUND',11,'start')
    d.text(630,60,'FINGER NEAR: COUPLING DROPS',13); d.text(630,420,'SIGNAL AT RX = WEAKER',13)
    F['mutual2']=d
    # heatmap blob + centroid
    d=D(1200,500)
    import math as m
    vals=[[0]*10 for _ in range(7)]
    cx,cy=5.4,3.2
    for r in range(7):
        for c in range(10): vals[r][c]=int(99*m.exp(-((c-cx)**2+(r-cy)**2)/1.8))
    d.grid(80,60,7,10,60,lambda r,c:(lerp_hex('#ffffff','#FF6A6A',vals[r][c]/99),str(vals[r][c]) if vals[r][c]>8 else ''),size=11)
    d.circle(80+(cx+.5)*60,60+(cy+.5)*60,8,'#000','#fff',2); d.text(780,160,'CENTROID = WEIGHTED AVERAGE\nOF THE READINGS',12,'start'); d.text(780,220,'(5.4, 3.2) CELLS: PRECISION\nFAR FINER THAN THE GRID',12,'start')
    d.text(80,30,'RAW CAPACITANCE DROP AT EACH INTERSECTION',12,'start')
    F['heat']=d
    # scan
    d=D(1200,420)
    d.flow(40,170,['DRIVE ROW 1','READ ALL COLUMNS','DRIVE ROW 2','READ ALL COLUMNS','... ALL ROWS','BUILD FRAME'],150,70,30,[LBLUE,LCYAN,LBLUE,LCYAN,WHITE,YELLOW],12)
    d.text(600,80,'ONE SCAN OF THE WHOLE GRID, REPEATED 60 TO 240 TIMES A SECOND',13); d.text(600,320,'THE CONTROLLER CHIP DOES THIS BEFORE THE OS EVER SEES A TOUCH',12)
    F['scan']=d
    # self vs mutual ghosts
    d=D(1200,480)
    d.text(300,30,'SELF-CAPACITANCE',13); d.text(900,30,'MUTUAL CAPACITANCE',13)
    for k,x0 in enumerate([100,700]):
        d.grid(x0,70,5,5,70,lambda r,c:LGREEN if False else WHITE)
    for (r,c) in [(1,1),(3,3)]: d.circle(100+c*70+35,70+r*70+35,22,PINK); d.circle(700+c*70+35,70+r*70+35,22,PINK)
    for (r,c) in [(1,3),(3,1)]: d.circle(100+c*70+35,70+r*70+35,22,'none','#d33',2,'4 3')
    d.text(300,450,'GHOST POINTS: ROWS AND COLUMNS\nSENSED SEPARATELY SO TWO FINGERS\nLOOK LIKE FOUR',11)
    d.text(900,450,'EVERY INTERSECTION READ ON ITS OWN:\nNO GHOSTS, TRUE MULTI-TOUCH',11)
    F['ghost']=d
    # finger path gestures
    d=D(1200,420)
    d.text(300,30,'PINCH',13); d.text(900,30,'FLICK',13)
    d.circle(220,210,10,'#d33'); d.circle(380,210,10,'#d33'); d.arrow(205,210,140,210); d.arrow(395,210,460,210); d.text(300,280,'TWO POINTS MOVING APART:\nDISTANCE GROWS, SO ZOOM IN',12)
    for i in range(6): d.circle(760+i*50,210-i*i*2,5+i,'#d33' if i==5 else PINK)
    d.text(900,290,'FAST, STRAIGHT MOTION:\nVELOCITY CARRIES ON AFTER RELEASE',12)
    F['gestures']=d
    # fat finger
    d=D(1200,420)
    d.box(100,100,280,70,'CANCEL',GREY,16); d.box(420,100,280,70,'DELETE',LRED,16)
    d.circle(400,140,70,'#FF9A9A66' if False else LPINK,'#d33',2,'4 4'); d.text(400,240,'THE TOUCH COVERS BOTH BUTTONS',12)
    d.text(780,110,'THE OS WEIGHS:',13,'start'); d.text(780,160,'- WHICH TARGET IS UNDER THE CENTROID\n- BUTTON SIZES AND SPACING\n- WHAT YOU USUALLY TAP NEXT',12,'start')
    F['fatfinger']=d
    # latency pipeline
    d=D(1200,360)
    d.flow(30,130,['FINGER MOVES','SENSOR SCAN','FILTER + CENTROID','OS EVENT','APP DRAWS','DISPLAY'],160,70,28,[LPINK,LBLUE,LBLUE,LCYAN,LGREEN,YELLOW],12)
    d.text(600,60,'FROM FINGER TO PIXEL IN ROUGHLY 20-70 MILLISECONDS',13)
    F['latency']=d
    # timeline
    d=D(1200,360)
    d.line(80,200,1120,200,sw=2)
    for x,y,t in [(150,'1970s','FIRST CAPACITIVE\nTOUCH PANELS'),(400,'1990s','RESISTIVE: ATMs,\nPDAs, STYLUS'),(650,'2006','LG PRADA'),(850,'2007','IPHONE'),(1050,'2010s','EVERYTHING')]:
        d.circle(x,200,7,'#000'); d.text(x,170,y,13); d.text(x,250,t,11)
    F['timeline']=d
    return F
