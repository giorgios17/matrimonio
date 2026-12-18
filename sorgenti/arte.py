"""Pixel art disegnata a mano: ogni lettera e' un pixel."""
from PIL import Image
import random, math, os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img')
PAL={'o':'#3a2430','h':'#43302a','H':'#6b4c3e','s':'#f8d3b4','d':'#e3ab8b','j':'#2b2027','J':'#51404a','p':'#f3ab9d','k':'#8d5638',
'B':'#43302a','e':'#2b1b22','w':'#ffffff','m':'#b8505a','n':'#2c3f6b','N':'#41598c','W':'#fffaf0','t':'#9c2f48',
'g':'#e0a93b','F':'#fffaf0','f':'#5f9160','K':'#2b1b22','c':'#bfe3ee','C':'#ffffff','D':'#e6d5cb','P':'#ef8fa6',
'G':'#4c7a50','V':'#fbf1ee','v':'#e3cfd3'}
GIORGIO='''
.......ooooooo......
.....oohHHHHhhoo....
....ohHHHHHHHhhho...
...ohhHHhhHHHHhhho..
...ohhhhsshhhhhhho..
..oohsssssssshhhoo..
..ohssssssssssssho..
..ohssssssssssssho..
.oshssBBssssBBsshso.
.odssswesssswesssdo.
..ossseesssseessso..
..okpssssddsssspko..
..okssskkkkkksssko..
..okksskwwwwksskko..
...okkkkkmmkkkkko...
....ookkkkkkkkoo....
.....ooWWddWWoo.....
...oonnWWttWWnnoo...
..onnnNnWttWnNnnno..
..onnonNWttWNFonno..
..onnonnWggWnfonno..
..onnonnNttNnnonno..
..onnonnnNNnnnonno..
..onnonnngnnnnonno..
..ossonnnnnnnnosso..
..ossonnnnnnnnosso..
...ooonnnnnnnnooo...
.....onnnoonnno.....
.....onnnoonnno.....
.....onnnoonnno.....
.....onnnoonnno.....
.....onnnoonnno.....
.....onnnoonnno.....
....oKKKKooKKKKo....
....oooooooooooo....
'''
MARTINA='''
.........oooooooo.........
.......oojjJJJJjjoo.......
......ojjJJJJJJJjjjo......
.....ojjJJjsssjjJJjjo.....
.....ojjJssssssjcCcjo.....
.....ojjjssssssjcCjjo.....
.....ojjsssssssssjjjo.....
.....ojjsJJssssJJsjjo.....
.....ojjswesssswesjjo.....
.....ojjseesssseesjjo.....
.....ojjppssddssppjjo.....
.....ojjsssmwwmsssjjo.....
.....ojjjsssmmsssjjjo.....
....ojjJjjssssssjjJjjo....
....ojJjjoossssoojjJjo....
....ojjjossssssssojjjo....
....ojJjosWWssWWsojJjo....
.....ojjosWWWWWWsojjo.....
......oossoWWWWossoo......
.......ossfPFfPfsso.......
.......osfPFPfPFPso.......
......oWWsPFPPFPsWWo......
......oWWWfPFPFfWWWo......
'''
def parse(g): return [r for r in g.strip('\n').split('\n')]
def blit(im,rows,x,y):
    for j,r in enumerate(rows):
        for i,c in enumerate(r):
            if c!='.': put(im,x+i,y+j,PAL[c])
def put(im,x,y,c):
    if 0<=x<im.width and 0<=y<im.height: im.putpixel((x,y),tuple(int(c[k:k+2],16) for k in (1,3,5))+(255,))
def skirt():
    rows=[]
    for i in range(9):
        w=14+min(8,(i+1))//1; w-=w%2
        body=''.join('D' if abs(abs(k-(w-1)/2)-w*0.27)<.5 or k==w-1 else 'W' for k in range(w))
        if i==8: body=''.join('D' if k%3==1 else 'W' for k in range(w))
        rows.append(('o'+body+'o').center(26,'.'))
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
            if x>mx+6: put(im,x,my+j,PAL['v' if edge or (x%5==0 and j>14) else 'V'])
    blit(im,m,mx,my); blit(im,g,0,gy)
    return im
