import math, numpy as np
from dg import *
from dg import _flow
rng=np.random.default_rng(7)

def G(v):
    v=max(0.0,min(1.0,float(v))); g=int(round(v*255)); return '#%02x%02x%02x'%(g,g,g)
def bip(v):
    v=max(-1.0,min(1.0,float(v)))
    return lerp_hex('#FFFFFF',BLUE,v) if v>=0 else lerp_hex('#FFFFFF',PINK,-v)
def panel(d,x,y,arr,cell=6,cmap=G):
    H,W=arr.shape
    for r in range(H):
        for c in range(W): d.rect(x+c*cell,y+r*cell,cell,cell,cmap(arr[r,c]),stroke=None)
    d.rect(x,y,W*cell,H*cell,'none',BLACK,1)
def plot_arr(d,x,y,w,h,arr,y0,y1,stroke=BLACK,sw=2,dash=None):
    n=len(arr); pts=[(x+w*i/(n-1), y+h-(max(y0,min(y1,v))-y0)/(y1-y0)*h) for i,v in enumerate(arr)]
    return d.poly(pts,stroke=stroke,sw=sw,close=False,dash=dash)
def frame(d,x,y,w,h,label,y0,y1,ticks=True):
    d.rect(x,y,w,h,'none',BLACK,1)
    if ticks:
        d.text(x-8,y+h,'%g'%y0,10,'end'); d.text(x-8,y+4,'%g'%y1,10,'end')
    d.text(x,y-10,label,12,'start')
def kgrid(d,x,y,k,cell=54,size=15,fills=None):
    for r in range(len(k)):
        for c in range(len(k[0])):
            v=k[r][c]; f=fills(v) if fills else WHITE
            d.box(x+c*cell,y+r*cell,cell,cell,str(v),f,size)

