"""Pixel art disegnata a mano: ogni lettera e' un pixel."""
from PIL import Image
import random, math, os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img')
PAL={'S':'#ffe6d0','x':'#213055','y':'#665560','r':'#a96c47','R':'#70442c','q':'#86644f','z':'#705c69','E':'#f5e9df','T':'#bd4660','u':'#d0607f',
'o':'#3a2430','h':'#43302a','H':'#6b4c3e','s':'#f8d3b4','d':'#e3ab8b','j':'#2b2027','J':'#51404a','p':'#f3ab9d','k':'#8d5638',
'B':'#43302a','e':'#2b1b22','w':'#ffffff','m':'#b8505a','n':'#2c3f6b','N':'#41598c','W':'#fffaf0','t':'#9c2f48',
'g':'#e0a93b','F':'#fffaf0','f':'#5f9160','K':'#2b1b22','c':'#bfe3ee','C':'#ffffff','D':'#e6d5cb','P':'#ef8fa6',
'G':'#4c7a50','V':'#fbf1ee','v':'#e3cfd3'}
GIORGIO='''
.......ooooooo......
.....oohHqqHhhoo....
....ohHqqHHqHhhho...
...ohhHHhhHqHHhhho..
...ohhhhsshhhhhhho..
..oohsSSSSssshhhoo..
..ohsSSSSsssssssho..
..ohssssssssssssho..
.oshssBBssssBBsshso.
.odssswesssswesssdo.
..ossseesssseessso..
..okppsssddsssppko..
..okssskrkkrksssko..
..okkdskwwwwksdkko..
...okrkkkmmkkrkko...
....ooRkrkkrkRoo....
.....ooWWddWWoo.....
...oonNWWtTWWNnoo...
..onNnNxWttWxNnnno..
..onnonNWttWNFonxo..
..onnonnWggWnfonxo..
..onnonnNtTNnnonxo..
..onnonnnNNnnxonxo..
..onnonxxgnnxxonxo..
..oWWonnnxnnnxoWWo..
..ossonnnxnnnxosdo..
...ooonnnxnnnxooo...
.....oNnxooNnxo.....
.....oNnxooNnxo.....
.....oNnxooNnxo.....
.....oNnxooNnxo.....
.....oNnxooNnxo.....
.....oNnxooNnxo.....
....oKyKKooKyKKo....
....oooooooooooo....
'''
MARTINA='''
.........oooooooo.........
.......oojJzzJJjjoo.......
......ojjJzzzJJJJjjo......
.....ojjJJjsSsjjJzjjo.....
.....ojjJsSSsssjcCcjo.....
.....ojjjssssssjcCjjo.....
.....ojjsssssssssjjjo.....
.....ojjsJJssssJJsjjo.....
.....ojjswesssswesjjo.....
.....ojjseesssseesjjo.....
.....ojjppssddssppjjo.....
.....ojgsssmwwmsssgjo.....
.....ojjjsssmmsssjjjo.....
....ojzJjjsddddsjjJzjo....
....ojJjjoossssoojjJjo....
....ojjjosscCCcssojjjo....
....ojJjosWDssDWsojJjo....
.....ojjosWDWWDWsojjo.....
......oossoWDDWossoo......
.......ossfPFuufsso.......
.......osfPFufPFuso.......
......oWDsPFuPFPsDWo......
......oWWWfPuPFfWEDo......
'''
def parse(g): return [r for r in g.strip('\n').split('\n')]
def blit(im,rows,x,y):
    for j,r in enumerate(rows):
        for i,c in enumerate(r):
            if c!='.': put(im,x+i,y+j,PAL[c])
def put(im,x,y,c):
    if 0<=x<im.width and 0<=y<im.height: im.putpixel((x,y),tuple(int(c[k:k+2],16) for k in (1,3,5))+(255,))
