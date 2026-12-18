"""Uso: python crea.py [indirizzo della pagina, se cambia]"""
import base64,io,json,os,subprocess,sys,segno
Q=os.path.dirname(os.path.abspath(__file__)); U=os.path.dirname(Q)
link=sys.argv[1] if len(sys.argv)>1 else 'https://giorgios17.github.io/matrimonio/'
subprocess.run([sys.executable,Q+'/arte.py'],check=True)
def b(n): return 'data:image/png;base64,'+base64.b64encode(open(f'{U}/img/{n}.png','rb').read()).decode()
def leggi(n): return open(f'{Q}/{n}',encoding='utf8').read()
h=leggi('pagina.html')
arte={o:{n:b(f'{o}/{n}') for n in('dietro','davanti','noi','occhi','traghetto','gabbiano','nuvola')} for o in('giorno','tramonto','sera')}
h=h.replace('{{noi}}',arte['giorno']['noi']).replace('{{arte}}',json.dumps(arte))
open(U+'/index.html','w',encoding='utf8').write(h)
q=segno.make(link or 'QR di prova: il link arriva presto',error='h',micro=False)
n=q.symbol_size(border=4)[0]; o=io.BytesIO(); q.save(o,kind='svg',border=4,dark='#3a2430',xmldecl=False,svgns=True,omitsize=True)
c=(n-7)/2
cuore=f'<rect x="{c-1}" y="{c-1}" width="9" height="9" fill="#fff8ee"/><path transform="translate({c} {c+.5})" fill="#c73d60" d="M1 0h2v1h1V0h2v1h1v2H6v1H5v1H4v1H3V5H2V4H1V3H0V1h1z"/>'
k=leggi('biglietto.html').replace('{{qr}}',o.getvalue().decode().replace('</svg>',cuore+'</svg>')).replace('{{cartolina}}',b('cartolina'))
t=Q+'/_biglietto.html'; open(t,'w',encoding='utf8').write(k)
nome='bigliettino' if link else 'bigliettino-bozza'
C=r'C:\Program Files\Google\Chrome\Application\chrome.exe'; url='file:///'+t.replace('\\','/')
prof='--user-data-dir='+os.path.join(os.environ['TEMP'],'bigliettino-chrome')
for a in([f'--print-to-pdf={U}/{nome}.pdf','--no-pdf-header-footer'],[f'--screenshot={U}/{nome}.png','--window-size=582,420','--force-device-scale-factor=3']):
    subprocess.run([C,'--headless=new',prof,'--virtual-time-budget=8000',*a,url],check=True,capture_output=True,timeout=90)
os.remove(t)
