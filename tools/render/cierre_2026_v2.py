from playwright.sync_api import sync_playwright
R='/tmp/b44cobtent'
A=R+'/tools/assets'
B,C,Y='#1D1D1B','#EFEBE0','#E3C93B'
CH=R+'/2026-10/10-22_G01/ROJA-CHIMENEA__B44_-79.jpg'
FO=R+'/2026-10/10-23_G02/VERDE-FORO__DSC08014.jpg'
def pg(body,bg,fg,H=1350):return f'''<meta charset=utf-8><style>@font-face{{font-family:Ev;src:url(file://{A}/Everett-Regular.otf)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{H}px;overflow:hidden;background:{bg};color:{fg};font-family:Ev;position:relative}}
.a{{position:absolute}}.t{{font-family:Montserrat;font-weight:900;text-transform:uppercase;letter-spacing:-.02em;line-height:.93}}
.m{{font-family:Montserrat;font-weight:800}}s{{opacity:.55;font-family:Ev;font-weight:400}}</style>{body}'''
lg=lambda c,x,y,w=130:f'<img class=a src="file://{A}/logo-{c}.png" style="left:{x}px;top:{y}px;width:{w}px">'
cal=''.join(f'<div style="height:72px;display:flex;align-items:center;justify-content:center;font-family:Montserrat;font-weight:{800 if d==14 else 500};font-size:31px;"><span style="{f"background:{Y};width:66px;height:66px;border-radius:50%;display:flex;align-items:center;justify-content:center" if d==14 else ""}">{d}</span></div>' for d in range(1,29))
dias=''.join(f'<div style="text-align:center;font-size:23px;opacity:.6">{x}</div>' for x in 'LMMJVSD')
grid='display:grid;grid-template-columns:repeat(7,1fr)'
J=[]

RO=R+'/2026-10/10-29_G04/ROJA-CHIMENEA__B44_-80.jpg'
V2=R+'/2026-10/10-23_G02/VERDE-FORO__DSC08050.jpg'
JA='/home/claude/p/JARDIN66.jpg'
P={}
def mask(img,x,y,size,ls='-.06em',pos='center'):
    return f'<div class="a t" style="left:{x}px;top:{y}px;font-size:{size}px;line-height:.78;letter-spacing:{ls};padding:0 40px 24px 0;background:url(file://{img}) {pos}/cover;-webkit-background-clip:text;color:transparent;filter:brightness(1.15)">30%</div>'
P['D24B_1']=pg(lg('crema',80,80,130)+f'<div class=a style="right:80px;top:86px;font-size:30px;text-align:right">Hasta el 31<br>de diciembre</div>'
 +mask(RO,66,350,425)
 +f'<div class="a t" style="left:80px;top:800px;font-size:92px">Reserva hoy.<br>Graba cuando<br>quieras.</div><div class="a" style="left:80px;right:80px;bottom:84px;display:flex;justify-content:space-between;align-items:center;border-top:2px solid {C};padding-top:32px"><span class=m style="font-size:38px;color:{Y}">GRACIAS2026</span><span style="font-size:32px">b44.studio/espacios</span></div>',B,C)
def ficha(img,n,d,p1,o1,p2,o2,bg,fg,lc,H=720):
    return pg(f'<img class=a src="file://{img}" style="left:0;top:0;width:1080px;height:{H}px;object-fit:cover">{lg(lc,870,1210,130)}<div class="a t" style="left:80px;top:{H+52}px;font-size:92px">{n}</div><div class=a style="left:80px;top:{H+152}px;width:900px;font-size:32px;line-height:1.3">{d}</div><div class=a style="left:80px;top:{H+240}px;width:920px;display:flex;gap:90px">'
     +''.join(f'<div><div style="font-size:30px;margin-bottom:8px">{h}</div><div class=t style="font-size:84px">{p}</div><s style="font-size:32px;display:block;margin-top:12px">{o}</s></div>' for h,p,o in [('5 horas',p1,o1),('10 horas',p2,o2)])
     +f'</div><div class=a style="left:80px;bottom:78px;font-size:27px">Con 30%, más fee de servicios.</div>',bg,fg)
