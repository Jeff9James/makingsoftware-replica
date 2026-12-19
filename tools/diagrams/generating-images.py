from dg import *
import random
ART=['................','................','....########....','...##########...','..############..','.##..######..##.','.##..######..##.','.##############.','.##############.','.##.########.##.','.###.######.###.','..####....####..','..############..','...##########...','....########....','................']
def img(): return [[1.0 if c=='#' else 0.0 for c in row] for row in ART]
def noisy(a,seed=1):
    rnd=random.Random(seed); n=[[rnd.random() for _ in range(16)] for _ in range(16)]
    base=img(); return [[(1-a)*base[r][c]+a*n[r][c] if a<1 else n[r][c] for c in range(16)] for r in range(16)]
def draw(d,x,y,m,cell=11,label=None):
    for r,row in enumerate(m):
        for c,v in enumerate(row):
            g=int(255*(1-max(0,min(1,v)))*0.95+10)
            d.raw(f'<rect x="{x+c*cell}" y="{y+r*cell}" width="{cell+.4}" height="{cell+.4}" fill="rgb({g},{g},{min(255,g+20)})"/>')
    d.raw(f'<rect x="{x}" y="{y}" width="{16*cell}" height="{16*cell}" fill="none" stroke="#000"/>')
    if label: d.text(x+8*cell,y+16*cell+22,label,11)
def _ab(t):
    p=1.0
    for i in range(int(t)):
        p*=(1-(1e-4+(0.02-1e-4)*i/999))
    return p
