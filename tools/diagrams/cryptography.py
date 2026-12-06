from dg import *
from dg import _flow
import math, hashlib

def figs():
    F={}
    # caesar
    d=D(1200,300,'caesar'); d.text(600,26,'THE CAESAR CIPHER: SHIFT EVERY LETTER BY THE KEY',15)
    a1='ABCDEFGHIJKLMNOPQRSTUVWXYZ'; a2='DEFGHIJKLMNOPQRSTUVWXYZABC'
    for i in range(26):
        x=90+i*40
        d.rect(x,70,40,44,LBLUE,BLACK,1); d.text(x+20,92,a1[i],13)
        d.rect(x,150,40,44,YELLOW,BLACK,1); d.text(x+20,172,a2[i],13)
        if i%3==0: d.arrow(x+20,114,x+20,150,sw=1)
    d.text(600,240,'KEY = 3: A BECOMES D, B BECOMES E. DECODING IS SHIFTING BACK.',12)
    F['caesar']=d
    # brute force
    d=D(1200,320,'bruteforce25'); d.text(600,26,'ONLY 25 KEYS: TRY THEM ALL',15)
    rows=[['SHIFT','DECODED TEXT'],['1','MJQQT BTWQI'],['2','LIPPS ASVPH'],['3','HELLO WORLD <-- READABLE'],['4','Gdkkn Vnqkc'],['...','...']]
    d.table(240,70,rows,[180,540],44,13)
    d.text(600,305,'THE ROW THAT READS AS WORDS IS THE ANSWER. A COMPUTER CHECKS 25 KEYS IN NO TIME.',11)
    F['bruteforce25']=d
    # frequency analysis
    d=D(1200,340,'freq'); d.text(600,26,'FREQUENCY ANALYSIS: LETTERS ARE NOT EQUALLY COMMON',15)
    letters='ETAOINSHRDLU'; fr=[12.7,9.1,8.2,7.5,7.0,6.7,6.3,6.1,6.0,4.3,4.0,2.8]
    d.bars(120,70,800,190,fr,fill=LBLUE,labels=list(letters),size=11)
    d.text(600,300,'THE COMMONEST LETTER IN THE CIPHERTEXT IS PROBABLY E. THE CODEBREAKER STARTS THERE.',12)
    d.text(600,328,'DESCRIBED BY AL-KINDI IN THE 9TH CENTURY - AND IT BROKE EVERY SIMPLE CIPHER FOR A MILLENNIUM.',10)
    F['freq']=d
    # enigma flaw
    d=D(1200,300,'enigma'); d.text(600,26,'ENIGMA\'S FATAL FLAW: A LETTER NEVER BECOMES ITSELF',15)
    for i,(a,b,ok) in enumerate([('A','Q',True),('B','T',True),('C','C',False),('D','W',True)]):
        x=140+i*240
        d.box(x,80,90,54,a,LBLUE,14); d.arrow(x+90,107,x+130,107,sw=2); d.box(x+130,80,90,54,b,GREEN if ok else PINK,14)
        if not ok: d.text(x+175,165,'NEVER\nHAPPENS',10,'middle',fill='#CC3333')
    d.text(600,220,'GUESS A WORD IN THE MESSAGE, AND EVERY POSITION WHERE A LETTER WOULD MAP TO ITSELF IS RULED OUT.',11)
    d.text(600,252,'THE ROTORS CHANGED THE ALPHABET EVERY KEYSTROKE - BUT THE FLAW SHRANK THE SEARCH FOR THE BOMBES.',11)
    F['enigma']=d
    # kerckhoffs
    d=D(1200,280,'kerckhoffs'); d.text(600,26,'KERCKHOFFS\' PRINCIPLE: THE SECRET IS THE KEY, NOT THE MACHINE',15)
    d.box(120,90,300,100,'ALGORITHM\nPUBLISHED, PICKED APART\nBY EVERYONE',WHITE,12)
    d.box(780,90,300,100,'KEY\nTHE ONLY SECRET\n128 OR 256 BITS',YELLOW,12)
    d.text(600,240,'A SYSTEM THAT MUST HIDE ITS DESIGN IS ALREADY BROKEN - SOMEBODY WILL BUY ONE.',11)
    F['kerckhoffs']=d
    # xor
    d=D(1200,320,'xor'); d.text(600,26,'XOR: THE REVERSIBLE MIXER',15)
    rows=[['P','K','P XOR K'],['0','0','0'],['0','1','1'],['1','0','1'],['1','1','0']]
    d.table(140,70,rows,[140,140,180],40,13)
    d.text(700,110,'PLAINTEXT   1 0 1 1',12)
    d.text(700,150,'KEY       1 1 0 1',12)
    d.text(700,190,'CIPHERTEXT 0 1 1 0',12)
    d.text(660,258,'XOR KEY AGAIN -> BACK TO 1 0 1 1',11,fill='#22AA55')
    d.text(600,295,'(P XOR K) XOR K = P. THE SAME OPERATION LOCKS AND UNLOCKS.',11)
    F['xor']=d
    # one-time pad
    d=D(1200,300,'otp'); d.text(600,26,'THE ONE-TIME PAD: PERFECT SECRECY, IMPRACTICAL KEY',15)
    _flow(d,90,80,['PLAINTEXT\nANY LENGTH','XOR WITH A TRULY\nRANDOM KEY, AS LONG\nAS THE MESSAGE','CIPHERTEXT\nNO PATTERN AT ALL'],w=280,h=90,gap=60,size=11,fills=[LBLUE,YELLOW,GREEN])
    d.text(600,230,'SHANNON PROVED IT: WITH A RANDOM, NEVER-REUSED KEY, THE CIPHERTEXT CARRIES ZERO INFORMATION.',11)
    d.text(600,262,'THE CATCH: THE KEY IS AS LONG AS THE MESSAGE, AND YOU MUST DELIVER IT SECRETLY FIRST.',11)
    F['otp']=d
    # key reuse
    d=D(1200,300,'reuse'); d.text(600,26,'REUSE THE PAD AND THE MESSAGES UNZIP THEMSELVES',15)
    d.text(200,90,'C1 = P1 XOR K',13); d.text(200,130,'C2 = P2 XOR K',13)
    d.text(200,190,'C1 XOR C2 = P1 XOR P2',14,fill='#CC3333')
    d.text(200,230,'THE KEY CANCELS OUT.',12)
    d.box(700,70,380,160,'AN ATTACKER WITH P1 XOR P2\nCAN GUESS WORDS IN ONE\nMESSAGE AND WATCH THE OTHER\nAPPEAR - FREQUENCY ANALYSIS\nALL OVER AGAIN',PINK,12)
    d.text(600,285,'SOVIET "VENONA" TRAFFIC WAS READ FOR YEARS BECAUSE PADS WERE REUSED.',11)
    F['reuse']=d
    # aes block
    d=D(1200,340,'aesblock'); d.text(600,26,'AES: A BLOCK CIPHER WORKING ON 16 BYTES AT A TIME',15)
    d.text(200,90,'MESSAGE',11)
    for i in range(8): d.rect(120+i*80,110,80,40,LBLUE if i<2 else WHITE,BLACK,1)
    d.arrow(400,170,400,210,sw=2)
    for r in range(4):
        for c in range(4):
            d.rect(280+c*70,220+r*40,70,40,YELLOW,BLACK,1)
    d.text(620,300,'16 BYTES, ARRANGED AS A 4x4 GRID',12)
    d.text(600,395,'',1)
    F['aesblock']=d
    # aes rounds
    d=D(1200,300,'aesrounds'); d.text(600,26,'SCRAMBLING HAPPENS OVER ROUNDS OF SIMPLE STEPS',15)
    _flow(d,60,80,['SUBSTITUTE\nEACH BYTE','SHIFT\nROWS','MIX\nCOLUMNS','ADD ROUND\nKEY','REPEAT\n10-14 TIMES'],w=190,h=80,gap=26,size=11,fills=[LBLUE,YELLOW,LBLUE,YELLOW,GREEN])
    d.text(600,230,'EVERY STEP IS TRIVIAL. TEN ROUNDS LATER, NOTHING OF THE ORIGINAL PATTERN SURVIVES.',11)
    F['aesrounds']=d
    # ECB penguin
    d=D(1200,360,'ecb'); d.text(600,26,'ECB MODE: IDENTICAL BLOCKS GET IDENTICAL CIPHERTEXT',15)
    import numpy as np
    rng=np.random.default_rng(3)
    for side,x0 in [(0,140),(1,680)]:
        for r in range(6):
            for c in range(8):
                body = 2<=r<=4 and 2<=c<=5
                if side==0:
                    col=BLACK if body else WHITE
                else:
                    col=GREY if body else (lerp_hex('#FFFFFF','#CCCCCC',rng.uniform(0,1)) if not body else GREY)
                d.rect(x0+c*48,70+r*34,48,34,col,'#BBB',0.5)
        d.text(x0+192,300,'PLAIN' if side==0 else 'ECB-ENCRYPTED',11)
    d.text(600,340,'THE SHAPE SURVIVES ENCRYPTION. NEVER ENCRYPT STRUCTURED DATA BLOCK-BY-BLOCK.',11)
    F['ecb']=d
    # CBC
    d=D(1200,320,'cbc'); d.text(600,26,'CBC: EACH BLOCK DEPENDS ON THE ONE BEFORE',15)
    for i in range(3):
        x=120+i*340
        d.box(x,150,140,50,'P%d'%(i+1),LBLUE,13)
        d.text(x+160,180,'XOR',12)
        d.box(x+190,150,140,50,'ENC',YELLOW,13)
        d.text(x+260,230,'C%d'%(i+1),13)
        if i<2: d.arrow(x+330,205,x+340+95,140,sw=1.5)
    d.box(60,90,120,44,'IV',GREEN,12); d.arrow(120,134,215,150,sw=1.5)
    d.text(600,285,'CHANGE ONE BLOCK AND EVERY LATER BLOCK CHANGES. BUT CBC STILL NEEDS A SEPARATE INTEGRITY CHECK.',11)
    F['cbc']=d
    # CTR
    d=D(1200,300,'ctr'); d.text(600,26,'COUNTER MODE: THE CIPHER BECOMES A KEYSTREAM',15)
    for i in range(3):
        x=150+i*320
        d.box(x,70,160,46,'NONCE + %d'%i,YELLOW,11)
        d.arrow(x+80,116,x+80,140,sw=1.5)
        d.box(x,140,160,46,'ENC',LBLUE,12)
        d.arrow(x+80,186,x+80,210,sw=1.5)
        d.text(x+80,232,'XOR P%d -> C%d'%(i+1,i+1),12)
    d.text(600,275,'ENCRYPT THE COUNTER, XOR WITH THE MESSAGE. PARALLEL, RANDOM-ACCESS, AND NEVER REUSES A BLOCK.',11)
    F['ctr']=d
    # tamper
    d=D(1200,300,'tamper'); d.text(600,26,'ENCRYPTION HIDES A MESSAGE - IT DOESN\'T PROTECT IT',15)
    d.box(120,80,300,70,'CIPHERTEXT\nSENT',LBLUE,12)
    d.arrow(420,115,650,115,sw=2)
    d.text(535,100,'ATTACKER FLIPS\nKNOWN BITS',10,'middle',fill='#CC3333')
    d.box(680,80,300,70,'DECRYPTS TO A\nDIFFERENT MESSAGE',PINK,12)
    d.text(600,200,'MODERN MODES (AES-GCM, CHACHA20-POLY1305) ATTACH AN AUTHENTICATION TAG.',12)
    d.text(600,240,'CHANGE ONE BIT AND THE TAG FAILS - THE MESSAGE IS REJECTED, NOT MISREAD.',11)
    F['tamper']=d
    # key problem
    d=D(1200,300,'keyproblem'); d.text(600,26,'THE KEY PROBLEM: STRANGERS ON AN OPEN LINE',15)
    d.box(100,90,180,70,'YOU',LBLUE,13); d.box(920,90,180,70,'YOUR BANK',GREEN,13)
    d.arrow(280,125,920,125,sw=2)
    d.box(500,70,200,60,'EVE\nREADS EVERYTHING',PINK,12)
    d.text(600,190,'HOW DO YOU AGREE ON A SECRET KEY WHEN EVERY MESSAGE IS READ?',13)
    d.text(600,240,'FOR THOUSANDS OF YEARS THE ANSWER WAS: YOU CAN\'T. MEET IN PERSON FIRST.',11)
    F['keyproblem']=d
    # padlock
    d=D(1200,320,'padlock'); d.text(600,26,'THE PADLOCK MODEL OF PUBLIC-KEY CRYPTO',15)
    steps=['I MAIL OPEN\nPADLOCKS TO EVERYONE','YOU SNAP ONE ON\nYOUR MESSAGE','ONLY I HAVE THE KEY\nTHAT OPENS IT']
    _flow(d,90,80,steps,w=280,h=90,gap=70,size=12,fills=[YELLOW,LBLUE,GREEN])
    d.text(600,230,'LOCKING IS PUBLIC. UNLOCKING IS PRIVATE.',13)
    d.text(600,268,'THE LOCK KEY AND THE UNLOCK KEY ARE DIFFERENT - THAT\'S THE WHOLE BREAKTHROUGH.',11)
    F['padlock']=d
    # paint DH
    d=D(1200,400,'paint'); d.text(600,26,'DIFFIE-HELLMAN, WITH PAINT',15)
    d.box(80,60,440,50,'AGREED IN PUBLIC: YELLOW PAINT',WHITE,12)
    d.box(80,140,180,60,'ALICE\'S SECRET:\nRED',PINK,11); d.box(940,140,180,60,'BOB\'S SECRET:\nBLUE',LBLUE,11)
    d.arrow(300,110,250,140,sw=1.5); d.arrow(900,110,950,140,sw=1.5)
    d.box(80,240,180,60,'RED + YELLOW\n-> SEND',YELLOW,11); d.box(940,240,180,60,'BLUE + YELLOW\n-> SEND',YELLOW,11)
    d.arrow(260,270,940,270,sw=2); d.arrow(940,300,260,300,sw=2)
    d.box(420,140,360,60,'EVE SEES: YELLOW, RED+YELLOW, BLUE+YELLOW\nCAN\'T UNMIX THE PAINT',WHITE,11)
    d.box(300,330,600,50,'BOTH END WITH: RED + BLUE + YELLOW - THE SHARED SECRET',GREEN,12)
    F['paint']=d
    # discrete log
    d=D(1200,300,'discretelog'); d.text(600,26,'THE ONE-WAY DOOR: MODULAR EXPONENTIATION',15)
    d.box(100,90,420,80,'EASY: COMPUTE  g^a mod p\nMICROSECONDS, EVEN FOR HUGE NUMBERS',GREEN,12)
    d.box(680,90,420,80,'HARD: GIVEN g^a mod p, FIND a\nTHE DISCRETE LOGARITHM PROBLEM',PINK,12)
    d.text(600,220,'FOR A 300-DIGIT PRIME, ALL THE COMPUTERS ON EARTH WOULD NEED LONGER THAN THE AGE OF THE UNIVERSE.',11)
    d.text(600,255,'ELLIPTIC CURVES RUN THE SAME TRICK WITH FAR SMALLER NUMBERS.',11)
    F['discretelog']=d
    # rsa factoring
    d=D(1200,300,'rsafactor'); d.text(600,26,'RSA\'S TRAPDOOR: FACTORING IS HARD',15)
    d.box(100,80,440,70,'EASY: 130,907 x 130,927\n= 17,138,660,789',GREEN,13)
    d.box(680,80,440,70,'HARD: 17,138,660,789\n= ? x ?',PINK,13)
    d.text(600,200,'A POCKET CALCULATOR MULTIPLIES INSTANTLY. FACTORING A 600-DIGIT PRODUCT IS BEYOND EVERYTHING WE OWN.',11)
    d.text(600,240,'PUBLIC KEY: THE PRODUCT. PRIVATE KEY: THE PRIMES.',12)
    F['rsafactor']=d
    # hybrid
    d=D(1200,300,'hybrid'); d.text(600,26,'IN PRACTICE: PUBLIC KEYS CARRY THE SYMMETRIC KEY',15)
    _flow(d,70,80,['RSA / DH\nEXCHANGE (SLOW,\nONCE)','A SHARED AES\nSESSION KEY','AES-GCM FOR\nEVERYTHING ELSE\n(FAST)'],w=300,h=90,gap=50,size=11,fills=[YELLOW,LBLUE,GREEN])
    d.text(600,230,'RSA IS TOO SLOW AND TOO SMALL TO ENCRYPT YOUR DATA - SO IT ONLY EVER PROTECTS A KEY.',11)
    F['hybrid']=d
    # hash avalanche (computed)
    h1=hashlib.sha256(b'hello').digest(); h2=hashlib.sha256(b'hellp').digest()
    d=D(1200,340,'hashprops'); d.text(600,26,'THE AVALANCHE EFFECT: ONE LETTER CHANGES HALF THE BITS',15)
    d.text(120,70,'SHA-256("hello")',11)
    d.text(120,190,'SHA-256("hellp")',11)
    flips=0
    for i in range(32):
        b1,b2=h1[i],h2[i]
        for bit in range(8):
            x=120+(i*8+bit)*13
            v1=(b1>>(7-bit))&1; v2=(b2>>(7-bit))&1
            flips+=(v1!=v2)
            d.rect(x,85,13,26,BLACK if v1 else WHITE,'#999',0.5)
            d.rect(x,205,13,26,BLACK if v2 else WHITE,'#999',0.5)
            if v1!=v2: d.rect(x,122,13,8,'#CC3333',None,0); d.rect(x,242,13,8,'#CC3333',None,0)
    d.text(600,290,'%d OF 256 BITS FLIPPED (~%d%%). NO PATTERN. NO WAY BACK.'%(flips,round(100*flips/256)),12)
    F['hashprops']=d
    # signature
    d=D(1200,320,'signverify'); d.text(600,26,'DIGITAL SIGNATURES: THE PADLOCK, REVERSED',15)
    _flow(d,60,70,['HASH THE\nDOCUMENT','ENCRYPT THE HASH\nWITH THE PRIVATE KEY\n= THE SIGNATURE','ANYONE DECRYPTS WITH\nTHE PUBLIC KEY AND\nCOMPARES HASHES'],w=320,h=90,gap=40,size=11,fills=[LBLUE,YELLOW,GREEN])
    d.text(600,210,'ONLY THE KEY OWNER COULD HAVE SIGNED. ANYONE CAN CHECK.',12)
    d.text(600,250,'EVERY APP UPDATE ON YOUR PHONE IS SIGNED THIS WAY - FAKE UPDATES FAIL THE CHECK.',11)
    d.text(600,285,'ENCRYPTION: ANYONE LOCKS, ONE OPENS. SIGNING: ONE SIGNS, ANYONE VERIFIES.',11)
    F['signverify']=d
    # certificate chain
    d=D(1200,320,'cert'); d.text(600,26,'CERTIFICATES: A CHAIN OF VOUCHING',15)
    d.box(120,80,260,80,'ROOT CA\nBUILT INTO YOUR\nBROWSER',YELLOW,11)
    d.box(470,80,260,80,'INTERMEDIATE CA\nSIGNED BY THE ROOT',LBLUE,11)
    d.box(820,80,300,80,'EXAMPLE.COM\'S CERT\nSIGNED BY THE\nINTERMEDIATE',GREEN,11)
    d.arrow(380,120,470,120,sw=2); d.arrow(730,120,820,120,sw=2)
    d.text(600,210,'EACH LINK SAYS: "I VOUCH FOR THE NEXT KEY."',12)
    d.text(600,250,'SWAP IN A FAKE KEY AND THE SIGNATURES DON\'T CHAIN - THE BROWSER REFUSES.',11)
    d.text(600,285,'THE WEAKNESS: EVERYTHING RESTS ON TRUSTING A SMALL NUMBER OF AUTHORITIES.',10)
    F['cert']=d
    # TLS handshake
    d=D(1200,380,'tls'); d.text(600,26,'TLS: EVERY TOOL IN THE CHAPTER, IN UNDER A SECOND',15)
    rows=[['STEP','WHAT HAPPENS'],
      ['1','BROWSER SAYS HELLO + METHODS IT SUPPORTS + A RANDOM NUMBER'],
      ['2','SERVER PICKS A METHOD, SENDS ITS CERTIFICATE + ITS OWN RANDOM'],
      ['3','BROWSER VERIFIES THE CERTIFICATE CHAIN'],
      ['4','ELLIPTIC-CURVE DIFFIE-HELLMAN AGREES A SHARED SECRET'],
      ['5','BOTH SIDES DERIVE SYMMETRIC SESSION KEYS'],
      ['6','EVERYTHING FROM HERE: AES-GCM OR CHACHA20-POLY1305']]
    d.table(100,60,rows,[100,860],42,12)
    F['tls']=d
    # forward secrecy
    d=D(1200,300,'forward'); d.text(600,26,'FORWARD SECRECY: YESTERDAY\'S KEY IS ALREADY GONE',15)
    for i in range(3):
        x=140+i*320
        d.box(x,80,220,60,'SESSION %d\nFRESH EPHEMERAL KEY'%(i+1),[LBLUE,YELLOW,GREEN][i],11)
        d.text(x+110,170,'KEY DELETED',10,fill='#CC3333')
    d.text(600,220,'AN ATTACKER WHO STEALS THE SERVER\'S LONG-TERM KEY TOMORROW STILL CAN\'T READ TODAY\'S TRAFFIC.',11)
    d.text(600,255,'THE DIFFIE-HELLMAN SECRETS ARE MADE FRESH EACH SESSION AND THROWN AWAY.',11)
    F['forward']=d
    # quantum
    d=D(1200,320,'quantum'); d.text(600,26,'THE QUANTUM QUESTION, AND "HARVEST NOW, DECRYPT LATER"',15)
    d.box(90,80,300,80,'SHOR\'S ALGORITHM (1994)\nA BIG QUANTUM COMPUTER\nFACTORS AND TAKES LOGS',PINK,11)
    d.box(700,80,400,80,'POST-QUANTUM CRYPTO\nNEW PUBLIC-KEY SCHEMES ON\nPROBLEMS QUANTUM WON\'T CRACK',GREEN,11)
    d.text(600,210,'THE MACHINE DOESN\'T EXIST YET. AES IS BARELY DENTED; RSA AND DIFFIE-HELLMAN FALL.',11)
    d.text(600,250,'BUT AN ATTACKER CAN RECORD ENCRYPTED TRAFFIC TODAY AND DECRYPT IT THE DAY ONE ARRIVES.',12)
    d.text(600,290,'SECRETS WITH A LONG SHELF LIFE ARE ALREADY AT RISK.',11)
    F['quantum']=d
    return F