def skirt():
    """Gonna: pieghe, lato destro in ombra e orlo di pizzo."""
    rows=[]
    for i in range(9):
        w=14+min(8,i+1); w-=w%2; b=''
        for k in range(w):
            u=(k-(w-1)/2)/w
            c='E' if u>.22 else 'W'
            for piega in (-.36,-.2,.06,.27):
                if abs(u-piega)*w<.5 and (i>1 or abs(piega)>.1): c='D'
            if k==w-1: c='D'
            if i==6 and k%4==1: c='D'
            if i==7: c='D' if k%2 else 'W'
            if i==8: c='W' if k%4 else 'D'
            b+=c
        rows.append(('o'+b+'o').center(26,'.'))
    rows.append(('o'*22).center(26,'.')); return rows
def couple(blink=False):
    im=Image.new('RGBA',(44,35))
    g=parse(GIORGIO); m=parse(MARTINA)+skirt()
    for r in g: assert len(r)==20,(len(r),r)
    for r in m: assert len(r)==26,(len(r),r)
    if blink:
        g[9]=g[9].replace('we','ss').replace('ew','ss'); g[10]=g[10].replace('ee','oo')
        m[8]=m[8].replace('we','ss'); m[9]=m[9].replace('ee','oo')
    mx,my=16,35-len(m); gy=35-len(g)
    # velo, dietro
    for j in range(4,len(m)-1):
        hw=9+min(4,j*0.16); 
        for x in range(int(mx+12.5-hw),int(mx+13.5+hw)+1):
            edge=x in(int(mx+12.5-hw),int(mx+13.5+hw))
            pizzo=x==int(mx+13.5+hw)-1 and j%3==0
            if x>mx+6: put(im,x,my+j,PAL['v' if edge or pizzo or (x%4==0 and j>12) else 'V'])
    blit(im,m,mx,my); blit(im,g,0,gy)
    return im
# --- momenti della giornata: moltiplica e aggiunge colore a tutto cio' che non e' cielo o luce
TEMI={
 'giorno':{'cielo':['#4d97d8','#5fa4dd','#74b1e3','#8bc0e8','#a5d0ee','#c3e1f1'],'veli':('#83b9e6','#b9dbf3')},
 'tramonto':{'cielo':['#5a5f9f','#8470a8','#b97fa6','#e88f86','#f7b06f','#fcd488'],'veli':('#a884b4','#ffc49a'),
   'fondo':((.94,.74,.74),(26,8,14)),'fronte':((.98,.83,.78),(14,4,8)),'noi':((1,.91,.84),(6,0,2))},
 'sera':{'cielo':['#0f1533','#151d42','#1d2853','#283664','#354674','#465883'],'veli':('#222e5a','#4a5c8c'),
   'fondo':((.30,.36,.56),(6,9,24)),'fronte':((.42,.45,.66),(6,8,20)),'noi':((.90,.81,.84),(10,4,2))},
}
def grada(im,tema,parte):
    """Applica la luce del momento a un livello gia' disegnato."""
    if parte not in TEMI[tema]: return im
    m,a=TEMI[tema][parte]; px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            q=px[x,y]
            if q[3]: px[x,y]=tuple(min(255,int(q[i]*m[i]+a[i])) for i in range(3))+(q[3],)
    return im
def luce(im,x,y,col,f):
    """Sfuma un pixel verso il colore di una luce (anche sul trasparente)."""
    if not(0<=x<im.width and 0<=y<im.height): return
    k=tuple(int(col[i:i+2],16) for i in(1,3,5)); p=im.getpixel((x,y))
    if p[3]==255: im.putpixel((x,y),tuple(int(p[i]+(k[i]-p[i])*f) for i in range(3))+(255,))
    else: im.putpixel((x,y),k+(max(p[3],int(255*f)),))
