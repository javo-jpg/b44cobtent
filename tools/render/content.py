from g import *

T = lambda n: n  # filenames resolved by u()
# creator images
tg = {
 'biguroo1': 't26_079_2026-04-05_biguroo_DWu3ogMDEcW.jpg',
 'alexia': 't26_080_2026-04-07_alexiaraptis_DW1kAavDj5R.jpg',
 'lerin1': 't26_081_2026-04-12_lerinestudio_DXCzbXgEeV9.jpg',
 'irene_bts': 't26_082_2026-04-13_karianamua_DXFSD7njosu.jpg',
 'systema': 't26_084_2026-04-13_systemalabel_DXDdSbQkYPe.jpg',
 'irene': 't26_085_2026-04-14_karianamua_DXID8g-gfoy.jpg',
 'ewl1': 't26_088_2026-04-21_ewlassow_DXaZpCoDYIb.jpg',
 'eva': 't26_089_2026-04-21_seksiboy_DXZt4gJkdy9.jpg',
 'biguroo2': 't26_091_2026-04-25_biguroo_DXjA2Vflkux.jpg',
 'aby': 't26_092_2026-04-28_abyglam_DXqYRZgoA_p.jpg',
 'kim1': 't26_093_2026-04-30_enricobompani_DXvUCIvDnD4.jpg',
 'kenji': 't26_095_2026-05-02_kenjimusica_DX0RDHYkUn4.jpg',
 'moes1': 't26_096_2026-05-04_moesgenmusic_DX727-hsDaK.jpg',
 'lerin2': 't26_097_2026-05-06_lerinestudio_DYAmLToEZ4H.jpg',
 'moes2': 't26_098_2026-05-08_moesgenmusic_DYFbHEtBjKT.jpg',
 'nathalie': 'hechoenb44_66_nathalierozo_DYIHi5MgIxi.jpg',
 'dania': 't26_099_2026-05-10_daniamndz_DYI6xtuyxc3.jpg',
 'kim2': 't26_102_2026-05-16_kimshantal_DYYaFYqkXOp.jpg',
 'kim3': 't26_103_2026-05-18_kimshantal_DYfnShFEfST.jpg',
 'mcd': 'hechoenb44_84_mcdonaldsmx_DaEGXyNiAfh.jpg',
 'timb1': 'hechoenb44_35_timberlandmx_DbuVKxuFq1d.jpg',
 'gali1': 'hechoenb44_83_estilodf_DcaD0TvlgEZ.jpg',
 'elver': 'hechoenb44_79_elverumcito_Dce3oX7uGhP.jpg',
 'timb2': 'hechoenb44_35_timberlandmx_DcfRxKxlmHH.jpg',
 'gali2': 'hechoenb44_83_trendsetterdigitalmx_DchXcKrluqS.jpg',
 'ssoto': 'hechoenb44_76_ssotoweddings_DcwgLUShwEV.jpg',
 'cung': 'hechoenb44_66_cungmyphan_DdCLIMbjQVS.jpg',
 'elle1': 'hechoenb44_56_c13agency_DdRhK8vxWQF.jpg',
 'elle2': 'hechoenb44_56_c13agency_DdSefe_kUdR.jpg',
 'cardin1': 'hechoenb44_39_pacolinaress_Ddrq0Fvn0b1.jpg',
 'cardin2': 'hechoenb44_34_jorgetirado_DduD-aNEbpX.jpg',
 'tary': 'hechoenb44_13_tarydeluna_DeAdkboj6dQ.jpg',
 'lasso': 'hechoenb44_12_lassomusica_DeFFNJ0kf_o.jpg',
 'volt': 'hechoenb44_09_voltmodels_DeITcYCnIve.jpg',
 'editorial': 'hechoenb44_20_amvarrp_DeI5DCOjtM5.jpg',
 'iris': 'hechoenb44_48_irisaxalcofashionphotography_DeM0eHrFvVk.jpg',
 'amelia': 'hechoenb44_48_ameliafotografa_DeQbmuggPWD.jpg',
 'rodrigo': 'hechoenb44_20_rodrigoaalcantara_DeaGrzIFIaE.jpg',
}
H = tg
FOOT = 'Todo el contenido pertenece a sus autores.\n¿Produjiste algo en B44? Mándanos tu proyecto por DM y lo agregamos.'
HT = '#hechoenb44 #fotografiacdmx #estudiofotograficocdmx'

# space photos
CH1, CH2, CH3, CH4, CH5, CH6 = 'ROJA-CHIMENEA__IMG_9107_2.jpg', 'ROJA-CHIMENEA__B44_-80.jpg', 'ROJA-CHIMENEA__IMG_9142.jpg', 'ROJA-CHIMENEA__B44_-79.jpg', 'ROJA-CHIMENEA__IMG_9108_2.jpg', 'ROJA-CHIMENEA__IMG_9144_2.jpg'

def hecho_set(kicker, items, theme):
    out = []
    for i, (k, cred) in enumerate(items):
        out.append(hecho(H[k], kicker, cred, theme if i % 2 == 0 else ('crm' if theme == 'blk' else 'blk')))
    return out

P = []  # pieces: dict(id,date,time,kind,slides,ig,li,draft,tt)

def add(**kw):
    kw.setdefault('li', None); kw.setdefault('draft', False); kw.setdefault('kind', 'post')
    P.append(kw)

