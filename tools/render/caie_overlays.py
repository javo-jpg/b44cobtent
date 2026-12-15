import sys; sys.path.insert(0,'/home/claude/dic')
from g import *
import pathlib
def ovl(body): return BASE % (A,1080,1920,'transparent',CRM,body)
SH='text-shadow:0 2px 14px rgba(0,0,0,.55)'
GR='<div class="ab" style="left:0;top:0;width:1080px;height:640px;background:linear-gradient(180deg,rgba(29,29,27,.72) 0%,rgba(29,29,27,.45) 55%,rgba(29,29,27,0) 100%)"></div>'
def big(k,t,s):
    return ovl(GR+f'<div class="ab" style="left:72px;right:72px;top:262px;{SH}"><div class="k" style="color:{YEL};margin-bottom:16px">{e(k)}</div><div class="t" style="font-size:78px">{e(t)}</div><div style="font-size:31px;line-height:1.3;margin-top:16px;max-width:860px">{e(s)}</div></div>')
def tag(t):
    return ovl(f'<div class="ab" style="left:72px;top:270px;background:rgba(29,29,27,.78);color:{CRM};padding:12px 22px;font-family:Montserrat;font-weight:700;font-size:24px;letter-spacing:.14em;text-transform:uppercase">{e(t)}</div>')
O={
'intro':big('12 de diciembre · B44 Studio','Primer aniversario de CAIE.','Un recorrido por todo lo que pasó.'),
'chi':big('01 · Primera casa','Casa Chiapas.','Fotos de la comunidad, dibujos de las niñas y niños y juegos con sus palabras.'),
'chi_t':tag('01 · Casa Chiapas'),
'caie':big('02 · Segunda casa','Casa CAIE.','Sus materiales, sus juegos y lo que quieren ser de grandes.'),
'caie_t':tag('02 · Casa CAIE'),
'baz':big('03 · Bazar','Hecho por las mamás.','Artesanías y bordados de las mamás de la comunidad CAIE.'),
'baz_t':tag('03 · Bazar de las mamás'),
}
with R() as r:
    pg=r.b.new_page(viewport={'width':1080,'height':1920})
    for k,h in O.items():
        pathlib.Path('/home/claude/caie/_t.html').write_text(h,encoding='utf-8'); pg.goto('file:///home/claude/caie/_t.html'); pg.wait_for_timeout(200); pg.screenshot(path=f'/home/claude/caie/ov_{k}.png',omit_background=True)
    r.shot(page(f'<div class="ab" style="left:0;right:0;top:470px;text-align:center"><img src="file://{A}/logo-negro.png" style="width:190px"></div><div class="ab" style="left:96px;right:96px;top:640px;text-align:center"><div class="k" style="margin-bottom:26px">@caie_mx × @b44.studio</div><div class="t" style="font-size:96px">Gracias, CAIE.</div><div style="font-size:36px;line-height:1.35;margin-top:30px">Por celebrar su primer año con nosotros. Por muchos más.</div></div>',YEL,BLK,1080,1920),'/home/claude/caie/end.jpg')
    r.shot(page(f'<img class="ab" src="file:///home/claude/caie/cover_frame.jpg" style="left:0;top:0;width:1080px;height:1920px;object-fit:cover">'+GR.replace('640px','900px')+f'<img class="ab" src="file://{A}/logo-crema.png" style="left:72px;top:262px;width:130px"><div class="ab" style="left:72px;right:72px;top:380px;{SH}"><div class="k" style="color:{YEL};margin-bottom:18px">CAIE × B44 · 12 de diciembre</div><div class="t" style="font-size:100px">Primer aniversario de CAIE.</div></div>',BLK,CRM,1080,1920),'/home/claude/caie/cover.jpg')
print('ok')
