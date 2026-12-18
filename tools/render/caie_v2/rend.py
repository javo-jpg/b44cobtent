import sys, os, shutil
from playwright.sync_api import sync_playwright
ts=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto('file:///home/claude/caie2/ov.html'); pg.wait_for_timeout(1500)
    frames=ts if ts else [i/30 for i in range(int(46.5*30))]
    blank=None
    for i,t in enumerate(frames):
        vis=pg.evaluate(f'render({t})')
        fn=f'{out}/{i:04d}.png' if not ts else f'{out}/t{t:05.2f}.png'
        if not vis and not ts:
            if blank is None:
                pg.screenshot(path=fn,omit_background=True); blank=fn
            else: shutil.copy(blank,fn)
            continue
        pg.screenshot(path=fn,omit_background=True)
    b.close()