# ---------- 1 TUE ----------
add(id='D01', date='2026-12-01', time='19:10', tt='Aparta tu fecha de diciembre en B44',
 slides=[
  revista('VERDE-ESTUDIO2__IMG_9113_2.jpg', 'Diciembre en B44', 'Aparta tu fecha en 5 minutos.', 'Producciones de fin de año, contenido de temporada y books.'),
  pasos('Cómo reservar', 'Tres pasos.', [
     ('Elige tu espacio', 'Casa Verde, Casa Roja, Foro Garza, Jardín o Sala Marte.'),
     ('Elige fecha y horario', 'Ves la disponibilidad real en b44.studio/espacios.'),
     ('Paga en línea', 'Te llega la confirmación por correo. Solo llegas a producir.')], 'crm', 'Reserva en b44.studio/espacios'),
  texto('¿Quieres verlo antes?', 'Scouting gratis.', 'Una hora para recorrer los espacios antes de reservar. Agéndalo en b44.studio/scouting con 24 h de anticipación.', theme='blk', cta='Agenda en b44.studio/scouting'),
 ],
 ig='Diciembre se llena rápido. Aparta tu fecha en 5 minutos:\n\n1. Elige tu espacio: Casa Verde, Casa Roja, Foro Garza, Jardín o Sala Marte.\n2. Elige fecha y horario con la disponibilidad real.\n3. Paga en línea y te llega la confirmación por correo.\n\n¿Quieres conocerlo antes? El scouting es gratis: b44.studio/scouting\n\nReserva en b44.studio/espacios\n\n#estudiofotograficocdmx #rentadeestudio #fotografiacdmx #b44studio')

# ---------- 3 THU ----------
add(id='D02', date='2026-12-03', time='19:10', tt='Sesiones junto a la chimenea en Casa Roja',
 slides=[
  split(CH4, 'Casa Roja · temporada', 'Sesiones junto a la chimenea.', 'Retratos de fin de año, contenido de temporada y books con luz de ventana.', [('5 horas', '$3,500'), ('10 horas', '$6,000')], 'left', '90% center'),
  revista(CH2, 'Chimenea · tina · luz de ventana', 'Casa Roja.', '', 'center', 120),
  marco(CH3, 'b44.studio/espacios', 'Aparta tu fecha.', 'Casa Roja, 5 horas por $3,500.', CRM, BLK, 'center'),
 ],
 ig='Casa Roja en diciembre: chimenea, tina y luz de ventana para retratos de fin de año, contenido de temporada y books.\n\n5 horas · $3,500\n10 horas · $6,000\n\nReserva en b44.studio/espacios\n\n#sesiondefotos #retratocdmx #estudiofotograficocdmx #b44studio')

# ---------- 4 FRI ----------
add(id='D03', date='2026-12-04', time='19:10', tt='Ficha de set: Casa Verde',
 slides=[
  mosaico(['VERDE-FORO__DSC08016.jpg', 'VERDE-ESTUDIO2__IMG_9113_2.jpg', 'VERDE-ESTUDIO2__B44_-28.jpg', 'VERDE__IMG_9307.jpg'], 'Ficha de set · 01', 'Casa Verde.'),
  texto('Ficha de set · Casa Verde', 'Los datos.', rws=[('Foro', 'Ciclorama 4 × 4.5 × 7 m'), ('Estudio 2', 'Luz natural'), ('Incluye', 'Ciclorama y kit de luz'), ('5 horas', '$3,500'), ('10 horas', '$6,000')], theme='crm', tsize=96, cta='Reserva en b44.studio/espacios'),
  revista('VERDE-FORO__DSC08021.jpg', 'El foro', 'Ciclorama blanco.', 'Para producto, moda, retrato y contenido de marca.'),
  revista('VERDE-ESTUDIO2__IMG_9112_2.jpg', 'Estudio 2', 'Luz de ventana.', 'Vigas de madera, sala y ventanales para escenas de casa.'),
 ],
 ig='Ficha de set · Casa Verde\n\nForo con ciclorama blanco de 4 × 4.5 × 7 m\nEstudio 2 con luz natural\nIncluye ciclorama y kit de luz\n\n5 horas · $3,500\n10 horas · $6,000\n\nGuárdala para tu próxima producción. Reserva en b44.studio/espacios\n\n#ciclorama #estudiofotograficocdmx #rentadeestudio #b44studio',
 li='Ficha de set: Casa Verde, en B44.\n\n• Foro con ciclorama blanco de 4 × 4.5 × 7 m\n• Estudio 2 con luz natural\n• Ciclorama y kit de luz incluidos\n\n5 horas por $3,500 · 10 horas por $6,000.\n\nPara producto, moda, retrato y contenido de marca. Disponibilidad real y pago en línea: b44.studio/espacios')

# ---------- 5 SAT (DRAFT) ----------
add(id='D04', date='2026-12-05', time='13:10', draft=True, tt='Tu fiesta de fin de año en B44',
 slides=[
  revista('JARDIN__64.jpg', 'Fin de año en B44', 'Tu posada aquí.', 'Jardín, Sala Marte y Casa Verde para el cierre de año de tu equipo.'),
  texto('Fiestas de empresa', '¿Cuántos son?', 'Cuéntanos la fecha y el número de invitados y te mandamos la propuesta.', theme='yel', cta='DM o WhatsApp 55 3522 3320'),
 ],
 ig='Cierra el año con tu equipo en B44: Jardín, Sala Marte y Casa Verde para tu posada o fiesta de fin de año.\n\nCuéntanos la fecha y el número de invitados y te mandamos la propuesta.\nDM o WhatsApp 55 3522 3320\n\n#posada #fiestadefindeaño #eventoscdmx #b44studio')

# ---------- 6 SUN · Hecho abril 1 ----------
k = 'Hecho en B44 · abril 2026'
add(id='D05', date='2026-12-06', time='13:10', tt='Hecho en B44 · abril 2026',
 slides=[hecho_portada([H['biguroo1'], H['lerin1'], H['irene']], 'Hecho en B44.', 'Abril 2026 · parte 1', 'crm', 'tri')] + hecho_set(k, [
  ('biguroo1', '@biguroo · Modelo @gg.santander · Asesora técnica @trejolucero'),
  ('alexia', 'Test shoot de @alexiaraptis · Foto y estilismo con @e.wlassow · Pelo @ita_hair_'),
  ('lerin1', '“Fascinante” · @lerinestudio'),
  ('systema', 'Sofi, Mau & César para @systema.label'),
  ('irene_bts', 'Detrás de cámara: @ireneesser con @pacodiaz · Video @fernandorezap'),
  ('irene', '@ireneesser · Foto @pacodiaz · Producción @anandreoni · Pelo @alexarizmendyhairstyle · Maquillaje @karianamua · Styling @justsusarrey'),
 ], 'blk'),
 ig=f'Hecho en B44 · abril 2026 (parte 1)\n\n1. @biguroo con @gg.santander · Asesora técnica @trejolucero\n2. Test shoot de @alexiaraptis con @e.wlassow · Pelo @ita_hair_\n3. “Fascinante” de @lerinestudio\n4. Sofi, Mau & César para @systema.label\n5 y 6. @ireneesser fotografiada por @pacodiaz · Producción @anandreoni · Video @fernandorezap · Digi tech @diegohdzauza · Pelo @alexarizmendyhairstyle · Maquillaje @karianamua · Styling @justsusarrey\n\n{FOOT}\n\n{HT}')

