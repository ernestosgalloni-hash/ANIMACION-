"""Une cada accion con la palabra en que pasa, y la imagen con su sonido.
Uso (desde video/, despues de vo_beats.py y de nivelar.py):  python3 acciones.py <tema>_acciones.json src/qf/<tema>_tl.json src/qf/<tema>_ac.json
Entrada, una por accion que se ve:
  "pisada": {"cuando": "i7:diablo>", "efecto": "07_impacto", "fuente": "el pie aplasta la cabeza de la serpiente", "vol": 0.5}
  cuando = beat:palabra (empieza esa palabra) | beat:palabra> (termina) | beat> (termina la frase) | beat< (empieza) ; "+6" o "-4" al final corre frames. Palabra repetida: talon#2.
  fuente = que objeto de la pantalla hace ese ruido. Sin fuente no hay efecto. Una accion sin ruido va sin "efecto".
  Opcionales: vol, len (frames), desde (segundos que se saltean del archivo).
En el jsx: AC.pisada.f es el frame de la imagen; <Acciones datos={AC} /> pone los sonidos. No escribir <Sfx> a mano."""
import json, re, sys, unicodedata
A, TL = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); M = json.load(open('src/qf/sfx_meta.json')); mal, ojo = [], []
n = lambda s: re.sub(r'\W', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def frame(c, k):
    c, mas = re.fullmatch(r'(.*?)([+-]\d+)?', c).groups(); mas = int(mas or 0)
    if ':' not in c: b = TL[c[:-1]]; return b['start'] + (b['dur'] if c[-1] == '>' else 0) + mas
    b, p = c.split(':'); fin = p.endswith('>'); p = p.rstrip('>'); p, _, v = p.partition('#')
    hay = [q for q in TL[b].get('pal', []) if n(q['w']) == n(p)]
    if len(hay) < int(v or 1): sys.exit(f'{k}: la palabra "{p}" no esta en {b}: ' + ' '.join(q['w'] for q in TL[b].get('pal', [])))
    return hay[int(v or 1) - 1]['a' if fin else 'de'] + mas
out = {k: {**a, 'f': frame(a['cuando'], k)} for k, a in A.items()}
S = sorted(((a['f'], k, a) for k, a in out.items() if a.get('efecto')), key=lambda x: x[0]); pal = [p for b, v in TL.items() if b != '_total' for p in v.get('pal', [])]
for f, k, a in S:
    m = M.get(a['efecto']); trans = a['efecto'].startswith('t_')
    if not m: mal.append(f"{k}: falta instalar {a['efecto']}"); continue
    if not trans and len(a.get('fuente', '').split()) < 3: mal.append(f'{k}: no dice que objeto de la pantalla hace el ruido. Sin eso, sacar el efecto')
    espera = max(0, m['pega'] - a.get('desde', 0))
    if espera > .35: mal.append(f"{k}: {a['efecto']} tarda {espera:.1f} s en llegar a lo fuerte; elegir otro o usar desde={m['pega'] - .1:.1f}")
    if a.get('len') and a['len'] / 30 < espera + .15: mal.append(f"{k}: se corta antes de su punto fuerte")
    enc = [p['w'] for p in pal if p['de'] + 3 < f < p['a'] - 3]
    if enc and not trans: ojo.append(f'{k}: cae en medio de la palabra "{enc[0]}"; mejor cuando termina')
for (f, k, _), (g, j, _) in zip(S, S[1:]):
    if g - f < 20: mal.append(f'{k} y {j} suenan casi juntos ({(g - f) / 30:.1f} s): dejar uno')
pr = [x for x in S if not x[2]['efecto'].startswith('t_')]; T = TL['_total'] / 30; tope = max(5, round(T / 5))
if len(pr) > tope: mal.append(f'{len(pr)} efectos en {T:.0f} s: como mucho {tope}. Sacar los que no cuentan nada')
if len(S) - len(pr) > 3: mal.append(f'{len(S) - len(pr)} transiciones con sonido: como mucho 3, las demas van secas')
for f, k, a in S: print(f"  {f / 30:5.2f} s  {k:14s} {a['efecto']:34s} {a.get('fuente', '')}")
for m in ojo: print('  OJO:', m)
for m in mal: print('  MAL:', m)
json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1); print('acciones:', 'bien' if not mal else 'NO PASA'); sys.exit(bool(mal))