def dietro(w,h,phase=0,seed=4):
    """Cielo, Etna nella foschia, costa siciliana, Stretto."""
    im=Image.new('RGBA',(w,h)); R=random.Random(seed); hor=h-46
    bands=['#4d97d8','#66a8df','#82bae6','#a0cdec','#bfdff0']
    for y in range(h):
        t=min(.999,y/hor)*5; b=int(t)
        for x in range(w):
            put(im,x,y,bands[b+1] if b<4 and t-b>.84 and (x+y)%2==0 else bands[b])
    # Etna: largo e basso, pendii dolci
    cx=w//2+3
    for x in range(w):
        d=x-cx; a=abs(d)
        t=hor-21+max(0,a-3)*(.50 if d<0 else .60)-.0035*a*a+(1 if a in(1,2) else 0)
        for y in range(max(0,int(t)),hor):
            snow=y<hor-14+(x*5%4)-(x%3==0)
            put(im,x,y,('#e3ecf6' if d>2 else '#ffffff') if snow else ('#86a8cf' if d>2 else '#93b3d6'))
    for dx,dy,l in [(0,-23,2),(2,-24,4),(5,-25,6),(10,-26,5)]:
        for k in range(l): put(im,cx+dx+k,hor+dy,'#f3f8fb')
    # costa siciliana con i paesi
    for x in range(w):
        t=hor-6-int(1.8*math.sin(x*.11+.5)+1.3*math.sin(x*.29+2))
        for y in range(t,hor): put(im,x,y,'#7d9c9a' if y==t else '#648786' if y<hor-2 else '#587a7c')
        if R.random()<.42: put(im,x,hor-1,R.choice(['#f6e9d4','#f0cfae','#ffffff']))
        if R.random()<.15: put(im,x,hor-2,'#f6e9d4')
    cols=['#3f88c4','#2f75b3','#2565a1','#1e5791']
    for y in range(hor,h):
        for x in range(w): put(im,x,y,cols[min(3,(y-hor)//6)])
    for i in range(int(w*.6)):
        x=R.randrange(w);y=R.randrange(hor+1,h-20);l=R.choice([2,3,4]); x+=(0,1,2,1)[(phase+i)%4]
        for k in range(l): put(im,x+k,y,'#6fb0dc' if i%3 else '#cfe8f5')
    return im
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
                if i%2: put(im,px_-d,py_+2,'#34623a')
    for a,b in [(0,0),(-1,1),(1,1),(0,1)]: put(im,cx+a,top+b,'#c88a3c')
def pilastro(im,cx,top,base):
    for y in range(top,base):
        hw=4 if y<top+2 or y>=base-3 else 3
        for x in range(cx-hw,cx+hw+1):
            put(im,x,y,'#fff6e2' if x<cx-hw+2 else '#d3bf9f' if x>=cx+hw-1 else '#eedfc3')
    for x in range(cx-3,cx+4): put(im,x,top+2,'#c4ae8c')
    for x in range(cx-4,cx+5): put(im,x,base-3,'#fff6e2')
def lampione(im,cx,base):
    F='#2b2a35'; top=base-35
    for y in range(top+5,base):
        put(im,cx,y,F)
        if y>base-8: put(im,cx+1,y,'#45434f'); put(im,cx-1,y,F)
    for x in range(cx-3,cx+4): put(im,x,base-1,F)
    for d in(-1,1):
        for x,y in [(1,14),(2,13),(2,10),(3,9),(4,9),(5,10),(1,11)]: put(im,cx+d*x,top+y,F)
    def globo(x,y):
        for j,r in enumerate(['.ww.','wwwv','wwvv','.vv.']):
            for i,c in enumerate(r):
                if c!='.': put(im,x+i,y+j,'#ffffff' if c=='w' else '#cbd9e6')
        put(im,x+1,y+4,F)
    globo(cx-1,top); globo(cx-7,top+11); globo(cx+4,top+11)
def davanti(w,h,phase=0):
    """Palme, ringhiera in ferro battuto, pilastrini, lampioni, lastricato."""
    im=Image.new('RGBA',(w,h)); sea=h-22; c=w//2
    palma(im,-1,h-70,sea,17,phase,2); palma(im,w-2,h-60,sea,13,(phase+2)%4,1)
    F='#2f2e3a'
    for x in range(w):
        put(im,x,sea-11,F); put(im,x,sea-3,F); put(im,x,sea-8,F)
        if x%3==0:
            for y in range(sea-10,sea-3): put(im,x,y,F)
        if x%6==1: put(im,x,sea-6,F); put(im,x+1,sea-5,F)
        if x%6==4: put(im,x+1,sea-6,F); put(im,x,sea-5,F)
        put(im,x,sea-2,'#fff6e2'); put(im,x,sea-1,'#e4d3b5'); put(im,x,sea,'#b9a587')
    for y in range(sea+1,h):
        for x in range(w): put(im,x,y,'#cfccc8')
    for y in (sea+4,sea+9,sea+16):
        for x in range(w): put(im,x,y,'#9d9a9c')
    for y in range(sea+1,h):      # linee in prospettiva, come il vero lastricato
        for k in range(-9,10): put(im,round(c+(k+.5)*(5+(y-sea)*.45)),y,'#9d9a9c')
    for s in(-1,1):
        pilastro(im,c+s*29,sea-15,sea+2); lampione(im,c+s*29,sea-15)
    return im
def extra():
    t='''
..........rr........
.......wwwrrww......
......wbwbwbwbw.....
...wwwwwwwwwwwwwww..
nnwbwbwbwbwbwbwbwwnn
.nnnnnnnnnnnnnnnnnn.
..rrrrrrrrrrrrrrrr..'''.strip('\n').split('\n')
    P={'r':'#c8453f','w':'#ffffff','b':'#4b6f95','n':'#274a78'}
    a=Image.new('RGBA',(20,7))
    for y,r in enumerate(t):
        for x,ch in enumerate(r):
            if ch!='.': put(a,x,y,P[ch])
    g=Image.new('RGBA',(14,4))
    for k,f in enumerate([['ww...ww','..w.w..','...w...'],['.......','.ww.ww.','w..w..w']]):
        for y,r in enumerate(f):
            for x,ch in enumerate(r):
                if ch=='w': put(g,x+7*k,y,'#ffffff')
    n=Image.new('RGBA',(24,8))
    for y,(x0,x1) in enumerate([(9,14),(7,16),(4,18),(3,21),(1,22),(0,24)]):
        for x in range(x0,x1): put(n,x,y,'#ffffff' if y<4 else '#dcebf5')
    return {'traghetto':a,'gabbiano':g,'nuvola':n}
def shadow(im,cx,y,r):
    for x in range(cx-r,cx+r+1):
        for j in(-1,0,1):
            if abs(x-cx)<r-abs(j)*3: put(im,x,y+j,'#a3a0a2')
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); W,H=84,104
    c=[couple(),couple(True)]
    for nome,f in(('dietro',dietro),('davanti',davanti)):
        strip=Image.new('RGBA',(W*4,H))
        for p in range(4):
            s=f(W,H,p)
            if f is davanti: shadow(s,W//2,H-7,24)
            strip.paste(s,(p*W,0))
        strip.save(f'{OUT}/{nome}.png')
    c[0].save(OUT+'/noi.png'); c[1].save(OUT+'/noi-occhi.png')
    e=extra()
    for k,v in e.items(): v.save(f'{OUT}/{k}.png')
    w,h=74,111
    s=dietro(w,h,1); s.alpha_composite(e['nuvola'],(22,17)); s.alpha_composite(e['traghetto'],(27,h-50))
    for x,y in((30,9),(44,32)): s.alpha_composite(e['gabbiano'].crop((0,0,7,4)),(x,y))
    f=davanti(w,h,0); shadow(f,37,104,23); s.alpha_composite(f); s.alpha_composite(c[0],(15,70))
    s.convert('RGB').save(OUT+'/cartolina.png')
