import sys; sys.path.insert(0,'/home/claude/dic')
from g import *
from content import H
OUT='/home/claude/b44cobtent/2026-12'
def overlay(body):
    return BASE % (A,1080,1920,'transparent',CRM,body)
with R() as r:
    pg=r.b.new_page(viewport={'width':1080,'height':1920})
    def tshot(h,out):
        pathlib.Path('/home/claude/dic/_t.html').write_text(h,encoding='utf-8'); pg.goto('file:///home/claude/dic/_t.html'); pg.wait_for_timeout(200); pg.screenshot(path=out,omit_background=True)
    # R08 overlay: kicker top, credit bottom (outside face zone)
    sh='text-shadow:0 2px 12px rgba(0,0,0,.6)'
    tshot(overlay(f'<img class="ab" src="file://{A}/logo-crema.png" style="left:72px;top:250px;width:120px"><div class="k ab" style="left:72px;top:330px;color:{YEL};{sh}">Hecho en B44 · marzo 2026</div><div class="ab" style="left:72px;right:200px;top:1300px;font-size:32px;line-height:1.3;{sh}">Back de fotos de @flamencocamila</div>'),'/home/claude/dic/reels/r08_ov.png')
    r.shot(story('Hecho en B44', '¿Produjiste algo aquí?', 'Mándanos tu proyecto por DM y lo agregamos, con todos sus créditos.', theme='yel'),'/home/claude/dic/reels/end_ugc.jpg')
    # R09 frames
    seq=[('biguroo1','@biguroo'),('alexia','@alexiaraptis × @e.wlassow'),('lerin1','@lerinestudio'),('irene','@ireneesser × @pacodiaz'),('eva','@seksiboy × @e.wlassow'),('kim1','@kimshantal × @jorge_pv'),('kenji','@kenjimusica × @trebelmx'),('lerin2','@lerinestudio'),('dania','@dania.mndz'),('kim2','@kimshantal'),('timb1','@timberland_mx'),('gali2','@raquelorozcog × @galileamontijo'),('ssoto','@ssoto__weddings'),('cung','@cungmyphan × @niqolemv'),('elle1','@elle_mexico × @claudiaalvarezo'),('cardin1','Pierre Cardin F/W26'),('tary','@elhoy.wav'),('volt','@lehommemexico × @jorge_pv'),('amelia','@amelia.fotografa'),('rodrigo','@emmanuelpalomares × @rodrigoaalcantara')]
    for i,(k,c) in enumerate(seq):
        b=f'<img class="ab" src="file://{A}/logo-crema.png" style="left:72px;top:250px;width:110px"><div class="k ab" style="right:72px;top:262px;color:{YEL}">Hecho en B44 · 2026</div>'+contain(H[k],72,340,936,1000)+f'<div class="ab" style="left:72px;right:72px;top:1356px;font-size:28px;text-align:center">{e(c)}</div>'
        r.shot(page(b,BLK,CRM,1080,1920),f'/home/claude/dic/reels/r09_{i:02d}.jpg')
    r.shot(story('Hecho en B44 · 2026', 'Lo que se hizo aquí.', 'Portadas, campañas, pasarelas y videoclips. Gracias a cada equipo.', theme='blk'),'/home/claude/dic/reels/r09_title.jpg')
    # covers
    r.shot(story('Hecho en B44 · marzo 2026','Back de fotos.','',theme='blk',img='/home/claude/dic/reels/r08_frame.jpg',img_h=820,contain_img=True,credit='@flamencocamila'),f'{OUT}/12-02_R08/R08_portada.jpg')
    r.shot(story('Hecho en B44','2026 en B44.','Portadas, campañas, pasarelas y videoclips.',theme='yel'),f'{OUT}/12-27_R09/R09_portada.jpg')
print('ok')
