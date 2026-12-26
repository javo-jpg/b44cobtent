from playwright.sync_api import sync_playwright
R='/tmp/b44cobtent'
A=R+'/tools/assets'
B,C,Y='#1D1D1B','#EFEBE0','#E3C93B'
CH=R+'/2026-10/10-22_G01/ROJA-CHIMENEA__B44_-79.jpg'
FO=R+'/2026-10/10-23_G02/VERDE-FORO__DSC08014.jpg'
def pg(body,bg,fg):return f'''<meta charset=utf-8><style>@font-face{{font-family:Ev;src:url(file://{A}/Everett-Regular.otf)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;background:{bg};color:{fg};font-family:Ev;position:relative}}
.a{{position:absolute}}.t{{font-family:Montserrat;font-weight:900;text-transform:uppercase;letter-spacing:-.02em;line-height:.93}}
.m{{font-family:Montserrat;font-weight:800}}s{{opacity:.55;font-family:Ev;font-weight:400}}</style>{body}'''
lg=lambda c,x,y,w=130:f'<img class=a src="file://{A}/logo-{c}.png" style="left:{x}px;top:{y}px;width:{w}px">'
cal=''.join(f'<div style="height:72px;display:flex;align-items:center;justify-content:center;font-family:Montserrat;font-weight:{800 if d==14 else 500};font-size:31px;"><span style="{f"background:{Y};width:66px;height:66px;border-radius:50%;display:flex;align-items:center;justify-content:center" if d==14 else ""}">{d}</span></div>' for d in range(1,29))
dias=''.join(f'<div style="text-align:center;font-size:23px;opacity:.6">{x}</div>' for x in 'LMMJVSD')
grid='display:grid;grid-template-columns:repeat(7,1fr)'
P={}
P['D26_1_v2']=pg(f'''<img class=a src="file://{CH}" style="left:0;top:0;width:1080px;height:720px">
{lg('negro',888,1216,112)}
<div class="a t" style="left:80px;top:772px;font-size:78px">Febrero,<br>junto a la<br>chimenea.</div>
<div class=a style="left:80px;top:1062px;width:330px;font-size:31px;line-height:1.3">Aparta Casa Roja para San Valentín con 30%.</div>
<div class="a m" style="left:80px;top:1212px;background:{B};color:{Y};padding:14px 22px;font-size:30px">GRACIAS2026</div>
<div class=a style="left:560px;top:1010px;width:0"></div>
<div class=a style="left:640px;top:772px;width:370px;{grid}">{dias.replace('23px','18px')}</div>
<div class=a style="left:640px;top:806px;width:370px;{grid}">{cal.replace('72px','62px').replace('31px','25px').replace('66px','54px')}</div>
<div class=a style="left:640px;top:1064px;width:370px;font-size:23px;text-align:center;opacity:.7">Febrero 2027</div>''',C,B)
def fila(n,a,b,line):return f'<div style="border-top:2px solid {line};padding:30px 0 34px"><div style="font-size:33px;margin-bottom:12px">{n}</div><div style="display:flex;align-items:baseline;gap:34px"><span class=t style="font-size:124px">{b}</span><s style="font-size:44px">{a}</s></div></div>'
P['D26_2_v2']=pg(f'''{lg('crema',96,90)}
<div class=a style="left:96px;top:215px;width:888px;font-size:38px;line-height:1.3">Casa Roja: chimenea, tina y luz de ventana.</div>
<div class=a style="left:96px;top:330px;width:888px">{fila('5 horas','$3,500','$2,450',C)}{fila('10 horas','$6,000','$4,200',C)}</div>
<div class=a style="left:96px;top:835px;width:888px;font-size:31px;line-height:1.4">Precio con 30%, más fee de servicios.<br>Reserva hasta el 31 de diciembre y elige tu fecha de 2027.</div>
<div class=a style="left:0;right:0;bottom:0;height:330px;background:{Y};color:{B};padding:52px 96px"><div style="font-size:30px;margin-bottom:12px">Usa el código</div><div class=t style="font-size:98px">GRACIAS2026</div><div style="font-size:31px;margin-top:20px">b44.studio/espacios</div></div>''',B,C)
P['D28_1_v2']=pg(f'''<div class=a style="inset:0;background:url(file://{FO}) right center/auto 100%;filter:brightness(1.18)"></div>
{lg('negro',80,86,150)}
<div class="a t" style="left:74px;top:770px;font-size:150px;color:{B}">Hoy<br>termina<br>el 30%.</div>
<div class=a style="left:80px;top:1222px;font-size:34px;color:{B}">Reserva hoy, graba en 2027.</div>''',C,B)
def f2(n,b):return f'<div style="display:flex;justify-content:space-between;align-items:baseline;border-top:2px solid {B};padding:24px 0"><span style="font-size:34px">{n}</span><span class=m style="font-size:46px">{b}</span></div>'
P['D28_2_v2']=pg(f'''{lg('negro',96,90)}
<div class="a t" style="left:96px;top:235px;font-size:112px">Gracias,<br>2026.</div>
<div class=a style="left:96px;top:475px;width:860px;font-size:35px;line-height:1.32">Por cada book, campaña, videoclip y editorial que hicieron aquí. Tu próxima fecha, con 30%:</div>
<div class=a style="left:96px;top:645px;width:888px">{f2('Casa Roja · 5 horas','$2,450')}{f2('Casa Verde · 5 horas','$2,450')}{f2('Jardín · 5 horas','$1,050')}<div style="border-top:2px solid {B};padding-top:20px;font-size:27px">Más fee de servicios.</div></div>
<div class=a style="left:96px;right:96px;bottom:96px;background:{B};color:{C};padding:34px 40px;display:flex;justify-content:space-between;align-items:center"><span class=m style="font-size:42px;color:{Y}">GRACIAS2026</span><span style="font-size:32px">b44.studio/espacios</span></div>''',Y,B)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for k,h in P.items():
        open(k+'.html','w').write(h);g.goto(f'file:///home/claude/p/{k}.html');g.wait_for_timeout(500);g.screenshot(path=k+'.jpg',type='jpeg',quality=93)