# ---------- 7 MON · Daypass ----------
add(id='D06', date='2026-12-07', time='13:00', tt='Todo B44 un lunes por $1,500',
 slides=[
  split('VERDE-FORO__DSC08026.jpg', 'Daypass · lunes 10 a 18 h', 'Todo B44. Un lunes. $1,500.', 'Hasta 3 personas, en todos los espacios. Se vende hasta 7 días antes.', None, 'right', 'center', YEL, BLK, BLK),
  texto('Haz la suma', 'Costo normal.', rws=[('Casa Verde · 5 h', '$3,500'), ('Casa Roja · 5 h', '$3,500'), ('Foro Garza · 5 h', '$6,400'), ('Jardín · 5 h', '$1,500'), ('Sala Marte · 5 h', '$4,500'), ('Costo normal', '$19,400'), ('Con el daypass', '$1,500')], theme='crm', tsize=96),
  texto('Cómo funciona', 'Reserva tu lunes.', rws=[('Horario', '10 a 18 h'), ('Personas', 'Hasta 3'), ('Espacios', 'Todos'), ('Reserva', 'Hasta 7 días antes, mínimo 1 h antes'), ('Precio', '$1,500')], theme='blk', tsize=96, cta='Reserva en b44.studio/daypass'),
 ],
 ig='¿Te imaginas grabar en todo B44 por $1,500?\n\nCasa Verde, Casa Roja, Foro Garza, Jardín y Sala Marte por 5 horas cada uno costarían $19,400. Con el daypass tienes todos los espacios un lunes completo, de 10 a 18 h, para hasta 3 personas: $1,500.\n\nSe vende hasta 7 días antes y se reserva con al menos 1 hora de anticipación.\nb44.studio/daypass\n\n#daypass #estudiofotograficocdmx #contenidodemarca #b44studio',
 li='Un lunes completo en todos los espacios de B44 por $1,500.\n\nCasa Verde, Casa Roja, Foro Garza, Jardín y Sala Marte por separado costarían $19,400 (5 horas cada uno). Con el daypass, tu equipo de hasta 3 personas los usa de 10:00 a 18:00.\n\nIdeal para producto, retratos del equipo y pruebas antes de una producción grande.\nb44.studio/daypass')

# ---------- 8 TUE · Hecho abril 2 ----------
add(id='D07', date='2026-12-08', time='19:10', tt='Hecho en B44 · abril 2026 parte 2',
 slides=[hecho_portada([H['eva'], H['kim1']], 'Hecho en B44.', 'Abril 2026 · parte 2', 'blk', 'duo')] + hecho_set(k, [
  ('ewl1', '@e.wlassow por @seksiboy · Styling @angelochooa · Maquillaje y pelo @aby.glam'),
  ('eva', '“Eva” · Foto @seksiboy · Musa @e.wlassow · Styling @angelochooa · MUA/hair @aby.glam'),
  ('biguroo2', '@biguroo · Modelo @g.mamichula_ · Asesora técnica @trejolucero · Asistente @gusponch'),
  ('aby', '@e.wlassow por @seksiboy · Styling @angelochooa · HMU @aby.glam'),
  ('kim1', '“KIM” · @kimshantal por @jorge_pv · Styling @enricobompani · @johanbeauty_ · @vicoguadarrama'),
 ], 'crm'),
 ig=f'Hecho en B44 · abril 2026 (parte 2)\n\n1, 2 y 4. “Eva”: foto @seksiboy · musa @e.wlassow · styling @angelochooa · maquillaje y pelo @aby.glam\n3. @biguroo con @g.mamichula_ · Asesora técnica @trejolucero · Asistente @gusponch\n5. “KIM”: @kimshantal fotografiada por @jorge_pv · Styling @enricobompani · @johanbeauty_ · @vicoguadarrama\n\n{FOOT}\n\n{HT}')

# ---------- 9 WED · Mid o Full ----------
add(id='D08', date='2026-12-09', time='19:10', tt='¿3 o 7 horas? Paquetes con equipo en B44',
 slides=[
  split('VERDE-FORO__DSC08029.jpg', 'Mid o Full Session', '¿3 o 7 horas?', 'Paquetes con equipo para que solo llegues a producir.', [('Mid · 3 h', '$3,000'), ('Full · 7 h', '$5,500')], 'left', 'center', CRM, BLK, BLK),
  texto('Mid Session · 3 horas', 'Para algo puntual.', 'Un retrato, un producto, un test o un book corto. Equipo básico listo en el set.', rws=[('Precio', '$3,000')], theme='yel', tsize=96),
  texto('Full Session · 7 horas', 'Para el día completo.', 'Varios looks, video o un equipo grande. Equipo completo y tether.', rws=[('Precio', '$5,500')], theme='blk', tsize=96, cta='Reserva en b44.studio/clubb44'),
 ],
 ig='¿3 o 7 horas?\n\nMid Session · 3 h con equipo básico · $3,000\nPara un retrato, un producto, un test o un book corto.\n\nFull Session · 7 h con equipo completo y tether · $5,500\nPara varios looks, video o un equipo grande.\n\nAmbas en Casa Verde o Casa Roja. Reserva en b44.studio/clubb44\n\n#estudiofotograficocdmx #fotografos #rentadeestudio #b44studio',
 li='¿Cuántas horas necesita tu producción?\n\nMid Session (3 h, equipo básico, $3,000): retrato, producto, test o book corto.\nFull Session (7 h, equipo completo y tether, $5,500): varios looks, video o equipos grandes.\n\nAmbas en Casa Verde o Casa Roja, en Tlalpan, CDMX.\nb44.studio/clubb44')

