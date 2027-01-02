"""Subtitulos del canal: reparte las palabras de cada beat sobre la voz real y las agrupa de a 1-4.
Uso (desde video/, despues de vo_beats.py):  python3 subtitulos.py beats.json src/qf/<tema>_tl.json src/qf/<tema>_sub.json
Lee "sub" de cada beat si existe (lo que se ve, puede diferir de lo que se dice) o "text". Lo que va entre *asteriscos* sale en el recuadro de color.
  {"id": "b2", "text": "arraso cuarenta y seis ciudades", "sub": "arraso *46 ciudades*"}      "sub": "" = sin subtitulo en ese beat."""
import difflib, json, re, sys, numpy as np, soundfile as sf
B, TL = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); FPS = 30; out = []
CORTAS = set('el la los las un una unos unas de del a al y e o u en con por para que se su sus lo le les no mi tu es ni si sin ya más muy'.split())
def peso(w):                                  # cuanto tarda en decirse: silabas; las cifras se leen largas
    d = len(re.findall(r'\d', w)); v = len(re.findall(r'[aeiouáéíóúü]+', w.lower())); return max(1, v) + d * 1.6 + .35
for b in B:
    txt = b.get('sub', b['text'])
    if not txt.strip(): continue
    t = TL[b['id']]; x, sr = sf.read('public/' + t['file']); x = x if x.ndim == 1 else x.mean(1)
    h = sr // 100; n = len(x) // h; e = 20 * np.log10(np.sqrt((x[:n * h].reshape(-1, h) ** 2).mean(1)) + 1e-7); hab = np.cumsum(e > e.max() - 32); hab = hab / hab[-1]
    W, clave = [], False
    for w in txt.split():
        ini = w.lstrip('¡¿"«(').startswith('*'); fin = w.rstrip('.,;:!?…»)').endswith('*'); clave = clave or ini
        W.append({'w': w.replace('*', ''), 'k': clave}); clave = clave and not fin
    p = np.array([peso(w['w']) for w in W]); c = np.concatenate([[0], np.cumsum(p)[:-1]]) / p.sum()
    for w, q in zip(W, c): w['t'] = t['start'] + int(np.searchsorted(hab, q + 1e-6) * .01 * FPS)
    if t.get('pal'):                            # hay tiempos reales por palabra: mandan
        n = lambda z: re.sub(r'\W', '', z.lower()); A, P = [n(w['w']) for w in W], [n(p['w']) for p in t['pal']]; par = {}
        for i0, j0, k0 in difflib.SequenceMatcher(None, A, P, autojunk=False).get_matching_blocks():
            for q in range(k0): par[i0 + q] = t['pal'][j0 + q]['de']
        if par: xs = sorted(par); ys = [par[x_] for x_ in xs]
        if par:
            if 0 not in par: xs, ys = [0] + xs, [t['start'] + 1] + ys
            if len(W) - 1 not in par: xs, ys = xs + [len(W)], ys + [t['start'] + t['dur']]
            for i, w in enumerate(W): w['t'] = int(np.interp(i, xs, ys))
    G, g = [], []
    for i, w in enumerate(W):
        g.append(w); s = W[i + 1] if i + 1 < len(W) else None; largo = len(' '.join(a['w'] for a in g))
        corta = re.sub(r'\W', '', w['w'].lower()) in CORTAS
        if s is None or re.search(r'[.,;:!?…]$', w['w']) and largo > 6 or not corta and not (w['k'] and s['k']) and (len(g) >= 4 or largo + len(s['w']) > 21 or len(g) >= 3 and largo > 13): G.append(g); g = []
    if len(G) > 1 and len(G[-1]) == 1 and len(G[-1][0]['w']) < 7 and len(G[-2]) < 4: G[-2] += G.pop()
    for i, g in enumerate(G):
        fin = G[i + 1][0]['t'] if i + 1 < len(G) else t['start'] + t['dur'] + 4
        out.append({'de': g[0]['t'], 'a': fin, 'p': [{'w': re.sub(r'[.,;:]+$', '', a['w'].replace('~', ' ')).strip('"«»'), 'k': a['k'], 't': a['t']} for a in g]})
for a, b in zip(out, out[1:]): a['a'] = min(a['a'], b['de'])
json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(out), 'subtitulos:', ' | '.join(' '.join(w['w'] for w in g['p']) for g in out))
rap = [g for g in out if g['a'] - g['de'] < 10]
if rap: print('AVISO, duran menos de 0,33 s:', [' '.join(w['w'] for w in g['p']) for g in rap])