P['D24B_2']=ficha(RO,'Casa Roja','Chimenea, tina y luz de ventana.','$2,450','$3,500','$4,200','$6,000',C,B,'negro')
P['D24B_3']=ficha(FO,'Casa Verde','Foro con ciclorama blanco y kit de luz.','$2,450','$3,500','$4,200','$6,000',B,C,'crema',608)
P['D24B_4']=ficha(JA,'Jardín','Sombra, bancas y muros de color.','$1,050','$1,500','$2,100','$3,000',Y,B,'negro')
P['D25B_1']=pg(f'{lg("negro",80,80,130)}<div class="a t" style="left:76px;top:180px;font-size:118px">Enero<br>empieza<br>en blanco.</div><img class=a src="file:///home/claude/p/foro2.jpg" style="left:0;bottom:0;width:1080px">',"#FFFFFF",B)
P['D25B_2']=pg(f'{lg("negro",80,80,130)}<div class="a t" style="left:80px;top:230px;font-size:100px">Foro de<br>Casa Verde</div><div class=a style="left:80px;top:470px;width:900px;font-size:36px;line-height:1.35">Ciclorama blanco de 4 × 4.5 × 7 m, kit de luz y Estudio 2 con luz natural.</div><div class=a style="left:80px;top:650px;width:920px;border-top:2px solid {B};padding-top:30px;display:flex;justify-content:space-between"><div><div style="font-size:32px;margin-bottom:10px">5 horas</div><div class=t style="font-size:112px">$2,450</div></div><div><div style="font-size:32px;margin-bottom:10px">10 horas</div><div class=t style="font-size:112px">$4,200</div></div></div><div class=a style="left:80px;top:860px;font-size:30px">Con 30%, más fee de servicios.</div><div class=a style="left:80px;right:80px;bottom:84px;background:{B};color:{C};padding:40px"><div class=m style="font-size:46px;color:{Y}">GRACIAS2026</div><div style="font-size:32px;margin-top:14px">Hasta el 31 de diciembre en b44.studio/espacios</div></div>',"#FFFFFF",B)
cta=lambda bg,fg:f'<div class="a m" style="left:80px;right:80px;top:1470px;height:110px;background:{bg};color:{fg};display:flex;align-items:center;justify-content:center;font-size:38px">Reserva en b44.studio/espacios</div>'
P['S26_30']=pg(lg('negro',80,270,150)+mask(RO,66,490,425)+f'<div class="a t" style="left:80px;top:940px;font-size:96px">Reserva hoy.<br>Graba cuando<br>quieras.</div><div class=a style="left:80px;top:1270px;font-size:36px;line-height:1.4">Casa Roja, Casa Verde, Jardín y Casa 1904.<br><span class=m>GRACIAS2026</span> hasta el 31 de diciembre.</div>'+cta(B,C),Y,B,1920)
def banda(img,y,n,p,pos='center'):return f'<div class=a style="left:0;top:{y}px;width:640px;height:330px;background:url(file://{img}) {pos}/cover"></div><div class=a style="left:680px;top:{y+70}px"><div class=t style="font-size:42px">{n}</div><div class=t style="font-size:78px;margin-top:22px">{p}</div><div style="font-size:28px;margin-top:10px">5 horas</div></div>'
P['S27_30']=pg(lg('negro',80,255,130)+f'<div class=a style="right:80px;top:262px;font-size:34px">Precios con 30%</div>'+banda(CH,360,'Casa Roja','$2,450')+banda(FO,710,'Casa Verde','$2,450')+banda(JA,1060,'Jardín','$1,050')+f'<div class=a style="left:80px;top:1412px;font-size:31px"><span class=m>GRACIAS2026</span> hasta el 31 de diciembre. Más fee de servicios.</div>'+cta(B,C),C,B,1920)
P={'S26_30':P['S26_30']}
def ov(d,bg,fg,txt):
    P['S%d_30_v3'%d]=pg(f'<img class=a src="file:///tmp/c/{d}.jpg" style="left:0;top:0;width:1080px"><div class=a style="left:0;top:1262px;width:1080px;height:208px;background:{bg}"></div><div class=a style="left:80px;top:1284px;width:940px;font-size:35px;line-height:1.35">{txt}<br>Casa Roja, Casa Verde, Jardín y Casa 1904.</div><div class="a m" style="left:80px;top:1400px;font-size:38px">Código GRACIAS2026</div>',bg,fg,1920)
from PIL import Image
px=lambda d:'#%02x%02x%02x'%Image.open(f'/tmp/c/{d}.jpg').convert('RGB').getpixel((20,1300))
ov(28,px(28),C,'30% para la fecha que quieras, también en enero.')
ov(29,px(29),B,'Reserva esta semana y produce cuando quieras, con 30%.')
ov(30,px(30),B,'Mañana se acaba el 30%. Elige cualquier fecha.')
ov(31,px(31),C,'Hoy se acaba el 30% para producir en 2027.')
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for k,h in P.items():
        g.set_viewport_size({'width':1080,'height':1920 if k[0]=='S' else 1350})
        open(k+'.html','w').write(h);g.goto(f'file:///home/claude/p/{k}.html');g.wait_for_timeout(500);g.screenshot(path=k+'.jpg',type='jpeg',quality=93)
