import json, base64, subprocess, os, sys
D, O = sys.argv[1], sys.argv[2]; extra = sys.argv[3:]
ALIAS = {'19_pagina': '228_pagina_de_enciclopedia', '42_bip': '173_pitido_de_termometro', '50_clink': '277_golpecito_de_metal'}
E = {e['id']: e for e in json.load(open(f'{D}/efectos.json'))}
pedir = {e['id']: e['id'] for e in E.values() if e['num'] < 100}
EMOCION = ['133_arrastre_pesado', '196_transicion_grave_de_dibujito', '205_caida_grave_de_golpe', '209_golpe_siniestro_uno', '212_sombra_de_criatura', '214_poder_positivo', '232_punetazo', '236_palmada_en_la_ropa', '253_entrada_feliz', '255_inhalacion_chillona', '256_suspiro_de_sorpresa', '264_aceptar_cristalino', '323_caja_musical_uno', '346_calimba_que_sube', '365_llanto_suave_de_mujer', '373_risa_de_hombre']   # los que usa Actor en cada emocion
pedir.update({x: x for x in EMOCION}); pedir.update(ALIAS); pedir.update({x: x for x in extra})
falta = sorted({E[i]['pack'] for i in pedir.values()} - {p for p in {e['pack'] for e in E.values()} if os.path.exists(f'{D}/{p}')})
if falta: print('Bajar primero:', falta)
# versiones suaves: transiciones (t_) e iconos (i_), sin agudos y con entrada gradual
SUAVES = {'t_pagina': ('228_pagina_de_enciclopedia', 'volume=1'), 't_papel': ('47_papel', 'atrim=0.25:1.05,asetpts=PTS-STARTPTS,afade=t=out:st=0.5:d=0.3'),
          't_tela': ('119_tela_ropa', 'atrim=0.62:1.1,asetpts=PTS-STARTPTS,afade=t=in:d=0.06,volume=24dB,alimiter=limit=0.5:attack=1:release=30:level=false,lowpass=f=7000'), 't_metal': ('278_barrido_de_metal', 'lowpass=f=6000'),
          't_fuego': ('234_barrido_de_fuego', 'atrim=0.2:1.5,asetpts=PTS-STARTPTS,afade=t=in:d=0.12,afade=t=out:st=0.8:d=0.5'), 't_cristal': ('248_barrido_de_cristales', 'atrim=0.7:1.9,asetpts=PTS-STARTPTS,afade=t=in:d=0.2,afade=t=out:st=0.7:d=0.5,lowpass=f=7000'),
          't_escombros': ('399_barrido_con_escombros', 'atrim=0.05:1.2,asetpts=PTS-STARTPTS,afade=t=out:st=0.7:d=0.4'), 't_viento': ('394_rafagas_de_huracan', 'atrim=5.7:6.9,asetpts=PTS-STARTPTS,afade=t=in:d=0.45,afade=t=out:st=0.6:d=0.6'),
          't_piedra': ('133_arrastre_pesado', 'atrim=0.9:1.9,asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st=0.5:d=0.5'), 't_espada': ('128_espada_barrido', 'lowpass=f=8000'), 't_golpe': ('262_impacto_con_barrido', 'volume=1'),
          't_barrido1': ('04_whoosh_corto', 'lowpass=f=7000'), 't_barrido2': ('04_whoosh_corto', 'asetrate=40320,aresample=48000,lowpass=f=7000'), 't_barrido3': ('04_whoosh_corto', 'asetrate=54720,aresample=48000,lowpass=f=7000'),
          't_suave1': ('05_whoosh_largo', 'lowpass=f=1500,lowpass=f=2500,afade=t=in:d=0.25:curve=qsin,afade=t=out:st=0.45:d=0.5'),
          't_suave2': ('05_whoosh_largo', 'asetrate=40800,aresample=48000,lowpass=f=1300,lowpass=f=2200,afade=t=in:d=0.3:curve=qsin,afade=t=out:st=0.5:d=0.6'),
          'i_bien': ('346_calimba_que_sube', 'lowpass=f=3500,afade=t=in:d=0.01'),
          'i_mal': ('40_rechazo', 'lowpass=f=1600,afade=t=in:d=0.015'),
          'i_aparece': ('01_pop_texto', 'lowpass=f=1800,afade=t=in:d=0.01')}
pedir.update({k: v[0] for k, v in SUAVES.items()})
falta = sorted({E[i]['pack'] for i in pedir.values()} - {p for p in {e['pack'] for e in E.values()} if os.path.exists(f'{D}/{p}')})
os.makedirs(O, exist_ok=True); cache = {}
for nombre, i in pedir.items():
    p = E[i]['pack']
    if p in falta: continue
    cache.setdefault(p, json.load(open(f'{D}/{p}')) if p not in cache else None)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '-', *(['-af', 'aresample=48000,' + SUAVES[nombre][1]] if nombre in SUAVES else []), '-ar', '48000', f'{O}/{nombre}.wav'], input=base64.b64decode(cache[p][i]), check=True)
print('listos', len(pedir))
