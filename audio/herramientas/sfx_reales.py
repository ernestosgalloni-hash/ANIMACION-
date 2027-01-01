import json, base64, subprocess, os, sys
D, O = sys.argv[1], sys.argv[2]; extra = sys.argv[3:]
ALIAS = {'19_pagina': '228_pagina_de_enciclopedia', '42_bip': '173_pitido_de_termometro', '50_clink': '277_golpecito_de_metal'}
E = {e['id']: e for e in json.load(open(f'{D}/efectos.json'))}
pedir = {e['id']: e['id'] for e in E.values() if e['num'] < 100}
pedir.update(ALIAS); pedir.update({x: x for x in extra})
falta = sorted({E[i]['pack'] for i in pedir.values()} - {p for p in {e['pack'] for e in E.values()} if os.path.exists(f'{D}/{p}')})
if falta: print('Bajar primero:', falta)
os.makedirs(O, exist_ok=True); cache = {}
for nombre, i in pedir.items():
    p = E[i]['pack']
    if p in falta: continue
    cache.setdefault(p, json.load(open(f'{D}/{p}')) if p not in cache else None)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '-', '-ar', '48000', f'{O}/{nombre}.wav'], input=base64.b64decode(cache[p][i]), check=True)
print('listos', len(pedir))