# ---------- 10 THU · Equipo + scouting ----------
add(id='D09', date='2026-12-10', time='19:10', tt='Equipo en renta y scouting gratis',
 slides=[
  marco('VERDE-FORO__DSC08028.jpg', 'Equipo en renta', 'Suma luz a tu set.', '', BLK, CRM, 'center', 'crema'),
  texto('Por hora o por sesión', 'El equipo.', rws=[('Godox AD600 Pro', '$200/h'), ('Amaran 300c', '$100/h'), ('Fondo de color', '$300')], theme='yel', cta='Reserva en b44.studio'),
  texto('¿Quieres verlo antes?', 'Scouting gratis.', 'Una hora para recorrer los espacios antes de reservar. Agéndalo con 24 h de anticipación.', theme='crm', cta='b44.studio/scouting'),
 ],
 ig='Suma luz a tu set:\n\nGodox AD600 Pro · $200 por hora\nAmaran 300c · $100 por hora\nFondo de color · $300\n\n¿Quieres conocer los espacios antes de reservar? El scouting es gratis: una hora de recorrido, agendado con 24 h de anticipación en b44.studio/scouting\n\n#equipodefotografia #iluminacion #estudiofotograficocdmx #b44studio')

# ---------- 11 FRI · Foro Garza ----------
add(id='D10', date='2026-12-11', time='19:10', tt='Ficha de set: Foro Garza',
 slides=[
  revista('GARZA__1.jpg', 'Ficha de set · 02', 'Foro Garza.', 'Foro negro para videoclips y comerciales.'),
  texto('Ficha de set · Foro Garza', 'Los datos.', rws=[('Medidas', '8 × 9 m'), ('Altura', '4 m'), ('Capacidad', 'Hasta 30 personas'), ('Para', 'Videoclips y comerciales'), ('5 horas', '$6,400')], theme='blk', tsize=96, cta='Reserva en b44.studio/espacios'),
  hecho('GARZA__6.jpg', 'Plano', 'Foro Garza · 8 × 9 m · 4 m de alto', 'crm'),
  marco('GARZA__2.jpg', 'Foro negro', 'Controla toda la luz.', '', CRM, BLK, 'center', 'negro'),
 ],
 ig='Ficha de set · Foro Garza\n\nForo negro de 8 × 9 m y 4 m de alto\nHasta 30 personas\nPara videoclips, comerciales y producciones que necesitan controlar toda la luz\n\n5 horas · $6,400\nReserva en b44.studio/espacios\n\n#foro #videoclip #produccionaudiovisual #cdmx #b44studio',
 li='Ficha de set: Foro Garza, parte de la plataforma B44.\n\n• Foro negro de 8 × 9 m\n• 4 m de altura\n• Capacidad para 30 personas\n\nPensado para videoclips, comerciales y producciones que necesitan controlar toda la luz. 5 horas por $6,400.\nb44.studio/espacios')

# ---------- 12 SAT · Reto (DRAFT) ----------
add(id='D11', date='2026-12-12', time='13:10', draft=True, tt='Reto Hecho en B44: gana un daypass',
 slides=[
  texto('Reto Hecho en B44', 'Gánate un daypass.', 'Publica lo que produjiste en B44, etiquétanos y usa #hechoenb44. Elegimos un proyecto y gana un lunes en todo B44.', theme='yel', tsize=110),
  pasos('Cómo participar', 'Tres pasos.', [('Publica tu proyecto', 'Foto o video hecho en cualquier espacio de B44.'), ('Etiqueta a @b44.studio', 'Y usa #hechoenb44 en la descripción.'), ('Síguenos', 'Anunciamos al ganador en stories.')], 'blk'),
 ],
 ig='Reto Hecho en B44: gánate un daypass.\n\n1. Publica un proyecto que hayas producido en B44.\n2. Etiqueta a @b44.studio y usa #hechoenb44.\n3. Síguenos: anunciamos al ganador en stories.\n\nEl premio es un daypass: un lunes en todos los espacios de B44, de 10 a 18 h, para hasta 3 personas.\n\n#hechoenb44 #reto #fotografiacdmx #b44studio')

# ---------- 13 SUN · Hecho mayo ----------
km = 'Hecho en B44 · mayo 2026'
add(id='D12', date='2026-12-13', time='13:10', tt='Hecho en B44 · mayo 2026',
 slides=[hecho_portada([H['lerin2']], 'Hecho en B44.', 'Mayo 2026', 'blk', 'uno')] + hecho_set(km, [
  ('kenji', '@kenjimusica en la portada de Novedades Sierreño de @trebelmx'),
  ('moes1', '“Gone Bad” de @moesgenmusic · Foto @noanoafilms'),
  ('lerin2', '“Angel” · @lerinestudio'),
  ('moes2', 'Detrás de cámara de “Gone Bad” · @moesgenmusic por @noanoafilms · Con @fierro.viejomx'),
  ('nathalie', '@nathalierozo · Maquillaje @rmaxo'),
  ('dania', '@dania.mndz con @alberto_arana · @irenesanchezobregon · @yessicaespa · @callmejulio1 · @raquel_cemu · @jc.montealegre'),
  ('kim2', '@kimshantal · Vestida por @mdeiviachi'),
  ('kim3', '@kimshantal'),
 ], 'crm'),
 ig=f'Hecho en B44 · mayo 2026\n\n1. @kenjimusica, portada de Novedades Sierreño de @trebelmx\n2. “Gone Bad” de @moesgenmusic · Foto @noanoafilms\n3. “Angel” de @lerinestudio\n4. Detrás de cámara de “Gone Bad” por @noanoafilms con @fierro.viejomx\n5. @nathalierozo · Maquillaje @rmaxo\n6. @dania.mndz con @alberto_arana, @irenesanchezobregon, @yessicaespa, @callmejulio1, @raquel_cemu y @jc.montealegre\n7 y 8. @kimshantal · Vestido por @mdeiviachi\n\n{FOOT}\n\n{HT}')