def figs():
    F={}
    levels=[0,0.2,0.45,0.7,0.9,1.0]
    d=D(1200,330)
    for i,a in enumerate(levels):
        draw(d,40+i*190,50,noisy(a,i+3),10,'STEP %d'%[0,50,150,400,700,1000][i])
        if i<5: d.arrow(40+i*190+166,130,40+i*190+186,130)
    d.text(600,25,'FORWARD PROCESS: ADD A LITTLE NOISE AT EVERY STEP. NO LEARNING NEEDED.',12)
    F['forward']=d
    d=D(1200,330)
    for i,a in enumerate(reversed(levels)):
        draw(d,40+i*190,50,noisy(a,i+3),10,'STEP %d'%[1000,700,400,150,50,0][i])
        if i<5: d.arrow(40+i*190+166,130,40+i*190+186,130)
    d.text(600,25,'REVERSE PROCESS: PREDICT THE NOISE, SUBTRACT A LITTLE, REPEAT.',12)
    F['reverse']=d
    # space of images
    d=D(1200,480); random.seed(5)
    d.rect(100,40,700,400,WHITE)
    for _ in range(260): d.circle(random.uniform(110,790),random.uniform(50,430),2.5,'#999','none')
    d.path('M140,380 C 260,120 400,420 520,200 S 700,130 770,90',sw=14,stroke=LCYAN)
    d.path('M140,380 C 260,120 400,420 520,200 S 700,130 770,90',sw=1.5)
    d.circle(250,110,8,'#d33'); d.arrow(250,118,330,200,dash='4 4'); d.text(255,90,'RANDOM POINT = STATIC',11,'start')
    d.text(830,150,'GREY DOTS: RANDOM POINTS.\nALMOST ALL ARE STATIC.',12,'start'); d.text(830,260,'BLUE RIBBON: POINTS THAT\nLOOK LIKE REAL IMAGES.\nTHIN, WINDING, HUGE.',12,'start')
    d.text(450,470,'(A 2D SKETCH OF A 3,000,000 DIMENSIONAL SPACE)',11)
    F['space']=d
    # image as numbers
    d=D(1200,420)
    art=['..##..','.#..#.','#....#','#.##.#','.#..#.','..##..']
    d.pix(80,60,art,48,{'#':'#000','.':WHITE})
    for r,row in enumerate(art):
        for c,ch in enumerate(row): d.text(80+c*48+24+380,60+r*48+24,'1' if ch=='#' else '0',13)
    d.arrow(400,200,440,200); d.text(580,360,'6 x 6 = 36 NUMBERS = ONE POINT IN A 36-DIMENSIONAL SPACE',12)
    d.text(1000,200,'A 1024 x 1024\nCOLOUR IMAGE:\n3,145,728 NUMBERS',13,'start')
    F['asnumbers']=d
    # gaussian
    d=D(1200,420)
    d.axes(100,60,600,260,'VALUE ADDED TO A PIXEL','LIKELIHOOD')
    d.plot(100,60,600,260,lambda t:math.exp(-(t-6)**2/3),0,12,0,1.05,fill=LBLUE)
    d.text(400,345,'0',12); d.line(400,320,400,330)
    rnd=random.Random(2)
    for _ in range(40): x=rnd.gauss(6,1.2); d.circle(100+600*x/12,300,4,'#d33','none')
    d.text(760,120,'GAUSSIAN NOISE:\nMOST SAMPLES ARE SMALL,\nA FEW ARE LARGE,\nPOSITIVE OR NEGATIVE',13,'start')
    F['gaussian']=d
    # schedule
    d=D(1200,440)
    d.axes(100,50,800,300,'STEP','FRACTION')
    d.plot(100,50,800,300,lambda t:math.cos(t/1000*math.pi/2)**2,0,1000,0,1,stroke='#2a5bd7',sw=3)
    d.plot(100,50,800,300,lambda t:1-math.cos(t/1000*math.pi/2)**2,0,1000,0,1,stroke='#d33',sw=3)
    d.text(260,120,'SIGNAL LEFT',12,fill='#2a5bd7'); d.text(740,120,'NOISE',12,fill='#d33')
    d.text(100,375,'0',12); d.text(900,375,'1000',12)
    d.text(950,200,'THE SCHEDULE DECIDES\nHOW FAST THE IMAGE\nDISSOLVES. AT THE END\nTHE SIGNAL IS GONE.',12,'start')
    F['schedule']=d
    # training example
    d=D(1200,420)
    draw(d,40,60,noisy(0,1),9); d.text(112,235,'CLEAN IMAGE x0',11)
    d.text(215,130,'+',24)
    noise=[[random.Random(9).random() for _ in range(16)] for _ in range(16)]
    rn=random.Random(77); nz=[[rn.random() for _ in range(16)] for _ in range(16)]
    draw(d,250,60,nz,9); d.text(322,235,'NOISE e (KNOWN)',11)
    d.text(425,130,'=',24)
    draw(d,460,60,noisy(0.6,5),9); d.text(532,235,'NOISY IMAGE (STEP t)',11)
    d.arrow(610,130,680,130); d.box(690,90,140,80,'NETWORK',LPINK,14); d.arrow(832,130,900,130)
    d.box(905,95,120,70,'GUESS e',LBLUE,13); d.text(965,200,'LOSS = (GUESS - e)^2',12)
    d.arrow(965,168,965,185)
    F['training']=d
    # network in out
    d=D(1200,380)
    d.box(60,60,200,70,'NOISY IMAGE',LBLUE,13); d.box(60,160,200,70,'STEP t',LBLUE,13); d.box(60,260,200,70,'TEXT EMBEDDING',LGREEN,13)
    for y in (95,195,295): d.arrow(262,y,400,195)
    d.box(405,120,300,150,'NEURAL NETWORK\n(A U-NET OR TRANSFORMER)',LPINK,14); d.arrow(707,195,800,195); d.box(805,150,220,90,'PREDICTED NOISE',LCYAN,14)
    F['inout']=d
    # sampling loop
    d=D(1200,420)
    d.box(40,170,200,70,'RANDOM NOISE',LBLUE,14); d.arrow(242,205,300,205)
    d.box(305,170,220,70,'PREDICT NOISE',LPINK,14); d.arrow(527,205,585,205)
    d.box(590,170,260,70,'SUBTRACT A SMALL PART',LCYAN,13); d.arrow(852,205,910,205); d.box(915,170,230,70,'SLIGHTLY CLEANER IMAGE',LGREEN,13)
    d.path('M1030,168 C 1030,60 420,60 420,168',arrow=True,dash='6 4'); d.text(720,50,'REPEAT 20 TO 50 TIMES',13)
    d.text(600,330,'AFTER THE LAST STEP, THE IMAGE IS THE RESULT',12)
    F['loop']=d
    # coarse to fine
    d=D(1200,360)
    labs=['EARLY STEPS:\nLAYOUT AND COLOUR BLOBS','MIDDLE STEPS:\nSHAPES AND OBJECTS','LATE STEPS:\nEDGES AND TEXTURE']
    for i in range(3):
        x=80+i*370
        m=img()
        # blur
        for _ in range([3,1,0][i]):
            m=[[sum(m[rr][cc] for rr in range(max(0,r-1),min(16,r+2)) for cc in range(max(0,c-1),min(16,c+2)))/sum(1 for rr in range(max(0,r-1),min(16,r+2)) for cc in range(max(0,c-1),min(16,c+2))) for c in range(16)] for r in range(16)]
        draw(d,x,40,m,12); d.text(x+96,262,labs[i],11)
    F['coarse']=d
    # text conditioning
    d=D(1200,420)
    d.box(40,60,240,60,'"AN ASTRONAUT\nRIDING A HORSE"',WHITE,12); d.arrow(282,90,340,90)
    d.box(345,60,240,60,'TEXT ENCODER',LGREEN,14); d.arrow(587,90,645,90)
    d.box(650,60,260,60,'LIST OF VECTORS',LCYAN,13)
    d.box(650,200,260,90,'DENOISING\nNETWORK',LPINK,14); d.arrow(780,122,780,198); d.text(900,160,'CROSS-ATTENTION',11,'start')
    d.box(345,215,220,60,'NOISY IMAGE',LBLUE,13); d.arrow(567,245,648,245)
    d.arrow(910,245,980,245); d.box(985,215,170,60,'NOISE GUESS',LBLUE,12)
    F['conditioning']=d
    # unet
    d=D(1200,480)
    sizes=[200,150,100,60]
    for i,h in enumerate(sizes):
        x=60+i*130; d.box(x,60+ (200-h)/2+i*0,110,h,'',[LBLUE,LCYAN,LGREEN,LPINK][i]); d.text(x+55,40,['64','32','16','8'][i]+' x '+['64','32','16','8'][i],11)
    for i,h in enumerate(sizes):
        x=1030-i*130; d.box(x,60+(200-h)/2,110,h,'',[LBLUE,LCYAN,LGREEN,LPINK][i])
    d.box(60+3*130,60+70,110,60,'',LPINK)
    for i in range(3):
        d.path('M%d,%d C %d,%d %d,%d %d,%d'%(115+i*130,70+(200-sizes[i])/2-5,115+i*130,10,1085-i*130,10,1085-i*130,70+(200-sizes[i])/2-5),dash='4 4',arrow=True)
    d.text(600,330,'ENCODER: SHRINK AND SUMMARISE   |   DECODER: GROW AND REFINE   |   DOTTED: SKIP CONNECTIONS CARRY DETAIL ACROSS',11)
    d.text(600,400,'THE U-NET SEES THE WHOLE IMAGE AT SEVERAL SCALES AT ONCE',13)
    F['unet']=d
    # cross attention heatmap
    d=D(1200,420)
    words=['ASTRONAUT','RIDING','HORSE']
    for j,w in enumerate(words): d.text(140+j*140,50,w,11)
    vals=[[0.9,0.1,0.1],[0.8,0.2,0.1],[0.2,0.3,0.7],[0.1,0.6,0.7],[0.1,0.3,0.9],[0.1,0.2,0.9]]
    for i,row in enumerate(vals):
        d.text(60,95+i*50,'PATCH %d'%(i+1),11,'end')
        for j,v in enumerate(row): d.rect(80+j*140,70+i*50,140,50,lerp_hex('#FFFFFF','#4DA3FF',v)); d.text(150+j*140,95+i*50,'%.1f'%v,12)
    d.text(560,200,'EACH IMAGE PATCH DECIDES\nHOW MUCH TO LISTEN TO\nEACH WORD. TOP PATCHES\nLOOK AT "ASTRONAUT",\nBOTTOM PATCHES AT "HORSE".',12,'start')
    F['crossattn']=d
    # cfg
    d=D(1200,460)
    d.arrow(200,380,200,60); d.arrow(200,380,800,380)
    d.arrow(200,380,380,300,sw=2,stroke='#888'); d.text(390,300,'e_uncond',12,'start')
    d.arrow(200,380,520,200,sw=2,stroke='#2a5bd7'); d.text(530,195,'e_cond',12,'start')
    d.arrow(200,380,660,100,sw=3,stroke='#d33'); d.text(670,95,'e_guided',12,'start')
    d.line(380,300,520,200,dash='4 4'); d.line(520,200,660,100,dash='4 4')
    d.text(860,200,'e_guided =\ne_uncond + w x (e_cond - e_uncond)',13,'start')
    d.text(860,280,'PUSH FURTHER IN THE DIRECTION\nTHE PROMPT SUGGESTS',12,'start')
    F['cfg']=d
    # guidance scale
    d=D(1200,380)
    cols=[('w = 1','LOOSE, VARIED,\nOFTEN OFF-PROMPT'),('w = 7','USUAL DEFAULT:\nGOOD BALANCE'),('w = 20','STRICT BUT OVERCOOKED:\nHARSH COLOURS')]
    for i,(a,b) in enumerate(cols):
        x=70+i*370; d.box(x,60,300,150,'',[LBLUE,LGREEN,LRED][i]); d.text(x+150,100,a,22); d.text(x+150,160,b,12)
    d.text(600,260,'BIGGER w: FOLLOWS THE PROMPT MORE CLOSELY, BUT LOSES DIVERSITY AND NATURAL LOOK',12)
    d.bars(70,300,1000,0,[1],1) if False else None
    F['guidancescale']=d
    # latent
    d=D(1200,440)
    d.rect(40,100,260,260,LBLUE); d.text(170,230,'PIXEL SPACE\n1024 x 1024 x 3\n3,145,728 VALUES',12)
    d.arrow(305,230,380,230); d.box(385,190,110,80,'ENCODER',LPINK,12)
    d.arrow(497,230,560,230)
    d.rect(565,200,60,60,LGREEN); d.text(595,290,'LATENT\n64 x 64 x 4\n16,384',11)
    d.arrow(630,230,690,230); d.box(695,190,150,80,'DIFFUSION\n(ALL THE STEPS)',LCYAN,12); d.arrow(847,230,905,230); d.box(910,190,110,80,'DECODER',LPINK,12)
    d.arrow(1022,230,1070,230); d.rect(1075,185,90,90,LBLUE); d.text(1120,300,'IMAGE',11)
    d.text(600,410,'THE LATENT IS 192x SMALLER, SO EVERY STEP IS MUCH CHEAPER',12)
    F['latent']=d
    # sampler steps
    d=D(1200,440)
    d.axes(100,50,800,300,'SAMPLING STEPS','IMAGE QUALITY')
    d.plot(100,50,800,300,lambda t:1-math.exp(-t/12),0,100,0,1.05,stroke='#2a5bd7',sw=3)
    for x,t in [(100+800*4/100,'DISTILLED: 4'),(100+800*20/100,'DPM++: 20'),(100+800*50/100,'DDIM: 50')]:
        d.line(x,350,x,330,sw=1); d.text(x,375,t,10)
    d.text(900,100,'ORIGINAL DDPM\nNEEDED 1000 STEPS.\nBETTER SOLVERS CUT IT\nTO 20-50. DISTILLATION\nCUTS IT TO 1-4.',12,'start')
    F['samplers']=d
    # seed
    d=D(1200,360)
    d.box(40,120,160,70,'SEED 42',LBLUE,14); d.arrow(202,155,280,155); draw(d,285,70,noisy(1,42),9); d.arrow(440,155,520,155); d.box(525,120,160,70,'SAME PROMPT\nSAME MODEL',LPINK,12); d.arrow(687,155,765,155)
    draw(d,770,70,noisy(0.1,4),9)
    d.text(960,100,'SAME SEED +\nSAME SETTINGS =\nSAME IMAGE',13,'start'); d.text(600,320,'DIFFERENT SEED = DIFFERENT START POINT = A DIFFERENT IMAGE',12)
    F['seed']=d
    # img2img
    d=D(1200,380)
    draw(d,40,60,noisy(0,1),9); d.text(112,235,'INPUT',11); d.arrow(190,135,250,135); d.text(220,110,'ADD NOISE\nTO STEP k',10)
    draw(d,260,60,noisy(0.55,3),9); d.text(332,235,'PARTLY NOISY',11); d.arrow(410,135,470,135); d.text(440,110,'DENOISE\nWITH PROMPT',10)
    draw(d,480,60,noisy(0.05,8),9); d.text(552,235,'NEW IMAGE, SAME LAYOUT',11)
    d.text(760,120,'STRENGTH 0.3: BARELY CHANGES\nSTRENGTH 0.6: KEEPS LAYOUT,\n CHANGES STYLE\nSTRENGTH 1.0: IGNORES INPUT',12,'start')
    F['img2img']=d
    # inpainting
    d=D(1200,380)
    m=noisy(0,1)
    draw(d,60,60,m,11); 
    for r in range(5,11):
        for c in range(4,12): d.rect(60+c*11,60+r*11,11,11,'#ff6a6a66' if False else '#FF6A6A',None)
    d.text(148,270,'MASK THE REGION TO CHANGE',11); d.arrow(250,150,320,150)
    mm=[[0 if (5<=r<11 and 4<=c<12) else 0 for c in range(16)] for r in range(16)]
    base=noisy(0,1)
    for r in range(5,11):
        for c in range(4,12): base[r][c]=random.Random(r*20+c).random()
    draw(d,330,60,base,11); d.text(418,270,'NOISE ONLY INSIDE THE MASK',11); d.arrow(520,150,590,150)
    draw(d,600,60,noisy(0,1),11); d.text(688,270,'DENOISE; REST STAYS FIXED',11)
    d.text(900,130,'EVERY STEP, THE UNMASKED\nPIXELS ARE RESET TO THE\nORIGINAL SO THE EDIT\nBLENDS IN',12,'start')
    F['inpaint']=d
    # control
    d=D(1200,420)
    d.box(40,60,200,60,'PROMPT',LGREEN,13); d.box(40,150,200,60,'DEPTH MAP',LCYAN,13); d.box(40,240,200,60,'EDGE SKETCH',LCYAN,13); d.box(40,330,200,60,'POSE SKELETON',LCYAN,13)
    for y in (90,180,270,360): d.arrow(242,y,420,225)
    d.box(425,180,260,90,'DIFFUSION MODEL +\nCONTROL BRANCH',LPINK,13); d.arrow(687,225,780,225); d.box(785,190,220,70,'IMAGE THAT FOLLOWS\nTHE STRUCTURE',LBLUE,12)
    F['control']=d
    # vs GAN
    d=D(1200,380)
    rows=[['','GAN','DIFFUSION'],['STEPS','ONE FORWARD PASS','20-50 PASSES'],['TRAINING','UNSTABLE TWO-PLAYER GAME','SIMPLE NOISE-PREDICTION LOSS'],['DIVERSITY','CAN COLLAPSE TO FEW MODES','COVERS THE DATA WELL'],['CONTROL','HARD TO STEER WITH TEXT','EASY TO CONDITION']]
    d.table(80,50,rows,[200,400,420],58,13)
    F['gan']=d
    # cost
    d=D(1200,360)
    rows=[['STAGE','CALLS PER IMAGE','COST'],['TEXT ENCODER','1','SMALL'],['DENOISER','20-50 (x2 WITH GUIDANCE)','LARGE'],['DECODER','1','MEDIUM']]
    d.table(120,50,rows,[300,380,260],58,13)
    d.text(600,310,'MOST OF THE TIME GOES INTO THE LOOP, WHICH IS WHY FEWER STEPS = FASTER IMAGES',12)
    F['cost']=d
    # alpha bar curve
    d=D(1200,440)
    d.axes(110,50,800,300,'DIFFUSION STEP','FRACTION OF IMAGE LEFT')
    d.plot(110,50,800,300,_ab,1,1000,0,1.02,fill=LBLUE)
    d.line(110+800*500/1000,50,110+800*500/1000,350,dash='5 5')
    d.circle(110+800*500/1000,50+300*(1-_ab(500)),7,'#d33')
    d.text(110+800*500/1000+14,50+300*(1-_ab(500))-16,'STEP 500: ALPHA BAR = 0.08',12,'start')
    d.text(950,120,'ONE LINE GIVES\nANY STEP:\n\nIMG x SQRT(A)\n+ NOISE x SQRT(1-A)',12,'start')
    d.text(510,410,'CUMULATIVE ALPHA OVER A LINEAR SCHEDULE',11)
    F['alphabar']=d
    # lora
    d=D(1200,320)
    d.rect(80,90,200,140,WHITE); d.rect(80,90,200,140,'none')
    d.text(180,255,'FROZEN WEIGHT  W',12)
    d.rect(400,120,90,80,LBLUE); d.rect(400,120,90,80,'none'); d.text(445,220,'A',12)
    d.rect(510,60,90,200,LBLUE); d.rect(510,60,90,200,'none'); d.text(555,285,'B',12)
    d.text(930,95,'A IS 200 x 8,\nB IS 8 x 140:\nABOUT 1% OF\nTHE PARAMETERS',12,'start')
    d.arrow(300,160,390,160); d.arrow(600,160,690,160)
    d.rect(700,90,200,140,'none'); d.rect(700,90,200,140,'none')
    d.text(800,255,'W + AB',12)
    d.text(600,40,'A LOW RANK ADAPTER CHANGES THE UPDATE, NOT THE WEIGHT',12)
    F['lora']=d
    # latent tokens
    d=D(1200,340)
    for k,(n,lab) in enumerate([(64,'512 x 512  =  4,096 TOKENS'),(128,'1024 x 1024  =  16,384 TOKENS')]):
        cell=200.0/n
        x=60+k*300
        d.rect(x,60,200,200,WHITE); d.rect(x,60,200,200,'none')
        for i in range(n):
            for j in range(n):
                if (i+j)%2==0: d.raw(f'<rect x="{x+i*cell}" y="{60+j*cell}" width="{cell+.3}" height="{cell+.3}" fill="#cfe3f7"/>')
        d.text(x+100,285,lab,11)
    d.text(700,140,'4x THE PIXELS\n= 16x THE ATTENTION',13,'start')
    F['tokens']=d
    # mask seam
    d=D(1200,420)
    for k,soft in enumerate([False,True]):
        x=60+k*300
        d.rect(x,60,240,200,'#cfe3f7'); d.rect(x,60,240,200,'none')
        hx,hy,hw,hh=x+90,110,90,100
        d.raw(f'<rect x="{hx}" y="{hy}" width="{hw}" height="{hh}" fill="#fff"/>')
        if not soft:
            d.raw(f'<rect x="{hx}" y="{hy}" width="{hw}" height="{hh}" fill="none" stroke="#000"/>')
        else:
            for i in range(9):
                op=0.95*(9-i)/9
                for (rx,ry,rw,rh) in [(hx+i*3,hy,3.2,hh),(hx+hw-3-i*3,hy,3.2,hh),(hx,hy+i*3,hw,3.2),(hx,hy+hh-3-i*3,hw,3.2)]:
                    d.raw(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" fill="#cfe3f7" opacity="{op:.3f}"/>')
        d.text(x+120,285,'HARD EDGE: SEAM' if not soft else 'SOFT EDGE: NO SEAM',12)
    d.text(700,120,'THE MASK IS BLURRED\nA FEW PIXELS SO EVERY\nSTEP HAS A BORDER IT\nCAN MATCH',12,'start')
    F['seam']=d
    return F
