from dg import *
import math as m, random
B='#2244ff'
def hx(c): return '#%02x%02x%02x'%tuple(int(round(max(0,min(1,v))*255)) for v in c)
N=24; M=16
def scene(i,j):
    u=(i+0.5)/N; v=(j+0.5)/M
    c=[0.35+0.25*v,0.55+0.2*v,0.9-0.1*v]            # sky
    if v>0.62: c=[0.25,0.55+0.15*u,0.25]              # grass
    if (u-0.3)**2*1.6+(v-0.4)**2*3.2<0.05: c=[0.9,0.2,0.2]  # red ball
    if abs(u-0.72-0.25*(v-0.2))<0.04 and v<0.62: c=[0.95,0.9,0.3]   # yellow pole slanted
    return c
def bayer(i,j): # RGGB
    return 'R' if (i%2==0 and j%2==0) else 'B' if (i%2==1 and j%2==1) else 'G'
CH={'R':0,'G':1,'B':2}
def mosaic(i,j): return scene(i,j)[CH[bayer(i,j)]]
def tint(k,v): c=[0,0,0]; c[CH[k]]=v; return c
def inb(i,j): return 0<=i<N and 0<=j<M
def nearest(i,j):
    out=[0,0,0]
    for k in 'RGB':
        if bayer(i,j)==k: out[CH[k]]=mosaic(i,j); continue
        best=None
        for di,dj in [(0,0),(-1,0),(0,-1),(-1,-1),(1,0),(0,1),(1,1),(1,-1),(-1,1)]:
            a,b=i+di,j+dj
            if inb(a,b) and bayer(a,b)==k: best=mosaic(a,b); break
        out[CH[k]]=best if best is not None else 0
    return out
def bilinear(i,j):
    out=[0,0,0]
    for k in 'RGB':
        if bayer(i,j)==k: out[CH[k]]=mosaic(i,j); continue
        vals=[mosaic(i+di,j+dj) for di in (-1,0,1) for dj in (-1,0,1) if (di or dj) and inb(i+di,j+dj) and bayer(i+di,j+dj)==k and (abs(di)+abs(dj)==1 or k!='G')]
        if k=='G': vals=[mosaic(i+di,j+dj) for di,dj in [(-1,0),(1,0),(0,-1),(0,1)] if inb(i+di,j+dj) and bayer(i+di,j+dj)=='G']
        out[CH[k]]=sum(vals)/len(vals) if vals else 0
    return out
def grid(d,x,y,cell,fn,stroke='#fff',n=N,mm=M):
    for j in range(mm):
        for i in range(n):
            d.rect(x+i*cell,y+j*cell,cell+0.5,cell+0.5,hx(fn(i,j)),'none',0)
    d.rect(x,y,n*cell,mm*cell,'none',BLACK,1)