# ---------- 14 MON · Daypass ideas ----------
add(id='D13', date='2026-12-14', time='13:00', tt='Un lunes, cuatro producciones',
 slides=[
  mosaico(['VERDE-FORO__DSC08014.jpg', CH4, 'GARZA__4.jpg', 'JARDIN__66.jpg'], 'Daypass · un lunes en todo B44', 'Cuatro ideas.', 'crm'),
  pasos('Qué producir en tu daypass', 'Un lunes, todo B44.', [
     ('Catálogo de producto', 'En el ciclorama de Casa Verde.'),
     ('Retratos del equipo', 'Junto a la chimenea de Casa Roja.'),
     ('Un videoclip corto', 'En el foro negro de Foro Garza.'),
     ('Contenido al aire libre', 'En el Jardín, con sombra y muros de color.')], 'blk'),
  texto('Daypass · lunes 10 a 18 h', '$1,500.', 'Hasta 3 personas, en todos los espacios. Se vende hasta 7 días antes.', theme='yel', tsize=200, cta='Reserva en b44.studio/daypass'),
 ],
 ig='Un lunes en todo B44, cuatro ideas:\n\n1. Catálogo de producto en el ciclorama de Casa Verde\n2. Retratos del equipo junto a la chimenea de Casa Roja\n3. Un videoclip corto en el foro negro de Foro Garza\n4. Contenido al aire libre en el Jardín\n\nDaypass: hasta 3 personas, de 10 a 18 h, en todos los espacios. $1,500.\nb44.studio/daypass\n\n#daypass #contenidodemarca #estudiofotograficocdmx #b44studio',
 li='¿Qué cabe en un lunes en B44?\n\nUn catálogo de producto en ciclorama, retratos del equipo junto a la chimenea, un videoclip corto en foro negro y contenido al aire libre. Todo en el mismo día, con el daypass: hasta 3 personas, de 10:00 a 18:00, en todos los espacios, por $1,500.\n\nb44.studio/daypass')

# ---------- 15 TUE · Cuánto cuesta ----------
add(id='D14', date='2026-12-15', time='19:10', tt='¿Cuánto cuesta producir en B44?',
 slides=[
  split('GARZA__3.jpg', 'Precios reales', '¿Cuánto cuesta producir aquí?', 'Cuatro producciones, cuatro presupuestos.', None, 'left', 'center'),
  texto('Según lo que produces', 'Los números.', rws=[('Test o retrato · Daypass', '$1,500'), ('Producto o book · Mid 3 h', '$3,000'), ('Campaña · Full 7 h', '$5,500'), ('Videoclip · Foro Garza 5 h', '$6,400')], theme='crm', tsize=96),
  texto('Club B44', '¿Produces cada mes?', 'Creator Pass desde $9,600 al mes, con horas incluidas, descuentos en reservas y prioridad.', theme='blk', tsize=96, cta='b44.studio/clubb44'),
 ],
 ig='¿Cuánto cuesta producir en B44?\n\nTest o retrato · Daypass de lunes · $1,500\nProducto o book · Mid Session 3 h · $3,000\nCampaña · Full Session 7 h · $5,500\nVideoclip · Foro Garza 5 h · $6,400\n\n¿Produces cada mes? Creator Pass desde $9,600 al mes, con horas incluidas, descuentos y prioridad: b44.studio/clubb44\n\n#presupuesto #produccion #estudiofotograficocdmx #b44studio')

# ---------- 16 WED · Hecho jun-ago ----------
kj = 'Hecho en B44 · junio–agosto 2026'
add(id='D15', date='2026-12-16', time='19:10', tt='Hecho en B44 · junio a agosto 2026',
 slides=[hecho_portada([H['gali2'], H['timb1'], H['ssoto']], 'Hecho en B44.', 'Junio — agosto 2026', 'crm', 'tri')] + hecho_set(kj, [
  ('mcd', 'Campaña de @mcdonaldsmx con @cocacolamx'),
  ('timb1', '@timberland_mx · Learn from the Classics'),
  ('gali1', '@galileamontijo para la gala de @lacasafamososmx · vía @televisa_espectaculos'),
  ('elver', '“14 plegarias” de @elverumcito con @emilianoathie'),
  ('timb2', '@timberland_mx · TimberCush Motion 7'),
  ('gali2', 'Look de @raquelorozcog para @galileamontijo · Foto @fernando.dumas · vía @trendsetter_digitalmx'),
  ('ssoto', '@ssoto__weddings'),
 ], 'blk'),
 ig=f'Hecho en B44 · junio a agosto 2026\n\n1. Campaña de @mcdonaldsmx con @cocacolamx\n2 y 5. @timberland_mx · Learn from the Classics\n3. @galileamontijo para @lacasafamososmx, vía @televisa_espectaculos\n4. “14 plegarias” de @elverumcito con @emilianoathie\n6. Look de @raquelorozcog para @galileamontijo · Foto @fernando.dumas · vía @trendsetter_digitalmx\n7. @ssoto__weddings\n\n{FOOT}\n\n{HT}',
 li='Hecho en B44, de junio a agosto: campañas de McDonald’s México y Timberland, looks de Raquel Orozco para Galilea Montijo y videoclips de artistas independientes.\n\nTodo el contenido pertenece a sus autores. Si produjiste algo en B44, mándanos tu proyecto y lo compartimos con todos sus créditos.')

# ---------- 17 THU · Jardín ----------
add(id='D16', date='2026-12-17', time='19:10', tt='Jardín: sesiones al aire libre',
 slides=[
  revista('JARDIN__66.jpg', 'Exterior con sombra', 'Jardín.', 'Sesiones al aire libre, retratos de fin de año y talleres.'),
  mosaico(['JARDIN__60.jpg', 'JARDIN__61.jpg', 'JARDIN__63.jpg', 'JARDIN__65.jpg'], 'Sombra · bancas · muros de color', 'Al aire libre.', 'crm'),
  texto('Jardín', '5 horas.', rws=[('Precio', '$1,500')], theme='yel', tsize=150, cta='Reserva en b44.studio/espacios'),
 ],
 ig='Jardín: exterior con sombra, bancas y muros de color para sesiones al aire libre, retratos de fin de año y talleres.\n\n5 horas · $1,500\nReserva en b44.studio/espacios\n\n#exterior #sesionalairelibre #cdmx #b44studio')

