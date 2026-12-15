import json
N='2026-11/v2/stories/'; V='2026-11/v2/v5/'; D='2026-12/stories/'
S=[('01','12:30',D+'S_dic.jpg','Diciembre · aparta tu fecha'),('02','12:30',N+'UGC.jpg','Mándanos tu proyecto'),('03','12:30',D+'S_chim.jpg','Casa Roja · chimenea'),
('04','12:30',N+'W2_a.jpg','Casa Verde'),('05','12:30',V+'DPX_st.jpg','Daypass · todo B44 por $1,500'),('06','12:30',D+'S_h_abr1.jpg','Hecho en B44 · abril'),
('07','09:00',V+'DP_hoy.jpg','Daypass · hoy'),('08','12:30',D+'S_h_abr2.jpg','Hecho en B44 · abril 2'),('09','12:30',N+'PK_a.jpg','Paquetes con equipo'),
('10','12:30',N+'W4_b.jpg','Equipo en renta'),('11','12:30',N+'W_garza.jpg','Foro Garza'),('12','12:30',V+'DP_b.jpg','Daypass · cómo funciona'),
('13','12:30',D+'S_h_may.jpg','Hecho en B44 · mayo'),('14','09:00',V+'DP_hoy.jpg','Daypass · hoy'),('15','12:30',N+'W1_b.jpg','Reserva en 5 minutos'),
('16','12:30',D+'S_h_jun.jpg','Hecho en B44 · jun–ago'),('17','12:30',N+'W4_a.jpg','Jardín'),('18','12:30',D+'S_enero.jpg','Enero abierto'),
('19','12:30',N+'W_marte.jpg','Sala Marte'),('20','12:30',D+'S_h_sep.jpg','Hecho en B44 · septiembre'),('21','09:00',V+'DP_hoy.jpg','Daypass · hoy'),
('22','12:30',N+'W3_b.jpg','Scouting gratis'),('23','12:30',D+'S_h_oct.jpg','Hecho en B44 · octubre'),('24','12:30',D+'S_fiestas.jpg','Felices fiestas'),
('25','11:00',D+'S_fiestas.jpg','Felices fiestas'),('26','12:30',N+'PK_b.jpg','Paquete o membresía'),('27','12:30',D+'S_enero.jpg','Enero abierto'),
('28','12:30',D+'S_dp4.jpg','Daypass 4 de enero'),('29','12:30',D+'S_sv.jpg','San Valentín'),('30','12:30',N+'UGC.jpg','Mándanos tu proyecto'),('31','12:30',D+'S_gracias.jpg','Gracias 2026')]
json.dump(S,open('stories.json','w'),ensure_ascii=False)
m=json.load(open('manifest.json'))
dn=['Lun','Mar','Mié','Jue','Vie','Sáb','Dom']
import datetime
rows=[]
for p in m:
    d=datetime.date.fromisoformat(p['date']); ch='Instagram + Facebook + TikTok'+(' + LinkedIn' if p['li'] else '')
    folder=p['files'][0].split('b44cobtent/')[1].rsplit('/',1)[0]
    rows.append((p['date'],f"{dn[d.weekday()]} {d.day}",p['time'],p['id'],('Reel · ' if p['kind']=='reel' else '')+ch,p['tt']+(' · BORRADOR' if p['draft'] else ''),folder))
for day,t,path,lab in S:
    d=datetime.date(2026,12,int(day)); rows.append((d.isoformat(),f"{dn[d.weekday()]} {d.day}",t,'STORY','Instagram + Facebook Stories',lab,path.rsplit('/',1)[0]))
rows.sort()
with open('/home/claude/b44cobtent/calendario.csv','a') as f:
    for r in rows: f.write(','.join(x.replace(',',' ') for x in r)+'\n')
print(len(rows))