def gauss(c,w): return lambda t:m.exp(-((t-c)/w)**2)
def figs():
    F={}
    # pipeline
    d=D(1200,380); d.title('FROM LIGHT TO A FILE: EVERY STEP IS AN APPROXIMATION')
    d.flow(20,120,['PHOTONS\nCOUNTED','BAYER\nFILTER','DEMOSAIC\n(GUESS)','TONE CURVE\n+ WHITE BALANCE','DENOISE\n+ SHARPEN','COMPRESS\n(JPEG)'],165,100,18,[LCYAN,LBLUE,PINK,YELLOW,LGREEN,LPINK],12)
    d.text(600,290,'AT EVERY STEP THE CAMERA MAKES A GUESS ABOUT WHAT THE SCENE LOOKED LIKE.',13)
    F['pipeline']=d
    # film grains
    d=D(1200,420); d.title('FILM: LIGHT TURNS SILVER HALIDE INTO METALLIC SILVER')
    random.seed(1)
    for k,(nm,p) in enumerate([('BEFORE EXPOSURE',0.0),('EXPOSED',0.5),('DEVELOPED: DARK WHERE LIT',1.0)]):
        x=60+k*390; d.rect(x,90,340,220,WHITE)
        for _ in range(60):
            px=x+20+random.random()*300; py=100+random.random()*200; lit=(px-x)>170
            col='#222' if (lit and p>0) else '#ddd'; d.circle(px,py,7,col,'#888',1)
        d.line(x+170,90,x+170,310,dash='4 4'); d.text(x+85,330,'SHADOW',10); d.text(x+255,330,'LIGHT',10); d.text(x+170,365,nm,12)
    F['grains']=d
    # color film layers
    d=D(1200,460); d.title('COLOR FILM IS A STACK OF LAYERS')
    layers=[('BLUE-SENSITIVE EMULSION','#A0B4FF'),('YELLOW FILTER: BLOCKS BLUE','#FFF1A8'),('GREEN-SENSITIVE EMULSION','#A8F0C0'),('RED-SENSITIVE EMULSION','#FF9A9A'),('BASE',GREY)]
    for i,(a,c) in enumerate(layers): d.box(200,80+i*64,500,58,a,c,13)
    d.arrow(120,90,120,330,sw=3); d.text(110,70,'LIGHT',12,'end') if False else d.text(120,70,'LIGHT',12)
    d.text(930,170,'BLUE LIGHT STOPS\nHERE (FILTER)',12); d.text(930,260,'GREEN + RED REACH\nTHE MIDDLE LAYER',12); d.text(930,340,'ONLY RED REACHES\nTHE BOTTOM LAYER',12)
    F['filmlayers']=d
    # sensitivities
    d=D(1200,460); d.title('SENSITIVITY BY WAVELENGTH')
    d.axes(100,70,800,300,'WAVELENGTH (nm): 400 ... 700','SENSITIVITY')
    for c,w,col,nm in [(0.2,0.12,B,'BLUE'),(0.5,0.14,'#118811','GREEN'),(0.78,0.14,'#d33','RED')]:
        d.plot(100,70,800,300,gauss(c,w),0,1,0,1.1,n=200,stroke=col,sw=3)
    d.text(260,120,'BLUE',12,fill=B); d.text(500,100,'GREEN',12,fill='#118811'); d.text(750,120,'RED',12,fill='#d33')
    d.text(1020,200,'EACH FILTER PASSES\nA BROAD BAND, NOT A\nSINGLE COLOR. THE\nOVERLAP IS WHAT\nLETS US RECOVER HUE.',12,'start')
    F['sens']=d
    # photodiode wells
    d=D(1200,420); d.title('A PHOTODIODE COUNTS PHOTONS AS STORED ELECTRONS')
    for k,(n,nm) in enumerate([(2,'DIM'),(6,'MEDIUM'),(12,'BRIGHT'),(12,'FULL WELL: CLIPS')]):
        x=90+k*280; d.rect(x,110,160,200,WHITE); fill=min(n,12)
        d.rect(x,310-fill*16,160,fill*16,'#B3EAFF')
        for e in range(fill): d.circle(x+25+(e%4)*37,300-(e//4)*30-6,8,'#4488ff')
        d.text(x+80,340,nm,12); d.text(x+80,365,'%d e-'%(n*1000),11)
    F['wells']=d
    # CCD vs CMOS
    d=D(1200,460); d.title('CCD READS PIXELS IN SERIES. CMOS READS EACH PIXEL LOCALLY.')
    for k in range(2):
        x=100+k*560
        for j in range(4):
            for i in range(4): d.rect(x+i*70,100+j*70,60,60,LBLUE if k==0 else LGREEN)
        d.text(x+140,420,['CCD','CMOS'][k],14)
    d.path('M 120 130 L 330 130 L 330 200 L 120 200 L 120 270 L 330 270 L 330 340 L 120 340',stroke='#d33',sw=2,arrow=True)
    for j in range(4):
        for i in range(4): d.circle(x+i*70+30 if False else 680+i*70,130+j*70,6,YELLOW)
    d.text(240,390,'CHARGE SHIFTED OUT ONE PIXEL AT A TIME',11); d.text(800,390,'AN AMPLIFIER NEXT TO EVERY PHOTODIODE',11)
    F['ccdcmos']=d
    # bayer pattern
    d=D(1200,540); d.title('THE BAYER FILTER MOSAIC')
    cols={'R':'#FF9A9A','G':'#A8F0C0','B':'#A0B4FF'}
    for j in range(8):
        for i in range(8): d.rect(100+i*52,80+j*52,52,52,cols[bayer(i,j)]); d.text(126+i*52,112+j*52,bayer(i,j),13)
    d.rect(100,80,104,104,'none','#000',3)
    d.text(560,120,'THE REPEATING 2 x 2 TILE (OUTLINED):',13,'start'); 
    for i in range(2):
        for j in range(2): d.rect(620+i*60,150+j*60,60,60,cols[bayer(i,j)]); d.text(650+i*60,188+j*60,bayer(i,j),14)
    d.text(560,320,'RGGB: ONE RED, TWO GREEN, ONE BLUE',13,'start')
    F['bayer']=d
    # shares
    d=D(1200,360); d.title('50% GREEN, 25% RED, 25% BLUE')
    for i,(nm,p,c) in enumerate([('GREEN',50,'#A8F0C0'),('RED',25,'#FF9A9A'),('BLUE',25,'#A0B4FF')]):
        d.rect(160,90+i*70,p*10,50,c); d.text(180+p*10,122+i*70,'%d%%'%p,14,'start'); d.text(150,122+i*70,nm,13,'end')
    d.text(600,330,'GREEN GETS DOUBLE BECAUSE OUR EYES TAKE MOST OF THEIR BRIGHTNESS FROM GREEN.',12)
    F['shares']=d
    # scene
    d=D(1200,510); d.title('THE SCENE THE LENS PROJECTS (24 x 16 PIXELS)')
    grid(d,300,60,24,scene); d.text(600,490,'EVERY PIXEL HAS A TRUE RED, GREEN AND BLUE VALUE. THE SENSOR WILL RECORD ONLY ONE.',12)
    F['scene']=d
    # mosaic
    d=D(1200,510); d.title('WHAT THE SENSOR RECORDS: ONE COLOR PER PIXEL')
    grid(d,300,60,24,lambda i,j:tint(bayer(i,j),mosaic(i,j)) if False else [mosaic(i,j) if bayer(i,j)=='R' else 0.12*0,0,0] if False else ([mosaic(i,j)*(1 if bayer(i,j)=='R' else 0)+0.0,0,0] if bayer(i,j)=='R' else [0,mosaic(i,j),0] if bayer(i,j)=='G' else [0,0,mosaic(i,j)]))
    d.text(600,490,'EACH CELL SHOWS ITS ONE MEASURED CHANNEL, TINTED BY ITS FILTER.',12)
    F['mosaic']=d
    # channels
    d=D(1200,380); d.title('EACH CHANNEL HAS HOLES')
    for k,ch in enumerate('RGB'):
        x=40+k*390; cell=15
        for j in range(M):
            for i in range(N):
                if bayer(i,j)==ch: d.rect(x+i*cell,70+j*cell,cell,cell,hx(tint(ch,mosaic(i,j)) if False else ([mosaic(i,j),0,0] if ch=='R' else [0,mosaic(i,j),0] if ch=='G' else [0,0,mosaic(i,j)])),'none',0)
                else: d.rect(x+i*cell,70+j*cell,cell,cell,'#eee','none',0)
        d.rect(x,70,N*cell,M*cell,'none',BLACK,1); d.text(x+180,345,{'R':'RED: 25% MEASURED','G':'GREEN: 50% MEASURED','B':'BLUE: 25% MEASURED'}[ch],12)
    F['channels']=d
    # nearest
    d=D(1200,510); d.title('DEMOSAIC 1: COPY THE NEIGHBOUR')
    grid(d,300,60,24,nearest); d.text(600,490,'BLOCKY EDGES AND COLOR FRINGES, ESPECIALLY ON THE RED BALL AND THE YELLOW POLE.',12)
    F['nearest']=d
    # bilinear
    d=D(1200,510); d.title('DEMOSAIC 2: AVERAGE THE NEIGHBOURS (BILINEAR)')
    grid(d,300,60,24,bilinear); d.text(600,490,'SMOOTHER, BUT EDGES SOFTEN AND THIN FRINGES REMAIN.',12)
    F['bilinear']=d
    # comparison crop
    d=D(1200,520); d.title('ORIGINAL, NEAREST, BILINEAR (ZOOM ON THE POLE)')
    for k,(nm,fn) in enumerate([('TRUE SCENE',scene),('NEAREST',nearest),('BILINEAR',bilinear)]):
        x=60+k*385
        for j in range(8):
            for i in range(10):
                d.rect(x+i*34,90+j*34,34.5,34.5,hx(fn(i+14,j+3)),'none',0)
        d.rect(x,90,340,272,'none',BLACK,1); d.text(x+170,395,nm,13)
    d.text(600,460,'BOTH METHODS INVENT COLORS ALONG THE EDGE THAT WERE NEVER IN THE SCENE.',12)
    F['compare']=d
    # worked green
    d=D(1200,500); d.title('FILLING IN GREEN AT A RED PIXEL')
    vals=[[None,0.52,None],[0.60,'?',0.64],[None,0.58,None]]
    for j in range(3):
        for i in range(3):
            c='#FF9A9A' if (i,j)==(1,1) else '#A8F0C0' if vals[j][i] is not None else '#eee'
            d.rect(120+i*100,90+j*100,100,100,c); d.text(170+i*100,150+j*100,'R' if (i,j)==(1,1) else ('%.2f'%vals[j][i] if vals[j][i] else ''),18)
    d.text(560,200,'green = (0.52 + 0.60 + 0.64 + 0.58) / 4',16,'start'); d.text(560,250,'= 0.585',16,'start'); d.text(560,320,'THE FOUR GREEN NEIGHBOURS VOTE.\nTHE RESULT IS A GUESS, NOT A MEASUREMENT.',13,'start')
    F['worked']=d
    # red at blue
    d=D(1200,480); d.title('FILLING IN RED AT A BLUE PIXEL AND AT A GREEN PIXEL')
    for k,(nm,pat) in enumerate([('AT BLUE: AVERAGE 4 DIAGONAL REDS',[['R',0,'R'],[0,'B',0],['R',0,'R']]),('AT GREEN: AVERAGE 2 REDS (LEFT AND RIGHT)',[[0,0,0],['R','G','R'],[0,0,0]])]):
        x=100+k*560
        for j in range(3):
            for i in range(3):
                p=pat[j][i]; c={'R':'#FF9A9A','B':'#A0B4FF','G':'#A8F0C0',0:'#eee'}[p]; d.rect(x+i*80,90+j*80,80,80,c); d.text(x+40+i*80,140+j*80,str(p) if p else '',16)
        d.text(x+120,370,nm,11)
    F['redblue']=d
    # moire
    d=D(1200,460); d.title('FINE REPEATING PATTERNS FOOL THE GUESS')
    for k,(nm,pw) in enumerate([('FINE STRIPES (TRUE)',2),('ILLUSTRATION: FALSE COLOR AND MOIRE',3)]):
        x=100+k*560
        for j in range(16):
            for i in range(24):
                if k==0: c=[0.9]*3 if (i//1)%2==0 else [0.1]*3
                else:
                    v=1 if ((i*2+j)%3==0) else 0.15; c=[v,0.3+0.5*((i+j)%3==1),v*0.6+0.3*((i+j)%3==2)]
                d.rect(x+i*20,70+j*20,20.5,20.5,hx(c),'none',0)
        d.rect(x,70,480,320,'none',BLACK,1); d.text(x+240,420,nm,12)
    F['moire']=d
    # tone curve
    d=D(1200,480); d.title('THE SENSOR IS LINEAR. OUR EYES ARE NOT.')
    d.axes(100,70,500,320,'LIGHT (LINEAR)','STORED VALUE'); d.plot(100,70,500,320,lambda t:t,0,1,0,1,stroke='#bbb',sw=2); d.plot(100,70,500,320,lambda t:t**(1/2.2),0,1,0,1,stroke=B,sw=3)
    d.text(700,150,'GREY: LINEAR STORAGE',12,'start',fill='#888'); d.text(700,200,'BLUE: TONE CURVE (gamma 2.2)',12,'start',fill=B)
    d.text(700,280,'THE CURVE LIFTS SHADOWS:\n10% OF THE LIGHT BECOMES\nABOUT 35% OF THE RANGE.',12,'start')
    F['tone']=d
    # banding
    d=D(1200,440); d.title('WHY: 8 BITS HAVE ONLY 256 STEPS TO SPEND')
    ramp_lin=lambda t:[t]*3
    levels=lambda f,n:[f(i/(n-1)) for i in range(n)]
    for k,(nm,fn) in enumerate([('LINEAR STORAGE: THE DARK END GETS FEW STEPS',lambda t:min(1,round(t*255*0.05)/255*20) if False else (lambda q:q)((int((t**1.0)*255)//1)/255 if False else t)),('WITH A TONE CURVE: STEPS SPREAD EVENLY TO THE EYE',None)]): pass
    # shadows posterized: take only first 12 linear levels for dark region
    for k,nm in enumerate(['SHADOW REGION STORED LINEARLY: 12 VISIBLE STEPS','SAME REGION WITH A TONE CURVE: 60 STEPS']):
        n=12 if k==0 else 60
        for i in range(n): d.rect(100+i*1000/n,100+k*140,1000/n+0.5,100,hx([ (i/(n-1))**(1/1)*0.35 if k==0 else (i/(n-1))*0.35 ]*3),'none',0) if False else d.rect(100+i*1000/n,100+k*140,1000/n+0.5,100,hx([(i/(n-1))*0.45]*3),'none',0)
        d.rect(100,100+k*140,1000,100,'none',BLACK,1); d.text(600,225+k*140,nm,12)
    F['banding']=d
    # white balance
    d=D(1200,460); d.title('WHITE BALANCE: UNDO THE COLOR OF THE LIGHT')
    cast=[1.0,0.7,0.4]
    d.text(300,70,'GREY CARD UNDER TUNGSTEN',12); swatch=lambda x,y,w,h,c,l:(d.rect(x,y,w,h,hx(c),BLACK,1),d.text(x+w/2,y+h+18,l,11))
    swatch(300-70,100,140,120,[0.6*cast[0],0.6*cast[1],0.6*cast[2]],'WHAT THE SENSOR SEES')
    d.arrow(400,160,520,160); d.box(530,120,200,80,'MULTIPLY CHANNELS\nR x 0.7  G x 1.0  B x 1.75',YELLOW,11); d.arrow(740,160,860,160)
    swatch(870,100,140,120,[0.42,0.42,0.42*1.75*0.4/0.42*1.0 if False else 0.42],'NEUTRAL AGAIN')
    for k,(nm,c) in enumerate([('TUNGSTEN',[1,0.75,0.45]),('SHADE',[0.75,0.9,1]),('FLUORESCENT',[0.85,1,0.85]),('DAYLIGHT',[1,1,1])]):
        d.rect(100+k*270,320,240,70,hx([0.8*c[0],0.8*c[1],0.8*c[2]]),BLACK,1); d.text(220+k*270,415,nm,11)
    F['wb']=d
    # noise stacking
    d=D(1200,440); d.title('STACKING FRAMES AVERAGES AWAY NOISE')
    for k,n in enumerate([1,4,16]):
        random.seed(7+k)
        def px(i,j,n=n):
            base=scene(i,j)
            acc=[0,0,0]
            for _ in range(n):
                nz=random.gauss(0,0.25); acc=[acc[c]+base[c]+nz*(1 if c==1 else 0.8) for c in range(3)]
            return [a/n for a in acc]
        grid(d,60+k*385,90,13.5,px) if False else None
        for j in range(M):
            for i in range(N):
                d.rect(60+k*385+i*13.5,90+j*13.5,14,14,hx(px(i,j)),'none',0)
        d.rect(60+k*385,90,324,216,'none',BLACK,1); d.text(222+k*385,335,'%d FRAME%s'%(n,'' if n==1 else 'S'),13)
    d.text(600,390,'NOISE IS RANDOM, THE SCENE IS NOT. AVERAGING N FRAMES CUTS NOISE BY SQRT(N).',12)
    F['stack']=d
    # iso
    d=D(1200,440); d.title('ISO AMPLIFIES THE NOISE ALONG WITH THE SIGNAL')
    rows=[('LOW LIGHT, ISO 100',0.1,0.06),('LOW LIGHT, ISO 3200 (x32)',3.2,1.9),('BRIGHT, ISO 100',1.0,0.1)]
    for i,(nm,s,n) in enumerate(rows):
        y=90+i*100; d.text(330,y+20,nm,12,'end'); d.rect(350,y,min(s,3.2)*140,30,B); d.rect(350,y+36,n*140,24,PINK)
    d.text(950,150,'BLUE: SIGNAL\nRED: NOISE',13,'start'); d.text(950,260,'AMPLIFYING A WEAK SIGNAL\nBRINGS ITS NOISE ALONG.\nTHE RATIO DOES NOT IMPROVE.',12,'start')
    F['iso']=d
    # HDR
    d=D(1200,500); d.title('HDR: MERGE SHORT AND LONG EXPOSURES')
    def sc2(u,v): return [min(1,max(0.0,(0.1+1.6*u)*e)) for e in (1,)]*3
    def scn(e): return lambda i,j:[min(1,max(0,((0.05+1.8*(i/N))*(0.3+0.7*(j/M)*0+0.0))*e*(0.9 if j<8 else 0.1)*(1)))]*3
    sceneH=lambda i,j:(0.9+0.9*i/N*0.1 if j<7 else 0.04+0.06*i/N)
    for k,(nm,e) in enumerate([('SHORT: HIGHLIGHTS KEPT',0.55),('LONG: SHADOWS KEPT',4.0)]):
        grid(d,60+k*320,90,10,lambda i,j,e=e:[min(1,sceneH(i,j)*e)]*3 if True else None,n=24,mm=16) if False else None
        for j in range(M):
            for i in range(N): d.rect(60+k*320+i*12.5,90+j*12.5,13,13,hx([min(1,sceneH(i,j)*e)]*3),'none',0)
        d.rect(60+k*320,90,300,200,'none',BLACK,1); d.text(210+k*320,315,nm,11)
    d.text(710,175,'MERGE',14); d.arrow(660,200,760,200)
    for j in range(M):
        for i in range(N): d.rect(790+i*12.5,90+j*12.5,13,13,hx([min(1,max(sceneH(i,j)*0.55*1.0, sceneH(i,j)*4*0.25))**0.9]*3),'none',0)
    d.rect(790,90,300,200,'none',BLACK,1); d.text(940,315,'BOTH SKY AND GROUND VISIBLE',11)
    d.text(600,400,'EACH PIXEL TAKES ITS VALUE FROM WHICHEVER EXPOSURE CAPTURED IT BEST.',12)
    F['hdr']=d
    # portrait mode
    d=D(1200,460); d.title('PORTRAIT MODE: FAKE THE BLUR FROM A DEPTH MAP')
    phot=lambda i,j:scene(i,j)
    depth=lambda i,j:[0.1+0.8*(1-min(1,((i-7)**2+(j-6)**2)/70))]*3
    def blurred(i,j):
        near=((i-7)**2+(j-6)**2)<22
        if near: return scene(i,j)
        acc=[0,0,0]; n=0
        for a in range(-2,3):
            for b in range(-2,3):
                s=scene(min(N-1,max(0,i+a)),min(M-1,max(0,j+b))); acc=[acc[c]+s[c] for c in range(3)]; n+=1
        return [a/n for a in acc]
    for k,(nm,fn) in enumerate([('PHOTO',phot),('ESTIMATED DEPTH MAP',depth),('BACKGROUND BLURRED',blurred)]):
        for j in range(M):
            for i in range(N): d.rect(60+k*385+i*13.5,90+j*13.5,14,14,hx(fn(i,j)),'none',0)
        d.rect(60+k*385,90,324,216,'none',BLACK,1); d.text(222+k*385,335,nm,12)
    d.text(600,400,'A REAL LENS BLURS BY OPTICS. A PHONE BLURS BY SOFTWARE, AFTER GUESSING WHAT IS FAR AWAY.',12)
    F['portrait']=d
    # burst timeline
    d=D(1200,380); d.title('THE SHUTTER BUTTON IS LATE: FRAMES WERE ALREADY BEING CAPTURED')
    d.line(100,200,1100,200,sw=2)
    for i in range(10):
        x=130+i*95; d.rect(x-30,150,60,45,LBLUE if i!=6 else YELLOW); d.text(x,230,'t%d'%(i-6) if i!=6 else 'TAP',10)
    d.text(600,310,'THE PHONE MERGES FRAMES FROM BEFORE AND AFTER YOUR TAP INTO ONE "PHOTO".',12)
    F['burst']=d
    # real vs guessed
    d=D(1200,420); d.title('HOW MUCH OF THE COLOR DATA WAS MEASURED?')
    d.rect(150,120,300,80,'#A8F0C0'); d.text(300,165,'MEASURED: 1 OF 3 VALUES',13); d.rect(450,120,600,80,PINK); d.text(750,165,'INTERPOLATED: 2 OF 3 VALUES',13)
    d.text(600,260,'EVERY PIXEL HAS R, G AND B. THE SENSOR MEASURED ONE OF THEM.',13); d.text(600,300,'ABOUT TWO THIRDS OF THE COLOR NUMBERS IN A DEMOSAICED IMAGE ARE ESTIMATES.',13)
    F['guessed']=d
    # bit depth
    d=D(1200,400); d.title('RAW VERSUS JPEG')
    d.table(100,70,[['','RAW','JPEG'],['BITS PER CHANNEL','12 OR 14','8'],['TONAL STEPS','4,096 TO 16,384','256'],['DEMOSAICED','NOT YET','YES'],['WHITE BALANCE','JUST A TAG, UNDOABLE','BAKED IN'],['SIZE','LARGE','SMALL, LOSSY']],[320,420,320],48,13)
    F['rawjpeg']=d
    # alternatives
    d=D(1200,420); d.title('OTHER COLOR FILTER ARRAYS')
    arrs=[('BAYER RGGB',['RG','GB']),('RGBW (EXTRA WHITE)',['RW','WB']),('QUAD BAYER (PHONES)',['RRGG','RRGG','GGBB','GGBB'])]
    cols={'R':'#FF9A9A','G':'#A8F0C0','B':'#A0B4FF','W':'#FFFFFF'}
    for k,(nm,rows) in enumerate(arrs):
        x=100+k*370; n=len(rows)
        for j,r in enumerate(rows):
            for i,ch in enumerate(r): d.rect(x+i*(180/len(r)),100+j*(180/n),180/len(r),180/n,cols[ch]); d.text(x+i*(180/len(r))+90/len(r),100+j*(180/n)+90/n+4,ch,12)
        d.text(x+90,320,nm,12)
    F['cfa']=d
    # recap
    d=D(1200,500); d.title('A DIGITAL PHOTO IS AN INTERPRETATION')
    rows=[['STEP','WHAT IS MEASURED','WHAT IS GUESSED'],['SENSOR','PHOTONS IN EACH WELL','-'],['BAYER FILTER','ONE COLOR PER PIXEL','THE OTHER TWO'],['DEMOSAIC','-','2 OF 3 CHANNELS'],['TONE + WHITE BALANCE','-','HOW IT "SHOULD" LOOK'],['STACKING + ML','SEVERAL FRAMES','DEPTH, DETAIL, SKY']]
    d.table(80,70,rows,[300,380,380],58,13)
    F['recap']=d
    return F