# ---------- 18 FRI · Enero ----------
add(id='D17', date='2026-12-18', time='19:10', tt='Enero ya está abierto',
 slides=[
  texto('Reserva anticipada', 'Enero ya está abierto.', 'Las primeras semanas del año se llenan con campañas y lanzamientos. Aparta tu fecha hoy y llega con todo listo.', theme='blk', tsize=130, cta='Reserva en b44.studio/espacios'),
  marco('VERDE-FORO__DSC08014.jpg', 'Enero 2027', 'Elige tu set.', 'Casa Verde, Casa Roja, Foro Garza, Jardín o Sala Marte.', YEL, BLK, 'center'),
 ],
 ig='Enero ya está abierto.\n\nLas primeras semanas del año se llenan con campañas y lanzamientos. Aparta tu fecha hoy en Casa Verde, Casa Roja, Foro Garza, Jardín o Sala Marte y llega con todo listo.\n\nb44.studio/espacios\n\n#enero #produccion #estudiofotograficocdmx #b44studio',
 li='Enero ya está abierto en B44.\n\nSi tu equipo arranca el año con campañas o lanzamientos, conviene apartar fecha antes de las fiestas. Disponibilidad real y pago en línea en b44.studio/espacios')

# ---------- 19 SAT · Sala Marte ----------
add(id='D18', date='2026-12-19', time='13:10', tt='Sala Marte: una casa galería',
 slides=[
  marco('MARTE__SALON.jpg', 'Casa galería', 'Sala Marte.', 'Piso ajedrezado, ventanales y muros blancos.', CRM, BLK, 'center 70%', 'negro', 820),
  mosaico(['MARTE__1.jpg', 'MARTE__GAL.jpg', 'MARTE__VENT.jpg', 'MARTE__2.jpg'], 'Editoriales · exposiciones · presentaciones', 'Muros blancos.', 'blk'),
  texto('Sala Marte', 'Por hora.', rws=[('1 hora', '$900'), ('5 horas', '$4,500')], theme='crm', tsize=130, cta='Reserva en b44.studio/espacios'),
 ],
 ig='Sala Marte: una casa galería con piso ajedrezado, ventanales y muros blancos. Para editoriales, exposiciones y presentaciones.\n\nPor hora · $900\nReserva en b44.studio/espacios\n\n#galeria #locacionescdmx #arte #b44studio')

# ---------- 20 SUN · Hecho sep ----------
ks = 'Hecho en B44 · septiembre 2026'
add(id='D19', date='2026-12-20', time='13:10', tt='Hecho en B44 · septiembre 2026',
 slides=[hecho_portada([H['elle2'], H['cardin1']], 'Hecho en B44.', 'Septiembre 2026', 'crm', 'duo')] + hecho_set(ks, [
  ('cung', '“I See Myself” con @andreaaavl · Dirección creativa y styling @cungmyphan · Foto @niqolemv · Producción @tamguzp · Maquillaje @rmaxo'),
  ('elle1', '@claudiaalvarezo para @elle_mexico con @simorraofficial · Foto @aaalons · Styling @jess.en.ingless · Maquillaje @aleidaregg · Pelo @efrenmuack'),
  ('elle2', 'Portada digital de @elle_mexico, septiembre 2026 · Producción @josemra · vía @c13agency'),
  ('cardin1', 'Pierre Cardin F/W26 · @pierrecardin @pierrecardindama.mx · por @pacolinaress'),
  ('cardin2', 'Pierre Cardin, 75 años · @pierrecardinofficial.mx · por @_jorge.tirado_'),
 ], 'blk'),
 ig=f'Hecho en B44 · septiembre 2026\n\n1. “I See Myself” con @andreaaavl · Dirección creativa y styling @cungmyphan · Foto @niqolemv · Producción @tamguzp · Maquillaje @rmaxo\n2 y 3. @claudiaalvarezo, portada digital de @elle_mexico con @simorraofficial · Foto @aaalons · Styling @jess.en.ingless · Maquillaje @aleidaregg · Pelo @efrenmuack · Producción @josemra · vía @c13agency\n4 y 5. Pasarela Pierre Cardin F/W26 en B44 · @pierrecardin @pierrecardindama.mx · por @pacolinaress y @_jorge.tirado_\n\n{FOOT}\n\n{HT} #elle #pierrecardin')

# ---------- 21 MON · Daypass ----------
add(id='D20', date='2026-12-21', time='13:00', tt='Daypass: el último lunes antes de Navidad',
 slides=[
  centro(CH5, 'Daypass · lunes 21 de diciembre', 'Último lunes antes de Navidad.', 'Casa Roja, Casa Verde, Jardín y Casa 1904, de 10 a 18 h, hasta 3 personas. $1,500.', 'yel'),
  texto('Para tu contenido de fin de año', 'Qué grabar.', rws=[('Retratos del equipo', 'Casa Roja'), ('Producto de temporada', 'Casa Verde'), ('Exterior', 'Jardín'), ('Interiores de época', 'Casa 1904')], theme='blk', tsize=96, cta='Reserva en b44.studio/daypass'),
 ],
 ig='El último lunes antes de Navidad: graba tu contenido de fin de año con el daypass.\n\nRetratos del equipo en Casa Roja, producto de temporada en Casa Verde, exterior en el Jardín e interiores de época en Casa 1904.\n\nDaypass · 10 a 18 h · hasta 3 personas · $1,500\nb44.studio/daypass\n\n#daypass #contenidodetemporada #estudiofotograficocdmx #b44studio',
 li='El último lunes antes de Navidad, cuatro espacios de B44 por $1,500.\n\nSi tu marca necesita retratos del equipo, producto de temporada o contenido para cerrar el año, el daypass te da Casa Roja, Casa Verde, Jardín y Casa 1904 de 10:00 a 18:00 para hasta 3 personas.\nb44.studio/daypass')

