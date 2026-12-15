import json,sys
sys.path.insert(0,'/home/claude/dic')
from content import FOOT,HT
m=json.load(open('manifest.json'))
O='/home/claude/b44cobtent/2026-12'
m.append(dict(id='R08',date='2026-12-02',time='14:30',kind='reel',draft=False,tt='Back de fotos hecho en B44',
 files=[f'{O}/12-02_R08/R08_Hecho-back-de-fotos.mp4'],cover=f'{O}/12-02_R08/R08_portada.jpg',
 ig=f'Hecho en B44 · marzo 2026\n\nBack de fotos de @flamencocamila para el lanzamiento de “Bipolar” con @kivamusic.\nCon @0smani · @stefanovieni · @thehumano.mx · @marea.create\n\n{FOOT}\n\n{HT} #detrasdecamara #backstage',
 li='Detrás de cámara en B44: el back de fotos de Flamenco Camila para el lanzamiento de “Bipolar”, con Kiva Music.\n\nMúsicos, fotógrafos y marcas producen aquí cada semana. Todo el contenido pertenece a sus autores. Si produjiste algo en B44, mándanos tu proyecto y lo compartimos con todos sus créditos.'))
m.append(dict(id='R09',date='2026-12-27',time='14:30',kind='reel',draft=False,tt='2026 en B44 en 20 segundos',li=None,
 files=[f'{O}/12-27_R09/R09_2026-en-B44.mp4'],cover=f'{O}/12-27_R09/R09_portada.jpg',
 ig=f'2026 en B44: portadas, campañas, pasarelas y videoclips, en 20 segundos.\n\n@biguroo · @alexiaraptis · @e.wlassow · @lerinestudio · @ireneesser · @pacodiaz · @seksiboy · @kimshantal · @jorge_pv · @kenjimusica · @trebelmx · @dania.mndz · @timberland_mx · @raquelorozcog · @galileamontijo · @ssoto__weddings · @cungmyphan · @niqolemv · @elle_mexico · @claudiaalvarezo · @pierrecardin · @elhoy.wav · @lehommemexico · @amelia.fotografa · @emmanuelpalomares · @rodrigoaalcantara\n\n{FOOT}\n\n{HT}\n\nMúsica: “The Plan” (Instrumental) · Heyson · Epidemic Sound'))
m.sort(key=lambda x:x['date'])
for p in m:
    d=p['files'][0].rsplit('/',1)[0]
    t=f"{p['date']} {p['time']} · {p['id']}{' · BORRADOR (falta confirmar)' if p['draft'] else ''}\n\nINSTAGRAM / FACEBOOK / TIKTOK\n{p['ig']}\n"
    if p['li']: t+=f"\n\nLINKEDIN\n{p['li']}\n"
    open(f'{d}/copy.txt','w').write(t)
json.dump(m,open('manifest.json','w'),ensure_ascii=False,indent=1)
print(len(m))
