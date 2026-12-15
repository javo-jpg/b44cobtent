"""B44 renderer: HTML templates -> JPG via Playwright."""
import os, html, pathlib
from playwright.sync_api import sync_playwright

A = '/home/claude/dic/a'
SRC = '/home/claude/dic/src'
BLK, CRM, YEL = '#1D1D1B', '#EFEBE0', '#E3C93B'

def u(p):
    if p.startswith('/'):
        return 'file://' + p
    for d in ('sp', 'tg', 'rp'):
        q = f'{SRC}/{d}/{p}'
        if os.path.exists(q):
            return 'file://' + q
    raise FileNotFoundError(p)

def e(s):
    return html.escape(s).replace('\n', '<br>')

BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Everett;src:url(file://%s/Everett-Regular.otf)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:%dpx;height:%dpx;overflow:hidden;font-family:Everett,Montserrat,sans-serif;position:relative}
.t{font-family:Montserrat;font-weight:900;text-transform:uppercase;letter-spacing:-.01em;line-height:.95}
.k{font-family:Montserrat;font-weight:600;font-size:21px;letter-spacing:.22em;text-transform:uppercase}
.ab{position:absolute}
.ph{position:absolute;background-size:cover;background-position:center}
.row{display:flex;justify-content:space-between;align-items:baseline;border-top:1.5px solid currentColor;padding:20px 0;font-size:30px}
.row b{font-family:Montserrat;font-weight:800}
.cta{position:absolute;left:96px;right:96px;height:84px;display:flex;align-items:center;justify-content:center;font-size:30px}
</style></head><body style="background:%s;color:%s">%s</body></html>"""

def page(body, bg=BLK, fg=CRM, w=1080, h=1350):
    return BASE % (A, w, h, bg, fg, body)

def logo(c='crema', x=96, y=90, w=150):
    return f'<img class="ab" src="file://{A}/logo-{c}.png" style="left:{x}px;top:{y}px;width:{w}px">'

def ph(img, x, y, w, h, pos='center', extra=''):
    return f'<div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({u(img)});background-position:{pos};{extra}"></div>'

def contain(img, x, y, w, h):
    return f'<img class="ab" src="{u(img)}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:contain">'

def rows(items, size=30, col=None):
    s = ''.join(f'<div class="row" style="font-size:{size}px"><span>{e(a)}</span><b{f" style=color:{col}" if col else ""}>{e(b)}</b></div>' for a, b in items)
    return s

# ---------- POST TEMPLATES (1080x1350) ----------

def revista(img, kicker, title, sub='', pos='center', tsize=112, lc='crema'):
    """Full-bleed space photo, title bottom on gradient. Spaces only (no faces)."""
    b = ph(img, 0, 0, 1080, 1350, pos)
    b += '<div class="ab" style="left:0;top:0;width:1080px;height:1350px;background:linear-gradient(180deg,rgba(29,29,27,.55) 0%,rgba(29,29,27,0) 22%,rgba(29,29,27,0) 52%,rgba(29,29,27,.92) 100%)"></div>'
    b += logo(lc)
    b += f'<div class="ab" style="left:96px;right:96px;bottom:110px"><div class="k" style="color:{YEL};margin-bottom:26px">{e(kicker)}</div><div class="t" style="font-size:{tsize}px">{e(title)}</div>'
    if sub:
        b += f'<div style="font-size:34px;margin-top:28px;line-height:1.3;max-width:820px">{e(sub)}</div>'
    b += '</div>'
    return page(b)

def marco(img, kicker, title, sub='', bg=CRM, fg=BLK, pos='center', lc='negro', ph_h=860):
    """Framed photo top, text below."""
    b = logo(lc, 96, 70, 120) + f'<div class="k ab" style="right:96px;top:84px">{e(kicker)}</div>'
    b += ph(img, 96, 170, 888, ph_h, pos)
    b += f'<div class="ab" style="left:96px;right:96px;top:{170+ph_h+48}px"><div class="t" style="font-size:84px">{e(title)}</div>'
    if sub:
        b += f'<div style="font-size:30px;margin-top:20px;line-height:1.3">{e(sub)}</div>'
    b += '</div>'
    return page(b, bg, fg)

def split(img, kicker, title, body='', rws=None, side='left', pos='center', bg=BLK, fg=CRM, acc=YEL):
    """Half photo, half text."""
    px = 0 if side == 'left' else 540
    tx = 600 if side == 'left' else 72
    b = ph(img, px, 0, 540, 1350, pos)
    b += logo('crema' if bg == BLK else 'negro', tx, 90, 120)
    b += f'<div class="ab" style="left:{tx}px;width:410px;bottom:110px"><div class="k" style="color:{acc};margin-bottom:22px;font-size:18px">{e(kicker)}</div><div class="t" style="font-size:66px">{e(title)}</div>'
    if body:
        b += f'<div style="font-size:27px;margin-top:22px;line-height:1.32">{e(body)}</div>'
    if rws:
        b += f'<div style="margin-top:26px">{rows(rws, 25)}</div>'
    b += '</div>'
    return page(b, bg, fg)

def texto(kicker, title, body='', rws=None, cta='', theme='yel', tsize=104, foot=''):
    bg, fg, lc, acc = {'yel': (YEL, BLK, 'negro', BLK), 'crm': (CRM, BLK, 'negro', BLK), 'blk': (BLK, CRM, 'crema', YEL)}[theme]
    b = logo(lc)
    b += f'<div class="ab" style="left:96px;right:96px;top:300px"><div class="k" style="color:{acc};margin-bottom:28px">{e(kicker)}</div><div class="t" style="font-size:{tsize}px">{e(title)}</div>'
    if body:
        b += f'<div style="font-size:34px;margin-top:34px;line-height:1.32">{e(body)}</div>'
    if rws:
        b += f'<div style="margin-top:44px">{rows(rws)}</div>'
    b += '</div>'
    if cta:
        cb, cf = (BLK, CRM) if theme != 'blk' else (YEL, BLK)
        b += f'<div class="cta" style="bottom:110px;background:{cb};color:{cf}">{e(cta)}</div>'
    if foot:
        b += f'<div class="ab" style="left:96px;bottom:60px;font-size:22px;opacity:.75">{e(foot)}</div>'
    return page(b, bg, fg)

def pasos(kicker, title, steps, theme='crm', cta=''):
    bg, fg, lc = {'crm': (CRM, BLK, 'negro'), 'blk': (BLK, CRM, 'crema'), 'yel': (YEL, BLK, 'negro')}[theme]
    b = logo(lc) + f'<div class="ab" style="left:96px;right:96px;top:240px"><div class="k" style="margin-bottom:24px">{e(kicker)}</div><div class="t" style="font-size:86px">{e(title)}</div></div>'
    y = 560
    for i, (h, t) in enumerate(steps, 1):
        b += f'<div class="ab" style="left:96px;right:96px;top:{y}px;display:flex;gap:40px;border-top:1.5px solid {fg};padding-top:26px"><div class="t" style="font-size:72px;width:120px;color:{YEL if theme=="blk" else fg}">{i:02d}</div><div><div style="font-family:Montserrat;font-weight:800;font-size:34px">{e(h)}</div><div style="font-size:28px;margin-top:8px;line-height:1.3">{e(t)}</div></div></div>'
        y += 190
    if cta:
        cb, cf = (BLK, CRM) if theme != 'blk' else (YEL, BLK)
        b += f'<div class="cta" style="bottom:100px;background:{cb};color:{cf}">{e(cta)}</div>'
    return page(b, bg, fg)

def mosaico(imgs, kicker, title, theme='blk', poss=None):
    """2x2 space mosaic top, title bottom."""
    bg, fg, lc = (BLK, CRM, 'crema') if theme == 'blk' else (CRM, BLK, 'negro')
    poss = poss or ['center'] * 4
    b = ''
    W, H, g = 441, 400, 6
    for i, im in enumerate(imgs[:4]):
        x = 96 + (i % 2) * (W + g); y = 96 + (i // 2) * (H + g)
        b += ph(im, x, y, W, H, poss[i])
    b += f'<div class="ab" style="left:96px;right:96px;top:990px"><div class="k" style="color:{YEL if theme=="blk" else fg};margin-bottom:20px">{e(kicker)}</div><div class="t" style="font-size:88px">{e(title)}</div></div>'
    b += logo(lc, 834, 1196, 150)
    return page(b, bg, fg)

def hecho(img, kicker, credit, theme='blk', n=''):
    """Creator image contained (never cropped), credit below. No text over the image."""
    bg, fg, lc = (BLK, CRM, 'crema') if theme == 'blk' else (CRM, BLK, 'negro')
    b = contain(img, 72, 72, 936, 1056)
    b += f'<div class="ab" style="left:96px;right:300px;top:1166px"><div class="k" style="font-size:18px;color:{YEL if theme=="blk" else fg};margin-bottom:12px">{e(kicker)}</div><div style="font-size:25px;line-height:1.32">{e(credit)}</div></div>'
    b += logo(lc, 864, 1190, 120)
    return page(b, bg, fg)

def hecho_portada(imgs, title, kicker, theme='crm', layout='tri'):
    """Cover for Hecho carousels: creator images contained side by side, title in its own band."""
    bg, fg, lc = (CRM, BLK, 'negro') if theme == 'crm' else (BLK, CRM, 'crema')
    b = ''
    if layout == 'tri':  # title top, one big + two stacked
        b += logo(lc) + f'<div class="ab" style="left:96px;right:96px;top:200px"><div class="k" style="margin-bottom:22px">{e(kicker)}</div><div class="t" style="font-size:110px">{e(title)}</div></div>'
        b += contain(imgs[0], 72, 520, 560, 760)
        b += contain(imgs[1], 652, 520, 356, 370)
        b += contain(imgs[2], 652, 910, 356, 370)
    elif layout == 'duo':  # 2 images top, title bottom
        for i, im in enumerate(imgs[:2]):
            b += contain(im, 72 + i * 474, 72, 462, 820)
        b += f'<div class="ab" style="left:96px;right:96px;top:950px"><div class="k" style="margin-bottom:20px;color:{YEL if theme=="blk" else fg}">{e(kicker)}</div><div class="t" style="font-size:104px">{e(title)}</div></div>' + logo(lc, 864, 1210, 120)
    elif layout == 'uno':  # one image left, vertical text right
        b += contain(imgs[0], 72, 72, 640, 1206)
        b += f'<div class="ab" style="left:760px;width:240px;top:96px"><div class="k" style="font-size:18px;line-height:1.6;color:{YEL if theme=="blk" else fg}">{e(kicker)}</div></div>'
        b += f'<div class="ab t" style="left:760px;width:260px;bottom:220px;font-size:62px">{e(title)}</div>' + logo(lc, 760, 1190, 120)
    return page(b, bg, fg)

def cuadro(imgs, kicker, title, theme='blk'):
    """3x3 grid of creator images contained in cells (year recap)."""
    bg, fg, lc = (BLK, CRM, 'crema') if theme == 'blk' else (CRM, BLK, 'negro')
    b = ''
    W, H = 300, 300
    for i, im in enumerate(imgs[:9]):
        x = 72 + (i % 3) * 318; y = 72 + (i // 3) * 318
        b += f'<div class="ab" style="left:{x}px;top:{y}px;width:{W}px;height:{H}px;background:rgba(127,127,127,.12)"></div>' + contain(im, x, y, W, H)
    b += f'<div class="ab" style="left:96px;right:300px;top:1060px"><div class="k" style="color:{YEL if theme=="blk" else fg};margin-bottom:18px">{e(kicker)}</div><div class="t" style="font-size:78px">{e(title)}</div></div>' + logo(lc, 864, 1210, 120)
    return page(b, bg, fg)

def centro(img, kicker, title, sub='', theme='crm', pos='center'):
    bg, fg, lc = {'crm': (CRM, BLK, 'negro'), 'blk': (BLK, CRM, 'crema'), 'yel': (YEL, BLK, 'negro')}[theme]
    b = f'<div class="ab" style="left:0;right:0;top:150px;text-align:center"><img src="file://{A}/logo-{lc}.png" style="width:170px"></div>'
    b += ph(img, 240, 300, 600, 620, pos)
    b += f'<div class="ab" style="left:96px;right:96px;top:980px;text-align:center"><div class="k" style="margin-bottom:20px">{e(kicker)}</div><div class="t" style="font-size:80px">{e(title)}</div>'
    if sub:
        b += f'<div style="font-size:28px;margin-top:20px;line-height:1.3">{e(sub)}</div>'
    b += '</div>'
    return page(b, bg, fg)

# ---------- STORIES (1080x1920) ----------

def story(kicker, title, body='', rws=None, cta='', theme='blk', img=None, pos='center', img_h=760, contain_img=False, credit=''):
    bg, fg, lc, acc = {'yel': (YEL, BLK, 'negro', BLK), 'crm': (CRM, BLK, 'negro', BLK), 'blk': (BLK, CRM, 'crema', YEL)}[theme]
    b = logo(lc, 72, 250, 140)
    top = 640
    if img:
        if contain_img:
            b += contain(img, 72, 400, 936, img_h)
        else:
            b += ph(img, 72, 400, 936, img_h, pos)
        if credit:
            b += f'<div class="ab" style="left:72px;top:{400+img_h+14}px;font-size:22px;opacity:.8">{e(credit)}</div>'
        top = 400 + img_h + (80 if credit else 50)
    b += f'<div class="ab" style="left:72px;right:72px;top:{top}px"><div class="k" style="color:{acc};margin-bottom:22px">{e(kicker)}</div><div class="t" style="font-size:{86 if img else 110}px">{e(title)}</div>'
    if body:
        b += f'<div style="font-size:33px;margin-top:26px;line-height:1.32">{e(body)}</div>'
    if rws:
        b += f'<div style="margin-top:30px">{rows(rws, 30)}</div>'
    b += '</div>'
    if cta:
        cb, cf = (BLK, CRM) if theme != 'blk' else (YEL, BLK)
        b += f'<div class="cta" style="left:72px;right:72px;top:1480px;background:{cb};color:{cf}">{e(cta)}</div>'
    return page(b, bg, fg, 1080, 1920)

def story_full(img, kicker, title, body='', cta='', pos='center', price=None):
    """Full-bleed space photo story (no faces)."""
    b = ph(img, 0, 0, 1080, 1920, pos)
    b += '<div class="ab" style="left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,rgba(29,29,27,.5) 0%,rgba(29,29,27,0) 22%,rgba(29,29,27,0) 45%,rgba(29,29,27,.95) 72%)"></div>'
    b += logo('crema', 72, 250, 140)
    b += f'<div class="ab" style="left:72px;right:72px;bottom:560px"><div class="k" style="color:{YEL};margin-bottom:22px">{e(kicker)}</div><div class="t" style="font-size:104px">{e(title)}</div>'
    if body:
        b += f'<div style="font-size:33px;margin-top:24px;line-height:1.32">{e(body)}</div>'
    b += '</div>'
    if cta:
        b += f'<div class="cta" style="left:72px;right:72px;top:1480px;background:{YEL};color:{BLK}">{e(cta)}</div>'
    return page(b, BLK, CRM, 1080, 1920)

# ---------- RENDER ----------
class R:
    def __enter__(self):
        self.p = sync_playwright().start(); self.b = self.p.chromium.launch(); return self
    def __exit__(self, *a):
        self.b.close(); self.p.stop()
    def shot(self, htmls, out):
        w = 1080; h = 1920 if 'height:1920px' in htmls[:3000] or 'width:1080px;height:1920px' in htmls else 1350
        h = 1920 if 'body{width:1080px;height:1920px' in htmls else 1350
        pg = self.b.new_page(viewport={'width': w, 'height': h})
        tmp = '/home/claude/dic/_t.html'; pathlib.Path(tmp).write_text(htmls, encoding='utf-8')
        pg.goto('file://' + tmp); pg.wait_for_timeout(250)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        pg.screenshot(path=out, type='jpeg', quality=92); pg.close()