# ---------- 22 TUE · Referidos (DRAFT) ----------
add(id='D21', date='2026-12-22', time='19:10', draft=True, tt='Recomienda B44',
 slides=[
  texto('¿Ya produjiste en B44?', 'Trae a alguien.', 'Recomienda B44 a otro fotógrafo, creador o marca y los dos reciben un beneficio en su próxima reserva.', theme='yel', tsize=120, cta='Pide tu código por DM'),
 ],
 ig='¿Ya produjiste en B44? Trae a alguien.\n\nRecomienda B44 a otro fotógrafo, creador o marca y los dos reciben un beneficio en su próxima reserva. Pide tu código por DM o WhatsApp 55 3522 3320.\n\n#fotografos #creadores #b44studio')

# ---------- 23 WED · Hecho oct ----------
ko = 'Hecho en B44 · octubre 2026'
add(id='D22', date='2026-12-23', time='19:10', tt='Hecho en B44 · octubre 2026',
 slides=[hecho_portada([H['amelia'], H['lasso'], H['volt']], 'Hecho en B44.', 'Octubre 2026', 'blk', 'tri')] + hecho_set(ko, [
  ('tary', 'Fotos del videoclip de @elhoy.wav por @fragmentosdemiradas y @fabs.oe · vía @tarydeluna'),
  ('lasso', '@lassomusica, a una canción del disco'),
  ('volt', 'Gabriel Miranda (@gabrielmc99) para @lehommemexico · Foto @jorge_pv · Styling y producción @enricobompani · Grooming @giorangel25 · @volt_models'),
  ('editorial', 'Emmanuel Palomares para @theeditorialmx · PR @amvarrp'),
  ('iris', 'Pasarela por @iris.axalco_fashionphotography'),
  ('amelia', '“Beauty w/o context” · Modelo @alhelimazale · Foto @amelia.fotografa · @thefashionrush_ · Maquillaje y pelo @peter_snows'),
  ('rodrigo', '@emmanuelpalomares · Styling @rodrigoaalcantara · Foto @eduardoraos · PR @anivarmorillon @amvarrp'),
 ], 'crm'),
 ig=f'Hecho en B44 · octubre 2026\n\n1. Videoclip de @elhoy.wav · Fotos @fragmentosdemiradas y @fabs.oe · vía @tarydeluna\n2. @lassomusica\n3. Gabriel Miranda para @lehommemexico · Foto @jorge_pv · Styling y producción @enricobompani · Grooming @giorangel25 · @volt_models\n4 y 7. Emmanuel Palomares para @theeditorialmx · Styling @rodrigoaalcantara · Foto @eduardoraos · PR @anivarmorillon @amvarrp\n5. @iris.axalco_fashionphotography\n6. “Beauty w/o context” · Modelo @alhelimazale · Foto @amelia.fotografa · @thefashionrush_ · Maquillaje y pelo @peter_snows\n\n{FOOT}\n\n{HT} #lehommemexico',
 li='Hecho en B44, octubre: Le Homme México con Gabriel Miranda, The Editorial México con Emmanuel Palomares, videoclips y beauty editorials.\n\nGracias a cada equipo que eligió nuestros espacios. Todo el contenido pertenece a sus autores.')

# ---------- 24 THU · Felices fiestas ----------
add(id='D23', date='2026-12-24', time='13:10', tt='Felices fiestas desde B44',
 slides=[centro(CH4, 'B44 Studio', 'Felices fiestas.', 'Gracias por crear con nosotros este año.', 'blk')],
 ig='Felices fiestas de parte de todo el equipo de B44. Gracias por crear con nosotros este año.\n\n#felicesfiestas #navidad #b44studio')

# ---------- 26 SAT · Planea 2027 ----------
add(id='D24', date='2026-12-26', time='13:10', tt='Planea tu 2027 en B44',
 slides=[
  pasos('¿Cada cuánto produces?', 'Planea tu 2027.', [
     ('Una vez al mes o menos', 'Mid Session (3 h, $3,000) o Full Session (7 h, $5,500).'),
     ('Cada semana', 'Club B44: Creator Pass desde $9,600 al mes, con horas incluidas.'),
     ('Una campaña grande', 'Foro Garza, 5 horas por $6,400.')], 'yel', 'b44.studio/clubb44'),
 ],
 ig='Planea tu 2027 según cada cuánto produces:\n\nUna vez al mes o menos → Mid Session (3 h, $3,000) o Full Session (7 h, $5,500)\nCada semana → Club B44: Creator Pass desde $9,600 al mes, con horas incluidas, descuentos y prioridad\nUna campaña grande → Foro Garza, 5 h por $6,400\n\nb44.studio/clubb44\n\n#planeacion #fotografos #creadores #b44studio')

# ---------- 28 MON · Daypass enero ----------
add(id='D25', date='2026-12-28', time='13:00', tt='Primer daypass de 2027: lunes 4 de enero',
 slides=[
  texto('Daypass · ya a la venta', 'Lunes 4 de enero.', 'El primer daypass de 2027. Casa Roja, Casa Verde, Jardín y Casa 1904 de 10 a 18 h, hasta 3 personas, por $1,500.', theme='blk', tsize=140, cta='Reserva en b44.studio/daypass'),
  revista('VERDE-ESTUDIO2__B44_-35.jpg', 'Arranca el año produciendo', 'Cuatro espacios. $1,500.', 'Se vende hasta 7 días antes.'),
 ],
 ig='El primer daypass de 2027 ya está a la venta: lunes 4 de enero.\n\nCasa Roja, Casa Verde, Jardín y Casa 1904, de 10 a 18 h, hasta 3 personas, por $1,500. Se vende hasta 7 días antes.\nb44.studio/daypass\n\n#daypass #enero #estudiofotograficocdmx #b44studio',
 li='El primer daypass de 2027 ya está a la venta: lunes 4 de enero.\n\nCasa Roja, Casa Verde, Jardín y Casa 1904, de 10:00 a 18:00, para hasta 3 personas, por $1,500. Una buena forma de arrancar el año con contenido nuevo para tu marca.\nb44.studio/daypass')