def dietro(w,h,phase=0,tema='giorno',seed=4):
    """Cielo, Etna nella foschia, costa siciliana, Stretto."""
    im=Image.new('RGBA',(w,h)); R=random.Random(seed); hor=h-46
    bands=TEMI[tema]['cielo']; veli=TEMI[tema]['veli']
    for y in range(h):
        t=min(.999,y/hor)*6; b=int(t)
        for x in range(w):
            put(im,x,y,bands[b+1] if b<5 and t-b>.82 and (x+y)%2==0 else bands[b])
    for x0,y0,l in [(4,24,9),(9,25,12),(w-30,13,14),(w-24,14,10),(w-16,31,8),(30,29,9)]:   # velature
        for k in range(l):
            if k%5!=3: put(im,x0+k,y0,veli[y0>20])
    if tema=='sera': notte(im,w,hor,phase)
    if tema=='tramonto':                  # sole che scende dietro la Sicilia
        sx,sy=w//2+19,hor-16
        for y in range(sy-13,sy+14):
            for x in range(sx-13,sx+14):
                q=(x-sx)**2+(y-sy)**2
                if q<=30: put(im,x,y,'#fffbe0' if q<=12 else '#fff0b8')
                elif q<=80: luce(im,x,y,'#ffe9a0',.45)
                elif q<=165 and (x+y)%2: luce(im,x,y,'#ffd890',.35)
    cielo=im; im=Image.new('RGBA',(w,h))
    # Etna estivo: cima scura di lava, pendii dolci, base sfumata nella foschia
    cx=w//2+3
    for x in range(w):
        d=x-cx; a=abs(d)
        t=hor-21+max(0,a-3)*(.50 if d<0 else .60)-.0035*a*a+(1 if a in(1,2) else 0)
        for y in range(max(0,int(t)),hor):
            q=y-(hor-21)                       # 0 in cima
            ombra=d>2+q*.25
            k=0 if q<5+(x*5%3) else 1 if q<10+(x*3%3) else 2
            c=(['#6d7796','#7c93b7','#94b1cf'] if ombra else ['#838ba7','#92a9c8','#a6c0da'])[k]
            cresta=math.sin(d*1.5/(1+(y-t)*.13))
            if cresta>.72 and y>t+1: c=['#5c6685','#6d84aa','#89a7c8'][k]
            elif cresta<-.8 and not ombra: c=['#969db5','#a4b8d2','#b4cbe1'][k]
            if d in(-5,-6,7) and 3<q<12 and (q+d)%4: c='#59617e'      # colate
            put(im,x,y,c)
    for x,y in [(cx-9,hor-13),(cx+12,hor-11),(cx-15,hor-10)]:          # crateri laterali
        put(im,x,y,'#5c6685'); put(im,x+1,y,'#6d7796'); put(im,x,y-1,'#a4b8d2')
    for x in range(cx-1,cx+2): put(im,x,hor-20,'#4e5470')
    for dx,dy,l in [(0,-22,2),(1,-23,3),(1,-24,5),(3,-25,6),(5,-26,9),(9,-27,10),(14,-28,9),(20,-29,6)]:   # pennacchio
        for k in range(l): put(im,cx+dx+k,hor+dy,'#f4f8fb' if k<l*.6 else '#d8e5f0')
    # costa siciliana: due file di colline, boschi e paesi
    for x in range(w):
        t=hor-7-int(1.8*math.sin(x*.11+.5)+1.3*math.sin(x*.29+2))
        t2=t-2-int(1.6*math.sin(x*.17+3))
        for y in range(t2,t): put(im,x,y,'#a3bfc8' if y==t2 else '#8fb0bd')
        for y in range(t,hor):
            c='#8aaa9c' if y==t else '#698d88' if y<hor-3 else '#587a7c'
            if t<y and (x*7+y*5)%11==0: c='#4f7474'
            if t<y and (x*5+y*3)%13==0: c='#7fa08c'
            if y==t+2 and x%17<5: c='#93aa8a'      # campi
            put(im,x,y,c)
    muri=['#f6e9d4','#f0cfae','#ffffff','#e8b99a','#f3dcb8']
    x=0
    while x<w:
        l=R.choice([2,2,3,4]); a=R.choice([1,1,2,2,3]); m=R.choice(muri); tetto=R.random()<.55
        for i in range(l):
            for j in range(a): put(im,x+i,hor-1-j,m if i<l-1 or l<3 else '#d3bfae')
            if tetto: put(im,x+i,hor-1-a,'#b8705a')
        if a>1 and l>2: put(im,x+1,hor-2,'#7f8fa0')
        x+=l+R.choice([0,0,1,1,2,4])
    for x0 in (int(w*.27),int(w*.73)):             # campanili
        for j in range(5): put(im,x0,hor-1-j,'#fdf3df')
        put(im,x0,hor-6,'#b8705a')
    for _ in range(9):                              # case sparse in collina
        x=R.randrange(w); put(im,x,hor-4-R.randrange(2),'#f6e9d4')
    # Stretto
    cols=['#4a92cb','#3f88c4','#347bb8','#2b6fac','#2464a0','#1e5791']
    for y in range(hor,h):
        for x in range(w):
            k=min(5,(y-hor)//4)
            if k<5 and (y-hor)%4==3 and (x+y)%2: k+=1
            put(im,x,y,'#9fcde9' if y==hor and x%7<5 else cols[k])
    for x in range(w):                              # riflesso dei paesi
        if R.random()<.35:
            for j in range(1,R.choice([2,3,4])):
                if (j+phase)%2: put(im,x,hor+j,'#86b4d8')
    for i in range(int(w*.85)):                     # onde: piccole lontano, larghe vicino
        x=R.randrange(w); y=R.randrange(hor+2,h-20); q=(y-hor)//6
        x+=(0,1,2,1)[(phase+i)%4]; l=2+q+R.choice([0,1])
        chiaro=i%4==0
        for k in range(l): put(im,x+k,y,'#cfe8f5' if chiaro else '#62a6d8')
        for k in range(1,l): put(im,x+k,y+1,'#1f5c98')
    grada(im,tema,'fondo'); L=random.Random(9)
    if tema=='tramonto':                  # scia del sole sull'acqua
        for y in range(hor,h-20):
            q=2+(y-hor)//4; n=y-hor
            for k in range(1 if n%3 else 2):
                l=2+(n*5+k*3)%(2+q//2); x0=w//2+19-q+(n*7+k*5+(0,1,2,1)[(phase+n)%4])%(2*q)
                for x in range(x0,x0+l): put(im,x,y,'#fff0bd' if n<3 or n%4==0 else '#ffc983')
            x=L.randrange(w)+(phase%2)
            for k in range(3): put(im,x+k,y,'#f3a888')
    if tema=='sera':
        for x in range(w):                # finestre accese e riflessi
            if L.random()<.36:
                g=L.choice(['#ffdf8a','#ffcf70','#fff0bd','#ffb765']); put(im,x,hor-1-L.randrange(2),g)
                for j in range(1,L.choice([3,5,7])):
                    if (j+x+phase)%3: luce(im,x,hor+j,g,.62-j*.07)
        for _ in range(9): put(im,L.randrange(w),hor-4-L.randrange(3),'#ffcf70')
        for x in range(cx-1,cx+2): put(im,x,hor-20,'#f0653a' if (x+phase)%3 else '#ffa04d')     # bagliore del cratere
        for x in range(cx-2,cx+4): luce(im,x,hor-22,'#f0653a',.28)
        for y in range(hor+2,h-20,2):     # riflesso della luna
            for k in range(L.choice([1,2,3,4])): put(im,w//2-15+k-(phase+y)%3,y,'#93a6d4')
    cielo.alpha_composite(im); return cielo
def notte(im,w,hor,phase):
    R=random.Random(21)
    for i in range(int(w*.62)):
        x=R.randrange(w); y=R.randrange(hor-18)
        put(im,x,y,'#ffffff' if (i+phase)%4 and i%3 else '#8d9bd0')
        if i%14==0 and phase%2:
            for a,b in((1,0),(-1,0),(0,1),(0,-1)): put(im,x+a,y+b,'#7482ba')
    mx,my=w//2-14,16
    for y in range(-11,12):
        for x in range(-11,12):
            q=x*x+y*y
            if q<=26: put(im,mx+x,my+y,'#fdf6d8' if (x*5+y*3)%11 or q>18 else '#e6dcb8')
            elif q<=60: luce(im,mx+x,my+y,'#b9c4ee',.22)
            elif q<=120 and (x+y)%2: luce(im,mx+x,my+y,'#b9c4ee',.14)
def scurisci(im,x,y,f=.86):
    if 0<=x<im.width and 0<=y<im.height:
        r,g,b,a=im.getpixel((x,y))
        if a: im.putpixel((x,y),(int(r*f),int(g*f),int(b*(f+.04)),a))
def palma(im,x0,top,base,size,phase,pend):
    for y in range(top,base):
        x=x0+round(pend*((base-y)/(base-top))**2)
        for k in range(3): put(im,x-1+k,y,['#a98460','#8b6849','#6b4d3a'][k] if (y+k)%3 else '#5b4234')
    cx=x0+pend; sw=(0,.05,.08,.04)[phase]
    for n,(ang,l) in enumerate([(-2.75,.95),(-2.2,1),(-1.75,.8),(-1.35,.8),(-.9,1),(-.4,.95),(.15,.8),(2.95,.8)]):
        x=float(cx);y=float(top); a=ang; L=size*l
        for i in range(int(L)):
            x+=math.cos(a); y+=math.sin(a); d=1 if math.cos(a)>=0 else -1
            a+=d*(.10+sw*.4)*(10/size)
            g='#86ad4e' if n in(2,3,4) else '#5f9145'
            px_,py_=round(x),round(y); put(im,px_,py_,g)
            if 1<i<L-1:
                put(im,px_,py_+1,'#467a3f')
                put(im,px_-d,py_+2,'#34623a' if i%2 else '#467a3f')
                if i%3==0: put(im,px_,py_-1,'#a3c763' if n in(2,3,4) else '#78a84c')
    for a,b,c in [(0,0,'#c88a3c'),(-1,1,'#e0a650'),(1,1,'#a96c2c'),(0,1,'#c88a3c'),(-1,2,'#c88a3c'),(0,2,'#a96c2c')]: put(im,cx+a,top+b,c)
def pilastro(im,cx,top,base):
    for y in range(top,base):
        hw=4 if y<top+2 or y>=base-3 else 3
        for x in range(cx-hw,cx+hw+1):
            put(im,x,y,'#fff6e2' if x<cx-hw+2 else '#d3bf9f' if x>=cx+hw-1 else '#eedfc3')
    for x in range(cx-3,cx+4): put(im,x,top+2,'#c4ae8c')
    for x in range(cx-4,cx+5): put(im,x,base-3,'#fff6e2')
    for y in range(top+5,base-5):      # riquadro scolpito
        put(im,cx-1,y,'#c9b491'); put(im,cx+2,y,'#fff6e2')
    for x in range(cx-1,cx+3): put(im,x,top+5,'#c9b491'); put(im,x,base-6,'#fff6e2')
def lampione(im,cx,base):
    F='#2b2a35'; top=base-35
    for y in range(top+5,base):
        put(im,cx,y,F)
        if y>base-8: put(im,cx+1,y,'#45434f'); put(im,cx-1,y,F)
    for x in range(cx-3,cx+4): put(im,x,base-1,F)
    for d in(-1,1):
        for x,y in [(1,14),(2,13),(2,10),(3,9),(4,9),(5,10),(1,11),(3,14),(4,13),(1,19),(2,18)]: put(im,cx+d*x,top+y,F)
    for y in range(top+6,base-9,1): 
        if y%4: put(im,cx,y,F)
        else: put(im,cx,y,'#5d5b69')
    for y,q in [(base-9,1),(base-14,1),(top+16,1)]:
        for x in range(cx-q,cx+q+1): put(im,x,y,'#45434f')
    for x in range(cx-2,cx+3): put(im,x,base-3,'#5d5b69')
    def globo(x,y):
        for j,r in enumerate(['.ww.','wwwv','wwvv','.vv.']):
            for i,c in enumerate(r):
                if c!='.': put(im,x+i,y+j,'#ffffff' if c=='w' else '#cbd9e6')
        put(im,x+1,y+4,F)
    globo(cx-1,top); globo(cx-7,top+11); globo(cx+4,top+11)
def davanti(w,h,phase=0,tema='giorno',ombra=23):
    """Palme, ringhiera in ferro battuto, pilastrini, lampioni, lastricato."""
    im=Image.new('RGBA',(w,h)); sea=h-22; c=w//2
    palma(im,-1,h-70,sea,17,phase,2); palma(im,w-2,h-60,sea,13,(phase+2)%4,1)
    F='#2f2e3a'
    for x in range(w):
        put(im,x,sea-12,'#55525f'); put(im,x,sea-11,F); put(im,x,sea-3,F)
        for j,riga in enumerate(['#.....','#..#..','#.#.#.','#.#.#.','#..#..','#.....','#..#..']):
            if riga[(x-w//2)%6]=='#': put(im,x,sea-10+j,F)
        put(im,x,sea-2,'#fff6e2'); put(im,x,sea-1,'#e4d3b5'); put(im,x,sea,'#b9a587')
    for y in range(sea+1,h):
        for x in range(w):
            tinta='#cfccc8'; q=(x*13+y*29+(x//5)*7)%37
            if q==0: tinta='#bebab8'
            elif q==5: tinta='#dedbd6'
            elif (int((x-c)/(5+(y-sea)*.45)+50.5)*3+sum(y>sea+z for z in(4,9,16))*5)%7==0: tinta='#c3bfbc'
            elif (int((x-c)/(5+(y-sea)*.45)+50.5)*3+sum(y>sea+z for z in(4,9,16))*5)%7==3: tinta='#d7d3cd'
            elif y==sea+1: tinta='#b4b0ae'
            put(im,x,y,tinta)
    for y in (sea+4,sea+9,sea+16):
        for x in range(w): put(im,x,y,'#9d9a9c'); put(im,x,y+1,'#dedbd6' if (x*3+y)%5 else '#cfccc8')
    for y in range(sea+1,h):      # linee in prospettiva, come il vero lastricato
        for k in range(-9,10): put(im,round(c+(k+.5)*(5+(y-sea)*.45)),y,'#9d9a9c')
    for s in(-1,1):
        pilastro(im,c+s*29,sea-15,sea+2); lampione(im,c+s*29,sea-15)
        if tema=='sera': continue
        v=-1 if tema=='tramonto' else 1       # al tramonto il sole e' dall'altra parte
        for j in range(9):
            for x in range(-4+j,5+j-j//3): scurisci(im,c+s*29+v*(x+1),sea+2+j,.84)
        for j in range(9,20): scurisci(im,c+s*29+v*(j+1),sea+2+j,.84); scurisci(im,c+s*29+v*(j+2),sea+2+j,.84)
    shadow(im,c,h-7,ombra); grada(im,tema,'fronte')
    if tema!='giorno':
        for s in(-1,1):
            lx,top=c+s*29,sea-50
            for gx,gy in((lx-1,top),(lx-7,top+11),(lx+4,top+11)):
                if tema=='sera':
                    for y in range(gy-5,gy+9):
                        for x in range(gx-5,gx+9):
                            q=(x-gx-1.5)**2+(y-gy-1.5)**2
                            if q<14: luce(im,x,y,'#ffd27a',.42)
                            elif q<34: luce(im,x,y,'#ffc25e',.17)
                for j,g in enumerate(['.ww.','wwwv','wwvv','.vv.']):
                    for i,k in enumerate(g):
                        if k!='.': put(im,gx+i,gy+j,'#fffbe0' if k=='w' else '#ffdf8f')
            if tema=='sera':              # luce calda sul lastricato
                for y in range(sea-14,h):
                    for x in range(lx-24,lx+25):
                        q=((x-lx)/24)**2+((y-sea-6)/15)**2
                        if q<1 and (q<.6 or (x+y)%2) and 0<=x<w and im.getpixel((x,y))[3]==255: luce(im,x,y,'#ffc877',.34*(1-q)+.05)
    return im
def extra(tema='giorno'):
    t='''
...............rr.........
...............kk...w.....
...........wwwwrrwwwww....
..........wbbwbbwbbwbbw...
........wwwwwwwwwwwwwwww..
.......wbwbwbwbwbwbwbwbww.
......nwwwwwwwwwwwwwwwwwnn
.f.f..nnnynnynnynnynnynnn.
ff.fffrrrrrrrrrrrrrrrrrrf.'''.strip('\n').split('\n')
    P={'k':'#2b2a35','y':'#f2d37a','f':'#e6f4fb','r':'#c8453f','w':'#ffffff','b':'#4b6f95','n':'#274a78'}
    a=Image.new('RGBA',(26,9))
    for y,r in enumerate(t):
        for x,ch in enumerate(r):
            if ch!='.': put(a,x,y,P[ch])
    g=Image.new('RGBA',(14,4))
    for k,f in enumerate([['ww...ww','..w.w..','...w...'],['.......','.ww.ww.','w..w..w']]):
        for y,r in enumerate(f):
            for x,ch in enumerate(r):
                if ch=='w': put(g,x+7*k,y,'#ffffff')
    n=Image.new('RGBA',(24,8))
    for y in range(8):
        for x in range(24):
            if y<7 and any((x-cx)**2+((y-cy)*1.15)**2<=q*q for cx,cy,q in((5,5,3.2),(10,3.4,3.7),(15,4.2,3.3),(19.5,5.2,2.8))):
                put(n,x,y,'#ffffff' if y<4 or (y==4 and x%2) else '#e2eef7' if y<6 else '#c9deee')
    for q in(a,g,n): grada(q,tema,'fronte' if q is not n else 'fondo')
    if tema=='tramonto':
        for x in range(24):
            for y in range(8):
                if n.getpixel((x,y))[3]: put(n,x,y,['#ffe0b0','#ffd0a4','#fbb795','#e79a94','#c9829c'][min(4,y//2+(y>5))])
    if tema!='giorno':                    # luci di bordo
        for y,riga in enumerate(t):
            for x,ch in enumerate(riga):
                if ch in'by': put(a,x,y,'#ffe08c' if (x+y)%5 else '#fff4cc')
    return {'traghetto':a,'gabbiano':g,'nuvola':n}
def shadow(im,cx,y,r):
    for x in range(cx-r,cx+r+1):
        for j in(-1,0,1):
            if abs(x-cx)<r-abs(j)*3: put(im,x,y+j,'#a3a0a2')
if __name__=='__main__':
    W,H=84,104
    for tema in TEMI:
        D=f'{OUT}/{tema}'; os.makedirs(D,exist_ok=True)
        for nome,f in(('dietro',dietro),('davanti',davanti)):
            strip=Image.new('RGBA',(W*4,H))
            for p in range(4): strip.paste(f(W,H,p,tema) if f is dietro else f(W,H,p,tema,24),(p*W,0))
            strip.save(f'{D}/{nome}.png')
        grada(couple(),tema,'noi').save(D+'/noi.png'); grada(couple(True),tema,'noi').save(D+'/occhi.png')
        for k,v in extra(tema).items(): v.save(f'{D}/{k}.png')
    # disegno del bigliettino, di giorno
    w,h=74,111; e=extra()
    s=dietro(w,h,1); s.alpha_composite(e['nuvola'],(22,17)); s.alpha_composite(e['traghetto'],(22,h-52))
    for x,y in((30,9),(44,32)): s.alpha_composite(e['gabbiano'].crop((0,0,7,4)),(x,y))
    s.alpha_composite(davanti(w,h)); s.alpha_composite(couple(),(15,70))
    s.convert('RGB').save(OUT+'/cartolina.png')
    # anteprima del link (WhatsApp ecc.): stessi disegni, formato largo
    w,h=150,79
    s=dietro(w,h,1); s.alpha_composite(e['nuvola'],(98,5)); s.alpha_composite(e['traghetto'],(20,h-52))
    s.alpha_composite(davanti(w,h)); s.alpha_composite(couple(),(53,h-41))
    s.convert('RGB').resize((1200,632),0).crop((0,0,1200,630)).save(OUT+'/anteprima.png')