def smoothstep(t): return t*t*(3-2*t)
def value_noise(n,period,seed=1):
    r=np.random.default_rng(seed); knots=r.random(n//period+2)
    x=np.arange(n)/period; i=np.floor(x).astype(int); t=x-i
    return knots[i]*(1-smoothstep(t))+knots[i+1]*smoothstep(t)
def fractal1d(n,oct=4,seed=1):
    out=np.zeros(n); amp=1.0; per=n//4; tot=0
    for o in range(oct):
        out+=amp*value_noise(n,max(2,per),seed+o); tot+=amp; amp/=2; per=max(2,per//2)
    return out/tot
def fractal2d(H,W,oct=4,seed=3):
    acc=np.zeros((H,W)); amp=1.0; tot=0; r=np.random.default_rng(seed)
    gh,gw=3,3
    for o in range(oct):
        g=r.random((gh,gw))
        yy=np.linspace(0,gh-1.001,H); xx=np.linspace(0,gw-1.001,W)
        yi=np.floor(yy).astype(int); yf=yy-yi; xi=np.floor(xx).astype(int); xf=xx-xi
        yf=smoothstep(yf)[:,None]; xf=smoothstep(xf)[None,:]
        a=g[yi][:,xi]; b=g[np.minimum(yi+1,gh-1)][:,xi]; c=g[yi][:,np.minimum(xi+1,gw-1)]; e=g[np.minimum(yi+1,gh-1)][:,np.minimum(xi+1,gw-1)]
        acc+=amp*((a*(1-yf)+b*yf)*(1-xf)+(c*(1-yf)+e*yf)*xf)
        tot+=amp; amp/=2; gh=min(gh*2,H); gw=min(gw*2,W)
    return acc/tot
def testimg(H=72,W=96):
    a=np.full((H,W),0.85)
    a[14:44,12:38]=0.15
    yy,xx=np.mgrid[0:H,0:W]; a[((yy-42)**2+(xx-68)**2)<17**2]=0.45
    return a
def sobel2d(a):
    kx=np.array([[-1,0,1],[-2,0,2],[-1,0,1]])/4.0; ky=kx.T
    from numpy import pad
    p=pad(a,1,mode='edge')
    gx=sum(kx[r,c]*p[r:r+a.shape[0],c:c+a.shape[1]] for r in range(3) for c in range(3))
    gy=sum(ky[r,c]*p[r:r+a.shape[0],c:c+a.shape[1]] for r in range(3) for c in range(3))
    return gx,gy

def figs_a():
    F={}

    # --- shar pen kernels side by side
    d=D(1200,400,'sharpkernels'); d.text(600,26,'A BLUR KERNEL VS A SHARPEN KERNEL',15)
    kgrid(d,240,70,[[1,1,1],[1,1,1],[1,1,1]],fills=lambda v:LBLUE)
    d.text(321,260,'BOX BLUR: NINE 1/9s','' and 13 or 13)
    d.text(321,282,'EVERYONE EQUAL, SUM = 1',12)
    kgrid(d,700,70,[[0,-1,0],[-1,5,-1],[0,-1,0]],fills=lambda v:PINK if v>1 else (BLUE if v<0 else WHITE))
    d.text(781,260,'SHARPEN: BIG CENTER, NEGATIVE RING',13)
    d.text(781,282,'5 - 4 = 1: STILL SUMS TO 1, BRIGHTNESS PRESERVED',12)
    d.text(550,170,'VS',16)
    d.text(600,340,'A BLUR AVERAGES YOU WITH YOUR NEIGHBORS. A SHARPEN AMPLIFIES HOW MUCH YOU DIFFER.',12)
    F['sharpkernels']=d

    # --- sharpen response on flat vs edge (computed 1D)
    n=120; sig=np.full(n,0.4); sig[40:80]=0.8
    k=np.array([-0.5,2.0,-0.5]); resp=np.convolve(sig,k,'same')-sig
    sharp=sig+resp
    d=D(1200,400,'sharpflat'); d.text(600,26,'WHAT A SHARPEN KERNEL DOES, FLAT VS EDGE',15)
    for i,(arr,lab,y0,y1) in enumerate([(sig,'THE SIGNAL',0,1),(resp,'KERNEL RESPONSE',-0.35,0.35),(sharp,'SIGNAL + RESPONSE',0,1)]):
        x=60+i*390; frame(d,x,70,340,220,lab,y0,y1)
        plot_arr(d,x,70,340,220,arr,y0,y1)
        if y0<0: d.line(x,70+110,x+340,70+110,dash='4 4',stroke='#999')
    d.text(600,330,'NOTHING HAPPENS WHERE THE IMAGE IS FLAT - THE NEIGHBORS CANCEL THE CENTER EXACTLY.',12)
    F['sharpflat']=d

    # --- unsharp mask flow
    d=D(1200,300,'unsharpflow'); d.text(600,26,'THE UNSHARP MASK, STEP BY STEP',15)
    _flow(d,50,90,['ORIGINAL','BLURRED\nCOPY','SUBTRACT:\nDETAIL ONLY','ORIGINAL +\n2 x DETAIL','SHARPER'],w=180,h=70,gap=25,size=12,
          fills=[WHITE,LBLUE,YELLOW,YELLOW,GREEN])
    d.text(600,210,'SHARPENING BY BLURRING: KEEP THE ORIGINAL, ADD ITS OWN EDGES BACK, AMPLIFIED.',12)
    d.text(600,240,'EVERY "SHARPEN" SLIDER YOU HAVE EVER USED DOES SOME VERSION OF THIS.',12)
    F['unsharpflow']=d

    # --- unsharp math (computed)
    n=160; orig=np.full(n,0.25); orig[80:]=0.75
    k1=np.exp(-0.5*(np.arange(-8,9)/3.0)**2); k1/=k1.sum()
    blurred=np.convolve(np.pad(orig,8,'edge'),k1,'same')[8:-8]
    detail=orig-blurred; sharpened=orig+1.5*detail
    d=D(1200,560,'unsharpmath'); d.text(600,26,'THE UNSHARP MASK IN NUMBERS',15)
    for i,(arr,lab,y0,y1) in enumerate([(orig,'ORIGINAL: ONE STEP',0,1),(blurred,'BLURRED COPY',0,1),(detail,'DETAIL = ORIGINAL - BLURRED',-0.3,0.3),(sharpened,'ORIGINAL + 1.5 x DETAIL: SHARPER, WITH A LITTLE OVERSHOOT',0,1)]):
        y=60+i*120; frame(d,120,y,960,90,lab,y0,y1)
        plot_arr(d,120,y,960,90,arr,y0,y1)
        if y0<0: d.line(120,y+45,1080,y+45,dash='4 4',stroke='#999')
    F['unsharpmath']=d

    # --- halos
    over=orig+4.0*detail
    d=D(1200,340,'halos'); d.text(600,26,'TOO MUCH: THE HALOS GIVE IT AWAY',15)
    frame(d,120,60,960,200,'SAME EDGE, AMOUNT x 4',0,1)
    plot_arr(d,120,60,960,200,orig,0,1,stroke='#999',dash='6 4')
    plot_arr(d,120,60,960,200,over,0,1)
    xi=120+960*(80+13)/159; d.text(xi+40,95,'LIGHT HALO',12,'start')
    d.text(xi-40,250,'DARK HALO',12,'end')
    d.text(600,300,'THE OVERSHOOT ON EACH SIDE OF THE EDGE IS EXACTLY WHAT THOSE UGLY PHOTO HALOS ARE.',12)
    F['halos']=d

    # --- unsharp name
    d=D(1200,280,'unsharpname'); d.text(600,26,'WHY "UNSHARP"? A FILM-ERA TRICK',15)
    _flow(d,120,80,['BLURRY ("UNSHARP")\nDUPLICATE NEGATIVE','SANDWICH WITH\nTHE ORIGINAL','PRINT: EDGES GAIN\nCONTRAST'],w=280,h=80,gap=60,size=12,fills=[LBLUE,WHITE,GREEN])
    d.text(600,220,'PHOTOGRAPHERS DID IT IN THE DARKROOM DECADES BEFORE PHOTOSHOP. THE NAME STUCK.',12)
    F['unsharpname']=d

    # --- sobel kernels
    d=D(1200,420,'sobel'); d.text(600,26,'THE SOBEL KERNELS: DIFFERENCE OPERATORS',15)
    kgrid(d,150,70,[[-1,0,1],[-2,0,2],[-1,0,1]],fills=lambda v:BLUE if v>0 else (PINK if v<0 else WHITE))
    d.text(231,260,'SOBEL X',14); d.text(231,284,'ANSWERS: HOW FAST DOES IT\nCHANGE LEFT TO RIGHT?',11)
    kgrid(d,700,70,[[-1,-2,-1],[0,0,0],[1,2,1]],fills=lambda v:BLUE if v>0 else (PINK if v<0 else WHITE))
    d.text(781,260,'SOBEL Y',14); d.text(781,284,'ANSWERS: HOW FAST DOES IT\nCHANGE TOP TO BOTTOM?',11)
    d.text(490,180,'ONE SIDE POSITIVE,\nONE SIDE NEGATIVE,\nZEROS DOWN THE MIDDLE',12)
    d.text(600,360,'FLAT IMAGE IN, ZERO OUT: THE POSITIVES AND NEGATIVES CANCEL. INVENTED IN 1968, STILL EVERYWHERE.',12)
    F['sobel']=d

    # --- edge maps (computed 2D)
    a=testimg(); gx,gy=sobel2d(a); mag=np.sqrt(gx*gx+gy*gy); mag/=mag.max()
    d=D(1200,380,'edgemaps'); d.text(600,26,'EDGE DETECTION ON A REAL TEST IMAGE',15)
    panel(d,40,60,a,3.6,G); d.text(40+96*1.8,60+72*3.6+24,'ORIGINAL',12)
    panel(d,340,60,gx/ (np.abs(gx).max()+1e-9),3.6,bip); d.text(340+96*1.8,60+72*3.6+24,'GX: VERTICAL EDGES, SIGNED',12)
    panel(d,640,60,gy/(np.abs(gy).max()+1e-9),3.6,bip); d.text(640+96*1.8,60+72*3.6+24,'GY: HORIZONTAL EDGES, SIGNED',12)
    panel(d,940,60,mag,3.6,G); d.text(940+96*1.8,60+72*3.6+24,'MAGNITUDE: EDGE STRENGTH',12)
    d.text(600,360,'BLUE = GETTING BRIGHTER, PINK = GETTING DARKER. MAGNITUDE = SQRT(GX^2 + GY^2).',11)
    F['edgemaps']=d

    # --- edge direction
    H2,W2=80,80; yy,xx=np.mgrid[0:H2,0:W2]; circ=(((yy-40)**2+(xx-40)**2)<24**2).astype(float)*0.75+0.1
    gx2,gy2=sobel2d(circ); mag2=np.sqrt(gx2**2+gy2**2)
    d=D(1200,460,'edgedir'); d.text(600,26,'EDGES HAVE A DIRECTION TOO',15)
    panel(d,180,50,circ,4,G); panel(d,700,50,mag2/mag2.max(),4,G)
    for ang in np.linspace(0,2*np.pi,13)[:-1]:
        cxp,cyp=40+24*math.cos(ang),40+24*math.sin(ang); r0,c0=int(round(cyp)),int(round(cxp))
        vx,vy=gx2[r0,c0],gy2[r0,c0]; m=math.hypot(vx,vy)+1e-9
        x0p,y0p=700+c0*4+2,50+r0*4+2
        d.arrow(x0p,y0p,x0p+18*vx/m,y0p+18*vy/m,sw=2)
    d.text(340,50+80*4+30,'THE IMAGE',12); d.text(860,50+80*4+30,'GRADIENT AT EACH EDGE PIXEL',12)
    d.text(600,445,'THE GRADIENT POINTS ACROSS THE EDGE, SO THE EDGE ITSELF RUNS AT RIGHT ANGLES TO IT.',12)
    F['edgedir']=d

    # --- laplacian
    d=D(1200,340,'edgezero'); d.text(600,26,'THE SECOND DIFFERENCE: A ZERO CROSSING ON EVERY EDGE',15)
    kgrid(d,140,70,[[0,1,0],[1,-4,1],[0,1,0]],cell=54,fills=lambda v:PINK if v<0 else (BLUE if v>0 else WHITE))
    d.text(221,262,'LAPLACIAN KERNEL',12)
    lap=np.convolve(orig,np.array([1.0,-2,1]),'same')
    frame(d,560,70,560,180,'STEP -> LAPLACIAN RESPONSE',-0.6,0.6)
    plot_arr(d,560,70,560,180,lap,-0.6,0.6); d.line(560,70+90,1120,70+90,dash='4 4',stroke='#999')
    d.text(560+560*(80)/159,300,'CROSSES ZERO EXACTLY ON THE EDGE',11)
    d.text(221,300,'SUMS TO ZERO: BLIND TO FLAT,\nBLIND TO RAMPS, FIRES ONLY ON CURVATURE',11)
    F['edgezero']=d

    # --- cv ladder
    d=D(1200,280,'cvladder'); d.text(600,26,'EDGES ARE THE FRONT DOOR OF COMPUTER VISION',15)
    _flow(d,80,80,['PIXELS','EDGES','SHAPES','OBJECTS','DECISIONS'],w=170,h=64,gap=40,size=13,fills=[GREY,LBLUE,YELLOW,ORANGE,GREEN])
    d.text(600,200,'A SELF-DRIVING CAR STARTS BY ASKING: WHERE DOES THE IMAGE CHANGE QUICKLY?',12)
    d.text(600,230,'THE ANSWER COMES FROM A 3x3 GRID OF NUMBERS OLDER THAN THE MOON LANDING.',12)
    F['cvladder']=d

    # --- cnn learned kernels
    d=D(1200,380,'cnn'); d.text(600,26,'A NETWORK REDISCOVERS THESE KERNELS ON ITS OWN',15)
    gk=np.exp(-0.5*(np.mgrid[-2:3,-2:3][0]**2+np.mgrid[-2:3,-2:3][1]**2)/1.2**2)
    for i in range(12):
        ang=math.pi*i/12; fx=2*math.pi*(1+i%3)/5
        yy2,xx2=np.mgrid[-2:3,-2:3]; gr=np.cos(fx*(xx2*math.cos(ang)+yy2*math.sin(ang)))*gk
        x0p=90+(i%6)*180; y0p=60+(i//6)*140
        for r in range(5):
            for c in range(5): d.rect(x0p+c*24,y0p+r*24,24,24,bip(gr[r,c]),stroke=None)
        d.rect(x0p,y0p,120,120,'none',BLACK,1)
    d.text(600,345,'FIRST-LAYER KERNELS OF A TRAINED VISION NETWORK: EDGE DETECTORS AT EVERY ANGLE. LEARNED, NOT DESIGNED.',11)
    F['cnn']=d

    # --- noise types
    white=rng.random((80,120)); perl=fractal2d(80,120,4,5)
    d=D(1200,450,'noisetypes'); d.text(600,26,'TWO KINDS OF RANDOM',15)
    panel(d,140,60,white,4,G); d.text(140+240,60+320+24,'WHITE NOISE: EVERY PIXEL ON ITS OWN',12)
    panel(d,660,60,perl,4,G); d.text(660+240,60+320+24,'SMOOTH NOISE: RANDOM, BUT CONTINUOUS',12)
    d.text(600,435,'STATIC VS CLOUDS. THE SECOND KIND TAKES WORK - AND IT IS THE USEFUL KIND.',11)
    F['noisetypes']=d

    # --- banding
    W3,H3=150,24; ramp=np.tile(np.linspace(0,1,W3),(H3,1)); quant=np.floor(ramp*11)/11
    d=D(1200,400,'banding'); d.text(600,26,'BANDING: WHEN SMOOTH BECOMES STRIPED',15)
    panel(d,150,70,ramp,5,G); d.text(150+W3*5/2,70+H3*5+24,'A SMOOTH GRADIENT',12)
    panel(d,150,230,quant,5,G); d.text(150+W3*5/2,230+H3*5+24,'ROUNDED TO 12 LEVELS: THE STEPS SHOW UP AS BANDS',12)
    for i in range(1,12): d.line(150+i*W3*5/11,230,150+i*W3*5/11,230+H3*5,sw=1,stroke='#00000022'[0:7] if False else '#BBBBBB')
    F['banding']=d

    # --- dither
    dith=np.clip(np.floor((ramp+ (rng.random((H3,W3))-0.5)/11)*11)/11,0,1)
    d=D(1200,380,'dither'); d.text(600,26,'DITHERING: HIDING THE STEPS WITH NOISE',15)
    panel(d,150,70,quant,5,G); d.text(150+W3*5/2,70+H3*5+24,'QUANTIZED: BANDS',12)
    panel(d,150,240,dith,5,G); d.text(150+W3*5/2,240+H3*5+24,'ADD 1/2-LEVEL OF NOISE BEFORE ROUNDING: BANDS GONE',12)
    d.text(600,365,'SAME 12 LEVELS. THE ERROR IS STILL THERE - JUST SCATTERED WHERE YOUR EYE CANNOT ORGANIZE IT.',11)
    F['dither']=d

    # --- dither math 1D
    xs=np.linspace(0,1,120); q=np.floor(xs*7)/7; dt=np.clip(np.floor((xs+(rng.random(120)-0.5)/7)*7)/7,0,1)
    d=D(1200,380,'dithermath'); d.text(600,26,'WHY IT WORKS, IN ONE ROW OF PIXELS',15)
    frame(d,120,60,460,240,'THE RAMP, IDEAL',0,1); plot_arr(d,120,60,460,240,xs,0,1)
    frame(d,660,60,460,240,'QUANTIZED (LINE) VS DITHERED (DOTS)',0,1)
    plot_arr(d,660,60,460,240,q,0,1,stroke='#999')
    for i in range(0,120,3):
        px=660+460*i/119; py=60+240-(dt[i])*240; d.circle(px,py,2.5,BLUE,None)
    d.text(600,345,'THE DOTS LAND ON THE WRONG LEVELS HALF THE TIME - AND AVERAGE OUT TO THE RIGHT ANSWER.',11)
    F['dithermath']=d

    # --- white vs perlin 1d
    n2=240; wn=rng.random(n2); vn=value_noise(n2,24,11)
    d=D(1200,400,'whitevperlin'); d.text(600,26,'MAKING RANDOMNESS SMOOTH',15)
    frame(d,120,60,960,120,'WHITE NOISE: A NEW RANDOM NUMBER EVERY STEP',0,1); plot_arr(d,120,60,960,120,wn,0,1,sw=1)
    frame(d,120,220,960,120,'VALUE NOISE: RANDOM HEIGHTS, SMOOTHLY INTERPOLATED',0,1)
    plot_arr(d,120,220,960,120,vn,0,1)
    for i in range(n2//24+1): d.circle(120+960*min(i*24,n2-1)/239,220+120-vn[min(i*24,n2-1)]*120,3,PINK)
    F['whitevperlin']=d

    # --- octaves
    n3=240; o1=value_noise(n3,60,21); o2=value_noise(n3,30,22)/2; o3=value_noise(n3,15,23)/4; tot=(o1+o2+o3)/1.75
    d=D(1200,520,'octaves'); d.text(600,26,'FRACTAL NOISE: OCTAVES STACKED',15)
    for i,(arr,lab) in enumerate([(o1,'OCTAVE 1: FULL SIZE, FULL STRENGTH'),(o2,'OCTAVE 2: TWICE AS FINE, HALF AS STRONG'),(o3,'OCTAVE 3: FINER STILL, QUARTER STRENGTH')]):
        x=60+i*390; frame(d,x,60,340,140,lab,0,1); plot_arr(d,x,60,340,140,arr,0,1)
    d.arrow(600,215,600,245)
    frame(d,240,260,720,180,'THE SUM: BIG SHAPES WITH FINE DETAIL - SOMETHING LIKE A COASTLINE',0,1)
    plot_arr(d,240,260,720,180,tot,0,1)
    d.text(600,480,'EACH OCTAVE: DOUBLE THE FREQUENCY, HALF THE AMPLITUDE. KEEP GOING FOR MORE DETAIL.',11)
    F['octaves']=d

    # --- clouds 2d
    cl=fractal2d(90,140,5,9)
    d=D(1200,620,'clouds'); d.text(600,26,'THE SAME TRICK IN 2D',15)
    panel(d,180,60,cl,6,G); d.text(600,60+90*6+30,'FRACTAL NOISE, SUMMED OVER 5 OCTAVES. THIS IS THE RAW MATERIAL OF PROCEDURAL TEXTURE.',12)
    F['clouds']=d

    # --- textures gallery
    H4,W4=70,105; base2=fractal2d(H4,W4,5,13)
    yy4,xx4=np.mgrid[0:H4,0:W4]
    marble=0.5+0.5*np.sin((xx4/W4)*8*math.pi+6*base2)
    wood=0.5+0.5*np.sin(28*np.sqrt((yy4/H4-0.5)**2+(xx4/W4-0.5)**2)+8*base2)
    terr=np.full((H4,W4,3),0.0)
    def terrc(v):
        if v<0.38: return lerp_hex('#2B50C8','#4D8FEA',v/0.38)
        if v<0.55: return lerp_hex('#79C26B','#C9B98A',(v-0.38)/0.17)
        return lerp_hex('#9AA0A6','#FFFFFF',(v-0.55)/0.45)
    d=D(1200,410,'textures'); d.text(600,26,'ONE NOISE FUNCTION, MANY MATERIALS',15)
    panels=[('CLOUDS',base2,G),('MARBLE: SIN(X + NOISE)',marble,G),('WOOD: RINGS + NOISE',wood,G),('TERRAIN: HEIGHT + COLOR',base2,terrc)]
    for i,(lab,arr,cm) in enumerate(panels):
        x=45+i*290; panel(d,x,60,arr,3.6,cm); d.text(x+W4*3.6/2,60+H4*3.6+24,lab,11)
    d.text(600,392,'WARP IT, BAND IT, COLOR IT. KEN PERLIN GOT AN ACADEMY AWARD FOR THIS ALGORITHM.',11)
    F['textures']=d

    # --- grain
    H5,W5=60,90; flat=np.full((H5,W5),0.55); grainy=np.clip(flat+rng.normal(0,0.09,(H5,W5)),0,1)
    d=D(1200,370,'grain'); d.text(600,26,'FILM GRAIN: NOISE AS NOSTALGIA',15)
    panel(d,200,60,flat,4,G); d.text(200+W5*4/2,60+H5*4+22,'DIGITAL: SUSPICIOUSLY CLEAN',11)
    panel(d,640,60,grainy,4,G); d.text(640+W5*4/2,60+H5*4+22,'+ SYNTHETIC GRAIN: FEELS PHOTOGRAPHIC',11)
    d.text(600,352,'WE RETIRED FILM, THEN PAID COMPUTE TO IMITATE IT.',11)
    F['grain']=d

    # --- kernel gallery
    d=D(1200,440,'kernelgallery'); d.text(600,26,'SIX EFFECTS, SIX KERNELS, ONE OPERATION',15)
    gk5=[[1,2,1],[2,4,2],[1,2,1]]
    kers=[('BOX BLUR',[['1/9']*3]*3,LBLUE),('GAUSSIAN',[list(map(str,r)) for r in gk5],LCYAN),
          ('SHARPEN',[[0,-1,0],[-1,5,-1],[0,-1,0]],YELLOW),('SOBEL X',[[-1,0,1],[-2,0,2],[-1,0,1]],LPINK),
          ('EMBOSS',[[-2,-1,0],[-1,1,1],[0,1,2]],LGREEN),('IDENTITY',[[0,0,0],[0,1,0],[0,0,0]],GREY)]
    for i,(nm,k,f) in enumerate(kers):
        x=60+(i%3)*380; y=60+(i//3)*180
        for r in range(3):
            for c in range(3):
                v=k[r][c]; ff=f
                d.box(x+c*44,y+r*44,44,44,v,ff,12)
        d.text(x+66,y+150,nm,12)
    d.text(600,420,'EVERY ONE OF THESE RUNS THROUGH THE EXACT SAME SLIDE-MULTIPLY-ADD LOOP.',11)
    F['kernelgallery']=d

    # --- emboss demo
    ek=np.array([[-2,-1,0],[-1,1,1],[0,1,2]],float)
    p=np.pad(a,1,'edge'); emb=sum(ek[r,c]*p[r:r+a.shape[0],c:c+a.shape[1]] for r in range(3) for c in range(3))/4+0.5
    d=D(1200,340,'emboss'); d.text(600,26,'EMBOSS: FAKE RELIEF FROM A DIAGONAL DIFFERENCE',15)
    kgrid(d,120,70,[[-2,-1,0],[-1,1,1],[0,1,2]],fills=lambda v:BLUE if v>0 else (PINK if v<0 else WHITE))
    d.text(201,262,'SUMS TO 0: FLAT -> MID-GREY',11)
    panel(d,620,60,np.clip(emb,0,1),4,G); d.text(620+96*2,60+72*4+24,'LIT ON ONE SIDE, SHADOWED ON THE OTHER',11)
    F['emboss']=d

    # --- tiny program / interpreter
    d=D(1200,400,'tinyprogram'); d.text(600,26,'THE KERNEL IS A PROGRAM. CONVOLUTION IS ITS INTERPRETER.',15)
    cx,cy,r=600,220,95
    labs=['SLIDE TO\nNEXT PIXEL','MULTIPLY THE\nWINDOW BY THE KERNEL','ADD IT UP','WRITE THE\nOUTPUT PIXEL']
    pos=[(cx,cy-r-30),(cx+r+130,cy),(cx,cy+r+30),(cx-r-130,cy)]
    for i,(lx,ly) in enumerate(pos):
        d.box(lx-95,ly-32,190,64,labs[i],[LBLUE,YELLOW,LPINK,GREEN][i],12)
    d.arrow(cx+60,cy-r+6,cx+r+40,cy-40); d.arrow(cx+r+40,cy+40,cx+60,cy+r-6)
    d.arrow(cx-60,cy+r-6,cx-r-40,cy+40); d.arrow(cx-r-40,cy-40,cx-60,cy-r+6)
    d.text(cx,cy,'REPEAT ~2 MILLION\nTIMES PER IMAGE',12)
    F['tinyprogram']=d

    # --- effects table
    d=D(1200,420,'effectsame'); d.text(600,26,'THE WHOLE TOOLBOX IN ONE TABLE',15)
    rows=[['EFFECT','KERNEL SHAPE','SUM','WHAT IT DOES'],
          ['BLUR','ALL POSITIVE, EQUAL OR GAUSSIAN','1','AVERAGES EACH PIXEL WITH ITS NEIGHBORS'],
          ['SHARPEN','BIG CENTER, NEGATIVE RING','1','AMPLIFIES THE DIFFERENCE FROM NEIGHBORS'],
          ['EDGE DETECT','ONE SIDE +, OTHER SIDE -','0','MEASURES HOW FAST BRIGHTNESS CHANGES'],
          ['EMBOSS','DIAGONAL +/-','0','TURNS EDGES INTO FAKE LIGHT AND SHADOW'],
          ['NOISE','NO KERNEL - ADDED AFTER','-','BREAKS BANDS, BUILDS TEXTURE, FEELS ANALOG']]
    d.table(90,60,rows,[220,400,120,420],44,12)
    d.text(600,390,'DIFFERENT EFFECTS, ONE MACHINE: SLIDE, MULTIPLY, ADD, REPEAT.',12)
    F['effectsame']=d

    # --- op count
    d=D(1200,360,'opcount'); d.text(600,26,'THE SEPARABLE TRICK, IN MULTIPLICATIONS PER PIXEL',15)
    d.bars(150,80,420,180,[9,81,400],fill=[LBLUE,LBLUE,PINK],labels=['3x3','9x9','20x20'],size=12)
    d.bars(750,80,220,180,[6,18,40],vmax=400,fill=GREEN,labels=['3+3','9+9','20+20'],size=12)
    d.text(360,300,'A FULL 2D KERNEL',12); d.text(860,300,'THE SAME KERNEL, SEPARATED',12)
    d.text(600,340,'A 20x20 GAUSSIAN: 400 MULTIPLIES BECOME 40. SAME ANSWER, A TENTH OF THE WORK.',11)
    F['opcount']=d

    # --- gauss separable outer product
    g1=np.exp(-0.5*(np.arange(-4,5)/2.0)**2); g1/=g1.sum(); g2d=np.outer(g1,g1)
    d=D(1200,420,'gauss1d'); d.text(600,26,'WHAT "SEPARABLE" MEANS: G(X,Y) = G(X) x G(Y)',15)
    frame(d,120,70,380,200,'THE 1D GAUSSIAN, G(X)',0,0.22)
    plot_arr(d,120,70,380,200,g1,0,0.22)
    d.text(540,180,'OUTER\nPRODUCT',12); d.arrow(520,170,600,170)
    cell=26
    for r in range(9):
        for c in range(9): d.rect(640+c*cell,70+r*cell,cell,cell,lerp_hex('#FFFFFF',BLUE,g2d[r,c]/g2d.max()),stroke=None)
    d.rect(640,70,9*cell,9*cell,'none',BLACK,1)
    d.text(640+9*cell/2,70+9*cell+26,'THE 2D KERNEL: EVERY CELL = ROW VALUE x COLUMN VALUE',11)
    d.text(600,395,'SO THE 2D PASS CAN RUN AS TWO 1D PASSES - HORIZONTAL, THEN VERTICAL.',12)
    F['gauss1d']=d

    return F


def figs():
    F=figs_a(); F.update(figs_b()); return F

def figs_b():
    F={}
    sig=[1,3,5,2,8,4,6]; k=[1/3]*3
    d=D(1200,420,'slide1d'); d.text(600,26,'SLIDING A [1/3 1/3 1/3] KERNEL ALONG A ROW OF PIXELS',15)
    d.text(80,100,'INPUT',12,'end')
    for i,v in enumerate(sig): d.box(110+i*110,80,100,40,str(v),LBLUE,14)
    out=[sum(sig[j+i-1]*k[j] for j in range(3)) for i in range(1,6)]
    d.text(80,300,'OUTPUT',12,'end')
    for i,v in enumerate(out): d.box(220+i*110,280,100,40,'%.2f'%v,LGREEN,14)
    d.rect(110+110*2,72,320,56,'none','#c00',2)
    d.text(600,190,'(5 + 2 + 8) / 3 = 5.00',14,fill='#c00')
    d.arrow(490,130,490,274,sw=2,stroke='#c00')
    d.text(600,365,'EACH OUTPUT IS A WEIGHTED SUM OF A PIXEL AND ITS NEIGHBOURS. SLIDE ONE STEP AND REPEAT.',11)
    d.text(600,395,'SPIKES (8) GET SMOOTHED: 2, 8, 4 BECOME 4.67.',11)
    F['slide1d']=d
    d=D(1200,420,'edgepad'); d.text(600,26,'AT THE EDGE THE KERNEL HANGS OFF THE IMAGE. FOUR WAYS TO INVENT THE MISSING PIXEL',15)
    row=[3,6,9,4]
    modes=[('ZERO','0 3 6 9 4 0'),('CLAMP','3 3 6 9 4 4'),('WRAP','4 3 6 9 4 3'),('MIRROR','6 3 6 9 4 9')]
    for i,(m,t) in enumerate(modes):
        y=80+i*75; vals=t.split()
        d.text(150,y+20,m,13,'end')
        for k,v in enumerate(vals):
            ex=(k==0 or k==5)
            d.box(180+k*70,y,66,40,v,PINK if ex else LBLUE,14)
    d.text(900,200,'BLUE = REAL PIXELS\nPINK = INVENTED ONES',12)
    d.text(600,395,'CLAMP (REPEAT THE EDGE) IS THE USUAL DEFAULT FOR IMAGES.',11)
    F['edgepad']=d
    d=D(1200,380,'separable'); d.text(600,26,'A 2D GAUSSIAN = ONE HORIZONTAL PASS + ONE VERTICAL PASS',15)
    d.box(80,100,160,160,'2D KERNEL\n9 x 9 = 81 MULTIPLIES\nPER PIXEL',LPINK,12)
    d.text(330,180,'=',34)
    d.box(400,160,270,34,'1 x 9 (HORIZONTAL)',LBLUE,12); d.text(740,177,'THEN',12); d.box(790,100,34,160,'',LCYAN,12); d.text(900,180,'9 x 1\n(VERTICAL)',12)
    d.text(600,310,'9 + 9 = 18 MULTIPLIES PER PIXEL INSTEAD OF 81. FOR A 51 x 51 KERNEL IT IS 102 vs 2,601.',12)
    d.text(600,350,'ONLY WORKS BECAUSE THE GAUSSIAN FACTORS INTO ONE FUNCTION OF x TIMES ONE OF y.',11)
    F['separable']=d
    return F