# ---------- 29 TUE · San Valentín ----------
add(id='D26', date='2026-12-29', time='19:10', tt='Aparta tu sesión de San Valentín',
 slides=[
  revista(CH6, '14 de febrero', 'Sesiones de San Valentín.', 'Casa Roja con chimenea, tina y luz de ventana. Aparta tu fecha de febrero desde hoy.', 'center', 100),
  texto('Casa Roja', 'Febrero se aparta en enero.', rws=[('5 horas', '$3,500'), ('10 horas', '$6,000')], theme='crm', tsize=100, cta='Reserva en b44.studio/espacios'),
 ],
 ig='Sesiones de San Valentín en Casa Roja: chimenea, tina y luz de ventana.\n\nFebrero se aparta desde ahora.\n5 horas · $3,500\n10 horas · $6,000\n\nb44.studio/espacios\n\n#sanvalentin #sesiondepareja #fotografiacdmx #b44studio')

# ---------- 30 WED · Hecho 2026 ----------
add(id='D27', date='2026-12-30', time='19:10', tt='Hecho en B44: 2026',
 slides=[
  cuadro([H['elle1'], H['cardin1'], H['volt'], H['timb1'], H['kim1'], H['editorial'], H['gali2'], H['kenji'], H['eva']], 'Hecho en B44 · 2026', 'Lo que se hizo aquí.', 'blk'),
  texto('Gracias', 'Las marcas de 2026.', 'ELLE México · Le Homme México · The Editorial México · Pierre Cardin · Timberland · McDonald’s México · Trebel · y cientos de fotógrafos, músicos y creadores.', theme='crm', tsize=100),
 ],
 ig=f'Hecho en B44 · 2026\n\nEste año se produjeron aquí portadas, campañas, pasarelas y videoclips:\n@elle_mexico con @claudiaalvarezo · @lehommemexico con @gabrielmc99 · @theeditorialmx con @emmanuelpalomares · Pierre Cardin F/W26 · @timberland_mx · @mcdonaldsmx · @kenjimusica para @trebelmx · @kimshantal por @jorge_pv · “Eva” por @seksiboy con @e.wlassow · @galileamontijo con look de @raquelorozcog\n\nGracias a cada fotógrafo, productor y creativo que eligió B44.\n\n{FOOT}\n\n{HT}',
 li='Hecho en B44 en 2026: portadas de ELLE México y The Editorial, editoriales para Le Homme México, la pasarela de Pierre Cardin F/W26, campañas de Timberland y McDonald’s México, y cientos de sesiones de fotógrafos y músicos independientes.\n\nGracias a cada equipo que eligió nuestros espacios. Todo el contenido pertenece a sus autores.')

# ---------- 31 THU · Gracias ----------
add(id='D28', date='2026-12-31', time='13:10', tt='Gracias 2026',
 slides=[texto('B44 Studio', 'Gracias, 2026.', 'Por cada book, campaña, videoclip y editorial que hicieron aquí. Nos vemos en 2027.', theme='yel', tsize=170)],
 ig='Gracias, 2026. Por cada book, campaña, videoclip y editorial que hicieron aquí.\n\nNos vemos en 2027.\n\n#gracias #findeaño #b44studio',
 li='Gracias, 2026.\n\nPor cada book, campaña, videoclip y editorial que se hizo en B44 este año. Nos vemos en 2027.')

# ================= STORIES =================
SN = {}
def st(key, html): SN[key] = html
st('S_dic', story_full('VERDE-ESTUDIO2__IMG_9113_2.jpg', 'Diciembre en B44', 'Aparta tu fecha.', 'Elige espacio, fecha y horario y paga en línea en 5 minutos.', 'Reserva en b44.studio/espacios'))
st('S_chim', story_full(CH4, 'Casa Roja · temporada', 'Junto a la chimenea.', 'Retratos de fin de año y books. 5 horas por $3,500.', 'Reserva en b44.studio/espacios', '90% center'))
st('S_enero', story('Reserva anticipada', 'Enero ya está abierto.', 'Aparta tu fecha antes de las fiestas y arranca el año produciendo.', cta='Reserva en b44.studio/espacios', theme='yel'))
st('S_fiestas', story('B44 Studio', 'Felices fiestas.', 'Gracias por crear con nosotros este año.', theme='blk', img=CH4, img_h=820))
st('S_dp4', story('Daypass · ya a la venta', 'Lunes 4 de enero.', 'Casa Roja, Casa Verde, Jardín y Casa 1904, de 10 a 18 h, hasta 3 personas.', rws=[('Por producción', '$1,500')], cta='Reserva en b44.studio/daypass', theme='blk'))
st('S_gracias', story('B44 Studio', 'Gracias, 2026.', 'Nos vemos en 2027.', theme='yel'))
st('S_sv', story_full(CH2, '14 de febrero', 'San Valentín.', 'Sesiones en Casa Roja. Aparta tu fecha de febrero.', 'Reserva en b44.studio/espacios', '35% center'))
for key, img, mes, cred, th in [
  ('S_h_abr1', H['alexia'], 'abril', 'Test shoot de @alexiaraptis con @e.wlassow', 'blk'),
  ('S_h_abr2', H['kim1'], 'abril', '@kimshantal por @jorge_pv · Styling @enricobompani', 'crm'),
  ('S_h_may', H['lerin2'], 'mayo', '“Angel” · @lerinestudio', 'blk'),
  ('S_h_jun', H['timb1'], 'junio–agosto', '@timberland_mx', 'crm'),
  ('S_h_sep', H['elle1'], 'septiembre', '@claudiaalvarezo para @elle_mexico · Foto @aaalons', 'blk'),
  ('S_h_oct', H['volt'], 'octubre', '@gabrielmc99 para @lehommemexico · Foto @jorge_pv', 'crm'),
]:
    st(key, story(f'Hecho en B44 · {mes}', 'Nuevo en el feed.', '', cta='¿Produjiste algo aquí? Mándanos DM', theme=th, img=img, img_h=820, contain_img=True, credit=cred))

st('S_dphoy', story_full(CH2, 'Hoy · 10 a 18 h', 'Lunes de daypass.', 'Hasta 3 personas en Casa Roja, Casa Verde, Jardín y Casa 1904. $1,500.', 'Reserva en b44.studio/daypass', '35% center'))
