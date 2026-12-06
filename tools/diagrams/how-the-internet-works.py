from dg import *
from dg import _flow
import math, numpy as np

def router(d,x,y,label='R'):
    d.circle(x,y,34,LBLUE,BLACK,2); d.text(x,y,label,14)
def host(d,x,y,label):
    d.box(x-40,y-26,80,52,label,WHITE,13)

def figs_a():
    F={}
    # --- TTL countdown
    d=D(1200,320,'ttl'); d.text(600,26,'TIME TO LIVE: EVERY PACKET IS BORN WITH A DEATH SENTENCE',15)
    xs=[150,420,690,960]
    for i,x in enumerate(xs): router(d,x,150,'R%d'%(i+1))
    for i in range(3):
        d.arrow(xs[i]+34,150,xs[i+1]-34,150,sw=2)
        d.box((xs[i]+xs[i+1])/2-40,90,80,34,'TTL=%d'%(4-i-1),YELLOW,12)
    d.text(600,240,'EVERY ROUTER SUBTRACTS ONE. AT ZERO, THE PACKET IS DESTROYED.',12)
    d.text(600,270,'A FUSE AGAINST ROUTING LOOPS.',11)
    F['ttl']=d

    # --- loop without TTL
    d=D(1200,360,'loop'); d.text(600,26,'WITHOUT TTL: A MISDIRECTED PACKET CIRCLES FOREVER',15)
    cx,cy,r=420,180,110
    pos=[(cx+r*math.cos(a),cy+r*math.sin(a)) for a in [math.pi/2,math.pi/2+2*math.pi/3,math.pi/2+4*math.pi/3]]
    for i,(x,y) in enumerate(pos): router(d,x,y,'R%d'%(i+1))
    for i in range(3):
        x1,y1=pos[i]; x2,y2=pos[(i+1)%3]
        mx,my=(x1+x2)/2,(y1+y2)/2
        d.arrow(x1+(mx-x1)*0.3,y1+(my-y1)*0.3,x1+(mx-x1)*0.7,y1+(my-y1)*0.7,sw=2)
    d.text(cx,cy,'TTL\n3->2->1',11)
    d.text(800,140,'LOOPS HAPPEN: MISCONFIGURATION,',12,'start')
    d.text(800,168,'A BAD TABLE ENTRY, A FLAPPING LINK.',12,'start')
    d.text(800,220,'WITHOUT A FUSE THE PACKET MULTIPLIES',12,'start')
    d.text(800,248,'UNTIL THE NETWORK CHOKES.',12,'start')
    F['loop']=d

    # --- traceroute
    d=D(1200,400,'traceroute'); d.text(600,26,'TRACEROUTE: WEAPONIZED TTL',15)
    host(d,110,200,'YOU')
    for i in range(4): router(d,350+i*210,200,'R%d'%(i+1))
    for k in range(4):
        y=300-k*0  # probes listed below
    for i in range(4):
        x=350+i*210
        d.arrow(150,270+i*0,x-20,240) if False else None
    notes=[('TTL=1','R1: "DIED HERE"'),('TTL=2','R2: "DIED HERE"'),('TTL=3','R3: "DIED HERE"'),('TTL=4','R4: "DIED HERE"')]
    for i,(a,b) in enumerate(notes):
        y=280+i*28
        d.arrow(150,y-8,340+i*210,y-8,sw=1,stroke='#999')
        d.text(160,y+16,'%s -> %s'%(a,b),10,'start')
    d.text(600,395,'SEND TTL 1, 2, 3... AND EACH ROUTER TATTLES ON ITSELF.',11)
    F['traceroute']=d

    # --- hops
    d=D(1200,340,'hops'); d.text(600,26,'FIFTEEN TO TWENTY ROUTERS, EACH KNOWING ALMOST NOTHING',15)
    host(d,90,170,'YOU'); host(d,1110,170,'SERVER')
    prev=130
    for i in range(8):
        x=230+i*100
        router(d,x,170+(-1)**i*30,'')
        d.arrow(prev+ (40 if i==0 else 34),170+(-1)**(i-1)*30 if i>0 else 170,x-34,170+(-1)**i*30,sw=1.5)
        prev=x
    d.arrow(prev+34,170+(-1)**7*30,1070,170,sw=1.5)
    d.text(600,280,'NO ROUTER KNOWS YOUR MESSAGE, YOUR APP, OR WHERE THE PACKET STARTED.',12)
    d.text(600,310,'ONLY: "WHICH WAY IS ROUGHLY TOWARDS THIS ADDRESS?"',12)
    F['hops']=d

    # --- packet switching
    d=D(1200,380,'packetswitch'); d.text(600,26,'NO CONNECTION. NO RESERVED PATH. JUST PACKETS.',15)
    host(d,90,190,'YOU'); host(d,1110,190,'SERVER')
    router(d,400,100,''); router(d,400,280,''); router(d,700,100,''); router(d,700,280,'')
    d.arrow(130,170,366,110,sw=2); d.arrow(130,210,366,270,sw=2); d.arrow(130,190,366,190,sw=0) 
    d.path('M 130 190 L 366 110',arrow=True,sw=2,stroke='#C33')
    d.path('M 130 190 L 366 280',arrow=True,sw=2,stroke='#36C')
    d.path('M 434 110 L 666 110 L 666 190',arrow=True,sw=2,stroke='#C33')
    d.path('M 434 280 L 666 280 L 666 190',arrow=True,sw=2,stroke='#36C')
    d.path('M 130 200 L 400 200 L 700 200 L 734 200',arrow=True,sw=2,stroke='#3B3')
    d.path('M 734 110 L 1070 180',arrow=True,sw=2,stroke='#C33')
    d.path('M 734 280 L 1070 200',arrow=True,sw=2,stroke='#36C')
    d.path('M 734 200 L 1070 190',arrow=True,sw=2,stroke='#3B3')
    d.text(240,130,'PACKET 1',10,fill='#C33'); d.text(240,300,'PACKET 2',10,fill='#36C'); d.text(240,215,'PACKET 3',10,fill='#3B3')
    d.text(600,350,'EACH PACKET ROUTED ON ITS OWN MERITS. DIFFERENT PATHS, ANY ORDER, MAYBE NEVER.',11)
    F['packetswitch']=d

    # --- stateless
    d=D(1200,300,'stateless'); d.text(600,26,'THE MIDDLE IS DUMB, FAST, AND STATELESS',15)
    d.box(450,80,300,120,'A ROUTER\n\nNO MEMORY OF\nYOUR CONVERSATION',LBLUE,13)
    for i in range(4):
        d.arrow(120+i*60,140+i*8,430,140+i*3,sw=1.5)
        d.arrow(770,140+i*3,1000-i*40,150-i*8,sw=1.5)
    d.text(600,250,'PACKETS IN, PACKETS OUT. NOTHING WRITTEN DOWN.',12)
    d.text(600,275,'THAT\'S WHY IT SCALES: ANYONE CAN JOIN THE MIDDLE.',11)
    F['stateless']=d

    # --- end to end
    d=D(1200,320,'endtoend'); d.text(600,26,'THE END-TO-END PRINCIPLE',15)
    d.box(80,90,240,120,'YOUR MACHINE\n(TCP)\n\nRETRANSMITS,\nREORDERS',GREEN,12)
    d.box(880,90,240,120,'THE SERVER\n(TCP)\n\nRETRANSMITS,\nREORDERS',GREEN,12)
    d.raw('<ellipse cx="600" cy="150" rx="150" ry="80" fill="%s" stroke="#000"/>'%GREY)
    d.text(600,150,'THE NETWORK:\nJUST FORWARDS',12)
    d.arrow(320,150,450,150,sw=2); d.arrow(880,150,750,150,sw=2)
    d.text(600,270,'ALL THE INTELLIGENCE LIVES AT THE EDGES.',12)
    d.text(600,298,'THE POSTAL SERVICE, NOT THE TELEPHONE NETWORK.',11)
    F['endtoend']=d

    # --- out of order
    d=D(1200,340,'outoforder'); d.text(600,26,'SCRAMBLED ARRIVAL, FIXED AT THE EDGE',15)
    for i,(arr,lab) in enumerate([([1,2,3],'SENT'),([2,3,1],'ARRIVED'),([1,2,3],'TCP REORDERS')]):
        y=80+i*90
        d.cells(400,y,arr,64,56,[LBLUE,YELLOW,GREEN][i],18)
        d.text(360,y+28,lab,12,'end')
    d.text(600,320,'SEQUENCE NUMBERS LET THE ENDPOINT PUT THE MESSAGE BACK TOGETHER.',11)
    F['outoforder']=d

    # --- dns tree
    d=D(1200,440,'dnstree'); d.text(600,26,'DNS: WALKING THE HIERARCHY',15)
    d.box(480,60,240,54,'ROOT SERVER\n"WHO HANDLES .com?"',LBLUE,11)
    d.box(480,160,240,54,'.COM SERVER\n"WHO HANDLES\nmakingsoftware.com?"',YELLOW,11)
    d.box(480,270,240,54,'MAKINGSOFTWARE.COM SERVER\n"WHAT\'S THE IP?"',LPINK,11)
    d.box(480,360,240,50,'185.199.108.153',GREEN,13)
    for y in [114,214,324]: d.arrow(600,y+12,600,y+34)
    d.text(850,140,'EACH LEVEL ONLY KNOWS',12,'start')
    d.text(850,168,'THE LEVEL BELOW IT.',12,'start')
    d.text(850,230,'THREE QUESTIONS,',12,'start')
    d.text(850,258,'FROM ANY NAME TO AN ADDRESS.',12,'start')
    F['dnstree']=d

    # --- dns sequence
    d=D(1200,380,'dnsresolve'); d.text(600,26,'THE RESOLVER\'S CONVERSATION',15)
    d.text(150,70,'YOUR LAPTOP',11); d.text(500,70,'RESOLVER',11); d.text(850,70,'ROOT / .COM / NAME SERVER',11)
    for x in [150,500,850]: d.line(x,85,x,340,sw=2)
    msgs=[(150,500,'makingsoftware.com?'),(500,850,'who handles .com?'),(850,500,'the .com server'),(500,850,'who handles makingsoftware.com?'),(850,500,'the name server'),(500,850,'the IP?'),(850,500,'185.199.108.153'),(500,150,'185.199.108.153')]
    for i,(a,b,t) in enumerate(msgs):
        y=110+i*28
        d.arrow(a,y,b,y,sw=1.5); d.text((a+b)/2,y-6,t,9)
    F['dnsresolve']=d

    # --- dns caching
    d=D(1200,320,'dnscache'); d.text(600,26,'WHY THE ROOT SERVERS SURVIVE: EVERYBODY CACHES',15)
    layers=[('YOUR LAPTOP','REMEMBERS RECENT ANSWERS',GREEN),('YOUR ROUTER','REMEMBERS TOO',YELLOW),('YOUR ISP','REMEMBERS FOR THOUSANDS OF CUSTOMERS',LBLUE),('THE ROOT SERVERS','ONLY ASKED WHEN EVERYONE FORGOT',LPINK)]
    for i,(a,b,f) in enumerate(layers):
        d.box(150+i*80,60+i*70,900-i*160,56,a+':  '+b,f,12)
    d.text(600,360,'ONE OF THE LARGEST DISTRIBUTED DATABASES ON EARTH, HELD UP BY SHORT-TERM MEMORY.',10)
    F['dnscache']=d

    # --- bgp
    d=D(1200,400,'bgp'); d.text(600,26,'BGP: NETWORKS SHOUTING WHAT THEY CAN REACH',15)
    asn=[(200,120,'ISP A'),(500,80,'ISP B'),(850,120,'UNIVERSITY'),(300,280,'CLOUD CO'),(750,280,'ISP C')]
    for x,y,nm in asn:
        d.circle(x,y,44,WHITE,BLACK,2); d.text(x,y,nm,11)
    links=[(0,1),(1,2),(0,3),(3,4),(1,4),(2,4)]
    for a,b in links:
        d.line(asn[a][0],asn[a][1],asn[b][0],asn[b][1],sw=2)
    d.text(600,370,'EACH ONE ANNOUNCES: "I CAN REACH THESE ADDRESS RANGES." AND EVERYONE BELIEVES THEM.',11)
    F['bgp']=d

    # --- bgp hijack
    d=D(1200,380,'bgphijack'); d.text(600,26,'WHEN SOMEONE ANNOUNCES THE WRONG THING',15)
    router(d,250,150,'YOU'); router(d,600,150,'REAL\nDEST'); router(d,600,300,'WRONG\nANNOUNCER')
    d.arrow(284,150,566,150,sw=3,stroke='#3B3')
    d.text(420,130,'INTENDED PATH',10,fill='#3B3')
    d.arrow(284,165,570,290,sw=3,stroke='#C33')
    d.text(420,230,'TRAFFIC AFTER A FALSE "I CAN REACH THAT"',10,fill='#C33')
    d.text(600,360,'ACCIDENT OR ATTACK - IT HAPPENS SEVERAL TIMES A YEAR. WE SIMPLY LIVE LIKE THIS.',11)
    F['bgphijack']=d

    # --- cables map (schematic)
    d=D(1200,440,'cables'); d.text(600,26,'~600 SUBMARINE CABLES CARRY ESSENTIALLY ALL INTERCONTINENTAL TRAFFIC',15)
    d.rect(60,60,1080,320,'#B3EAFF',BLACK,1)
    # schematic continents
    d.poly([(140,120),(300,100),(330,180),(280,240),(200,250),(150,200)],fill='#EAFBF4')  # americas-ish
    d.poly([(180,260),(280,260),(260,360),(200,350)],fill='#EAFBF4')
    d.poly([(520,110),(700,100),(760,160),(700,200),(560,190)],fill='#EAFBF4')  # eurasia-ish
    d.poly([(560,210),(680,210),(660,330),(580,320)],fill='#EAFBF4')  # africa-ish
    d.poly([(850,280),(1000,280),(1010,340),(880,350)],fill='#EAFBF4')  # australia-ish
    d.text(235,180,'AMERICAS',11); d.text(640,145,'EURASIA',11); d.text(615,270,'AFRICA',11); d.text(925,315,'AUSTRALIA',11)
    for (x1,y1,x2,y2) in [(300,170,560,140),(280,300,600,300),(700,180,900,300),(330,160,700,120),(660,320,880,320)]:
        d.path('M %d %d Q %d %d %d %d'%(x1,y1,(x1+x2)//2,min(y1,y2)-40,x2,y2),stroke='#2244CC',sw=2)
    d.text(600,415,'THE "CLOUD" IS A SHED FULL OF COMPUTERS AT THE END OF A WET ROPE.',12)
    F['cables']=d

    # --- cable anatomy
    d=D(1200,340,'cableanatomy'); d.text(600,26,'THINNER THAN A GARDEN HOSE, PULSING WITH LASER LIGHT',15)
    d.circle(300,170,90,'#C9A227',BLACK,2); d.circle(300,170,66,GREY,BLACK,1.5); d.circle(300,170,30,WHITE,BLACK,1)
    d.text(300,170,'GLASS\nFIBERS',10)
    d.text(300,290,'CROSS-SECTION: COPPER FOR POWER, STEEL FOR ARMOR,',11)
    d.text(300,315,'A HAIR OF GLASS FOR THE LIGHT.',11)
    d.text(700,120,'LAID ON THE SEABED.',13,'start')
    d.text(700,160,'OCCASIONALLY BITTEN BY SHARKS.',13,'start')
    d.text(700,220,'(GOOGLE NOW ARMORS ITS CABLES',12,'start')
    d.text(700,246,'AGAINST THIS. YES, REALLY.)',12,'start')
    F['cableanatomy']=d

    # --- latency
    d=D(1200,300,'latency'); d.text(600,26,'THE WHOLE ROUND TRIP, BEFORE YOU NOTICE WAITING',15)
    segs=[('YOUR ROUTER',80),('ISP',100),('EXCHANGE',150),('UNDERSEA CABLE',340),('THE SERVER',130),('...AND BACK',220)]
    x=80
    for nm,w in segs:
        d.box(x,100,w,60,nm,[LBLUE,YELLOW,LPINK,LGREEN,ORANGE,GREY][segs.index((nm,w))],10); x+=w+4
    d.text(600,210,'A FEW TENS OF MILLISECONDS, CONTINENT TO CONTINENT AND BACK.',12)
    F['latency']=d

    # --- no center
    d=D(1200,380,'nocenter'); d.text(600,26,'A NETWORK WITH NO CENTER HAS NO CENTER TO BREAK',15)
    # star
    cx,cy=280,190
    d.circle(cx,cy,26,PINK,BLACK,2)
    for a in np.linspace(0,2*np.pi,7)[:-1]:
        x,y=cx+120*math.cos(a),cy+120*math.sin(a)
        d.circle(x,y,22,WHITE,BLACK,1.5); d.line(cx,cy,x,y,sw=1.5)
    d.text(cx,350,'ONE CENTER: ONE THING TO BREAK, OWN, OR CENSOR',11)
    # mesh
    pts=[(750+130*math.cos(a),190+110*math.sin(a)) for a in np.linspace(0,2*np.pi,7)[:-1]]
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            if (i+j)%2==0: d.line(pts[i][0],pts[i][1],pts[j][0],pts[j][1],sw=1,stroke='#999')
    for x,y in pts: d.circle(x,y,22,GREEN,BLACK,1.5)
    d.text(750,350,'NO CENTER: IT JUST ROUTES AROUND DAMAGE',11)
    F['nocenter']=d

    return F


def figs():
    F=figs_a(); F.update(figs_b()); return F

def figs_b():
    F={}
    d=D(1200,420,'encap'); d.text(600,26,'ENCAPSULATION: EACH LAYER WRAPS THE ONE ABOVE',15)
    cols=[('DATA',LGREEN,360,60),('TCP HEADER + DATA',LCYAN,440,60),('IP HEADER + TCP + DATA',LBLUE,520,60),('ETHERNET + IP + TCP + DATA + TRAILER',LPINK,640,60)]
    lab=['APPLICATION','TRANSPORT','NETWORK','DATA LINK']
    for i,(t,c,w,h) in enumerate(cols):
        y=80+i*80; d.box(300,y,w+ (0),h,t,c,12); d.text(280,y+h/2,lab[i],12,'end')
        if i<3: d.arrow(500,y+h+3,500,y+80-3,sw=1)
    d.text(600,400,'ON THE WAY IN, EACH LAYER PEELS OFF ITS OWN HEADER AND PASSES THE REST UP.',11)
    F['encap']=d
    d=D(1200,420,'ipbits'); d.text(600,26,'AN IPv4 ADDRESS IS 32 BITS, WRITTEN AS FOUR BYTES',15)
    ip=[196,21,4,7]
    for i,b in enumerate(ip):
        bits=format(b,'08b')
        for k,ch in enumerate(bits):
            x=130+i*260+k*28
            fill=LBLUE if i<2 else LPINK
            d.box(x,100,28,40,ch,fill,12)
        d.text(130+i*260+112,170,str(b),18)
    d.brace(130,130+2*260-32,90,'/16 NETWORK PREFIX: ROUTERS MATCH THESE 16 BITS',up=True)
    d.brace(130+2*260,130+4*260-32,200,'HOST PART: PICKED INSIDE THE LOCAL NETWORK')
    d.text(600,300,'196.21.4.7 / 16  ->  NETWORK 196.21.0.0  (65,536 ADDRESSES)',13)
    d.text(600,380,'A ROUTER ONLY COMPARES THE PREFIX, NOT THE WHOLE ADDRESS.',11)
    F['ipbits']=d
    d=D(1200,420,'arpseq'); d.text(600,26,'ARP: "WHO HAS THIS IP ADDRESS?"',15)
    d.box(120,60,180,50,'COMPUTER A',LBLUE,13); d.box(510,60,180,50,'COMPUTER B',WHITE,13); d.box(900,60,180,50,'ROUTER',LPINK,13)
    for x in (210,600,990): d.line(x,110,x,380,dash='4 4',stroke='#aaa')
    d.arrow(210,170,600,190,sw=2); d.arrow(210,170,990,200,sw=2)
    d.text(430,150,'BROADCAST: WHO HAS 196.21.0.1?',11)
    d.text(600,225,'(B IGNORES IT)',11)
    d.arrow(990,270,210,300,sw=2,stroke='#c00'); d.text(600,265,'REPLY: 196.21.0.1 IS AT MAC AA:BB:...',11)
    d.arrow(210,340,990,350,sw=2); d.text(600,325,'IP PACKET IN AN ETHERNET FRAME TO THE ROUTER MAC',11)
    d.text(600,405,'THE ANSWER IS CACHED, SO THE QUESTION IS ASKED ONCE PER NEIGHBOUR, NOT PER PACKET.',11)
    F['arpseq']=d
    d=D(1200,460,'ipheader'); d.text(600,26,'THE IPv4 HEADER, 32 BITS PER ROW',15)
    rows=[[('VERSION',4),('IHL',4),('TOS',8),('TOTAL LENGTH',16)],[('IDENTIFICATION',16),('FLAGS',3),('FRAGMENT OFFSET',13)],[('TTL',8),('PROTOCOL',8),('HEADER CHECKSUM',16)],[('SOURCE ADDRESS',32)],[('DESTINATION ADDRESS',32)]]
    colors=[LBLUE,LCYAN,LPINK,YELLOW,LGREEN]
    for r,row in enumerate(rows):
        x=140
        for (n,b) in row:
            w=b*28.75; d.box(x,70+r*60,w,50,n+'\n'+str(b),colors[r],11); x+=w
    for i in (0,8,16,24,31): d.text(140+i*28.75+(14 if i==31 else 0),55,str(i),10)
    d.text(600,400,'20 BYTES MINIMUM. TTL IS THE ONE ROUTERS CHANGE AT EVERY HOP.',12)
    d.text(600,430,'THE CHECKSUM COVERS ONLY THE HEADER, SO IT MUST BE RECOMPUTED ON EVERY HOP.',11)
    F['ipheader']=d
    d=D(1200,420,'frag'); d.text(600,26,'FRAGMENTATION: A BIG PACKET MEETS A SMALL LINK',15)
    d.box(80,100,360,60,'1 PACKET: 3000 BYTES PAYLOAD',LBLUE,13)
    d.text(260,180,'LINK A: MTU 4000',11)
    d.arrow(450,130,540,130,sw=2); d.text(495,100,'LINK B\nMTU 1500',11)
    for i,(t,w) in enumerate([('FRAGMENT 1\n1480 B  offset 0',200),('FRAGMENT 2\n1480 B  offset 1480',200),('FRAGMENT 3\n40 B  offset 2960',100)]):
        d.box(560+i*210,90,w,80,t,[LPINK,LCYAN,LGREEN][i],10)
    d.text(840,205,'EACH FRAGMENT GETS ITS OWN IP HEADER. SAME IDENTIFICATION VALUE.',11)
    d.text(600,260,'THE DESTINATION REASSEMBLES BY IDENTIFICATION + OFFSET. LOSE ONE FRAGMENT AND THE WHOLE PACKET IS LOST.',11)
    d.text(600,330,'ETHERNET LINKS TYPICALLY ALLOW 1500 BYTES. MODERN HOSTS PROBE THE PATH MTU INSTEAD OF FRAGMENTING.',11)
    F['frag']=d
    d=D(1200,420,'fwdtable'); d.text(600,26,'A FORWARDING TABLE: LONGEST PREFIX WINS',15)
    rows=[['PREFIX','NEXT HOP','LINK'],['196.21.0.0/16','10.0.0.2','PORT 1'],['196.21.4.0/24','10.0.0.3','PORT 2'],['41.0.0.0/8','10.0.0.4','PORT 3'],['0.0.0.0/0 (DEFAULT)','10.0.0.9','PORT 4']]
    d.table(100,70,rows,[260,160,140],46,12,fills=lambda r,c:(YELLOW if r==2 else WHITE))
    d.text(900,150,'PACKET TO 196.21.4.7',14); d.text(900,190,'MATCHES /16 AND /24.\n/24 IS MORE SPECIFIC: PORT 2.',12)
    d.text(600,370,'THE DEFAULT ROUTE CATCHES EVERYTHING ELSE: "NOT MINE, SEND IT TOWARD THE REST OF THE INTERNET."',11)
    F['fwdtable']=d
    d=D(1200,380,'v4v6'); d.text(600,26,'IPv4 vs IPv6: HOW MANY ADDRESSES',15)
    d.box(120,80,300,70,'IPv4: 32 BITS\n~4.3 BILLION',LPINK,14)
    d.box(120,200,960,70,'IPv6: 128 BITS  ~3.4 x 10^38',LCYAN,14)
    d.text(600,310,'IPv6 NEEDS NO TRICKS LIKE NAT TO GIVE EVERY DEVICE ITS OWN ADDRESS.',12)
    d.text(600,350,'(BAR LENGTHS NOT TO SCALE: TO SCALE, IPv4 WOULD BE LESS THAN A PIXEL.)',11)
    F['v4v6']=d
    return F
