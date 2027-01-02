# Deja voz, efectos y musica en su nivel y calcula cuando "pega" cada efecto.
# Uso (desde video/, despues de tener voz, efectos y musica):  python3 nivelar.py
#   public/sfx/*.wav   -> nivel segun su tipo, cola recortada; escribe src/qf/sfx_meta.json con el instante del golpe
#   public/vo/*.wav    -> mismo ajuste para toda la voz (-18 LUFS)
#   public/music/*.wav -> -18 LUFS
# Mezcla final:  python3 nivelar.py mezclar <carpeta del bundle> <Id> <video renderizado.mp4> <salida.mp4>
#   JERARQUIA: voz > efectos > musica. Renderiza las tres por separado; la voz baja a los efectos, y la voz Y los efectos bajan a la musica.
#   Despues mide cada efecto contra la musica: si alguno no le saca MARGEN dB, baja la musica en ese tramo hasta que se lo saque. Todo queda en -14 LUFS.
import sys, os, re, glob, json, subprocess, shutil, numpy as np, soundfile as sf
from scipy.signal import lfilter, resample_poly
from math import gcd
SR = 48000
# nivel maximo (200 ms, dB ponderados) con vol=0.4; la voz queda en torno a -14
NIVEL = {'transicion': -33, 'icono': -26, 'trueno': -25, 'golpe': -24, 'interfaz': -28, 'barrido': -21, 'subida': -30, 'largo': -28, 'ambiente': -36}
COLA = {'transicion': 1.3, 'icono': 0.8, 'trueno': 4, 'golpe': 1.6, 'interfaz': 0.9, 'barrido': 1.0, 'subida': 9, 'largo': 2.8, 'ambiente': 99}
TIPOS = [('barrido', r'^t_(?!suave)'), ('transicion', r'^t_'), ('icono', r'^i_'),
  ('trueno', r'trueno|^32_|^86_'),
  ('subida', r'^(08|09|16|18|36)_'),
  ('ambiente', r'^(35|37|39|56|59|60|62|68|87|103|110|113|115|124|125|127|130|131|144)_|ambiente|lluvia|viento|multitud|noche|fogata|tormenta|olas|selva|gente|ciudad|bucle|fondo'),
  ('barrido', r'^(04|05)_|barrido|p_pagina|^19_'),
  ('golpe', r'^(06|07|205|209|232|32|33|52|61|70|73|79|80|81|86)_|golpe|impacto|explosion|trueno|p_barrera|escudo|choque'),
  ('largo', r'^(67|117|133|212|214|253|323|346|365|373|376|84|11|13|17|21|26|31|46|54|65|66|72|77|8[2-58])_|p_luz|p_presentacion|p_pasos|p_lapiz|cuerno|campana|llanto|bestia|monstruo|magi|luz_'),
  ('interfaz', r'.')]
UNO_SOLO = {'02_pop_suave': 0.12}      # la grabacion trae varios pops: queda el primero
def tipo(n, dur):
    for t, r in TIPOS:
        if re.search(r, n): return 'ambiente' if t == 'interfaz' and dur > 7.5 else t
def pond(x):
    y = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585], x)
    return lfilter([1, -2, 1], [1, -1.99004745483398, 0.99007225036621], y)
def energia(x):
    k = pond(x); h = SR // 100; n = -(-len(k) // h); k = np.pad(k, (0, n * h - len(k))); return (k.reshape(n, h) ** 2).mean(1)
def maxi(x):
    return -.69 + 10 * np.log10(np.convolve(energia(x), np.ones(20) / 20).max() + 1e-12)
def leer(f):
    x, sr = sf.read(f, always_2d=True)
    if sr != SR: g = gcd(SR, sr); x = resample_poly(x, SR // g, sr // g, axis=0)
    return x
def est(x):                             # todo en estereo: si no, Remotion baja 3 dB lo que es mono (la voz)
    return np.repeat(x, 2, axis=1) if x.shape[1] == 1 else x
def lufs(x):
    import pyloudnorm as pl; return pl.Meter(SR).integrated_loudness(x)
def orig(f):                            # siempre se parte del original, asi se puede correr mas de una vez
    d = os.path.dirname(f) + '_orig'; os.makedirs(d, exist_ok=True); o = f'{d}/{os.path.basename(f)}'; m = o + '.hecho'
    if not os.path.exists(o) or not os.path.exists(m) or os.path.getmtime(f) > os.path.getmtime(m) + 1: shutil.copy(f, o)
    return o, m
def efectos():
    M = {}
    for f in sorted(glob.glob('public/sfx/*.wav')):
        n = os.path.basename(f)[:-4]; o, m = orig(f); x = leer(o); t = tipo(n, len(x) / SR); mono = x.mean(1)
        e = np.convolve(energia(mono), np.ones(3) / 3, 'same'); ini = int(np.argmax(e > e.max() * 1e-3))
        x = x[max(0, ini - 1) * SR // 100:]; e = e[max(0, ini - 1):]
        pega = 0 if t in ('ambiente',) else int(np.argmax(e > e.max() * .2)) / 100
        pico = int(e.argmax()) / 100
        if t == 'subida': pega = 0
        pega = min(pega, .6)
        L = int((UNO_SOLO.get(n) or COLA[t] + pega) * SR)
        if len(x) > L:
            fo = int(min(.5, L / SR * .4) * SR); x = x[:L].copy(); x[-fo:] *= (np.linspace(1, 0, fo) ** 1.5)[:, None]
        g = 10 ** ((NIVEL[t] + 7.96 - maxi(x.mean(1))) / 20); g = min(g, .9 / (np.abs(x).max() + 1e-9))
        sf.write(f, est(x * g), SR); open(m, 'w').close(); M[n] = {'t': t, 'pega': round(pega, 2), 'pico': round(pico, 2), 'dur': round(len(x) / SR, 2)}
    json.dump(M, open('src/qf/sfx_meta.json', 'w'), indent=0); print('efectos', len(M))
    l = open('src/qf/lib.jsx').read(); q = re.findall(r"\['(\w+)', \.", l[l.index('const SND_EMO'):l.index('/** ACTOR: usar')]); f = [x for x in q if x not in M]
    if f: print('FALTAN sonidos de emociones (correr sfx_reales.py):', f)
def parejo(pat, obj):
    fs = sorted(glob.glob(pat))
    if not fs: return
    O = [orig(f) for f in fs]; X = [leer(o) for o, _ in O]
    if 'music' in pat: G = [10 ** ((obj - lufs(x)) / 20) for x in X]
    else: G = [10 ** ((obj - lufs(np.concatenate([x[:, :1] for x in X]))) / 20)] * len(X)
    for f, (_, m), x, g in zip(fs, O, X, G):
        y = x * g
        if 'music' in pat:                       # volumen parejo: levanta los pasajes flojos para que no desaparezca debajo de la voz
            l = nivel(y, 3000); d = np.convolve(np.clip(np.percentile(l, 80) - 1 - l, -3, 9), np.ones(100) / 100, 'same'); y = y * 10 ** (np.interp(np.arange(len(y)) / (SR // 100), np.arange(len(d)), d) / 20)[:, None]; y = y * 10 ** ((obj - lufs(y)) / 20)
        p = np.abs(y).max(); y = np.where(np.abs(y) > .7, np.sign(y) * (.7 + .25 * np.tanh((np.abs(y) - .7) / .25)), y) if p > .95 else y
        sf.write(f, est(y), SR); open(m, 'w').close()
    print(pat, len(fs), 'ganancia', round(20 * np.log10(G[0]), 1), 'dB; maximo', round(max(maxi((x * g).mean(1)) for x, g in zip(X, G)), 1))
def pista(bundle, ident, p):
    f = f'/tmp/pista_{p}.wav'
    subprocess.run(['npx', 'remotion', 'render', bundle, ident, f, '--codec=wav', f'--props={{"pista":"{p}"}}', '--browser-executable=/usr/bin/google-chrome', '--concurrency=1', '--timeout=180000', '--log=error'], check=True)
    return f
def revisar(bundle, ident, hueco=6.0):
    """Escucha SOLO los efectos, sin los barridos de transicion. Si pasan mas de `hueco` segundos sin ninguno, lo dice y corta."""
    d = -.69 + 10 * np.log10(np.convolve(energia(leer(pista(bundle, ident, 'prot')).mean(1)), np.ones(20) / 20, 'same') + 1e-12)
    on = np.flatnonzero(np.diff(np.r_[0, (d > -36).astype(int)]) == 1) / 100; T = len(d) / 100
    ev = [x for i, x in enumerate(on) if i == 0 or x - on[i - 1] > .15]; b = [0.0] + ev + [T]
    malos = [(round(x, 1), round(y, 1)) for x, y in zip(b, b[1:]) if y - x > hueco]
    print(f'efectos sin contar transiciones: {len(ev)} en {T:.0f} s ->', [round(float(x), 1) for x in ev])
    if malos: print('FALTAN EFECTOS. Tramos vacios (s):', malos, '\nAgregar en cada uno el sonido de lo que se ve y volver a correr.')
    return not malos
SUBE_FX = 4.5      # dB de mas para los efectos en la mezcla
MARGEN = 7.0       # dB que todo efecto le tiene que sacar a la musica mientras suena
def nivel(x, ms=200):
    w = ms // 10; return -.69 + 10 * np.log10(np.convolve(energia(x.mean(1)), np.ones(w) / w, 'same') + 1e-12)
def jerarquia(V, E, M):
    """Baja la musica justo donde suena la voz (-3 dB) y donde suena un efecto (lo que haga falta para quedar MARGEN dB por debajo)."""
    v, e, m = nivel(V), nivel(E), nivel(M); g = np.where(v > -40, -3.0, 0.0)
    son = e > -38          # las colas de los efectos no cuentan: si no, la musica sube y baja todo el tiempo
    g = np.where(son, np.minimum(g, np.clip(e - MARGEN - m, -11, 0)), g)
    w = 12; g = np.array([g[max(0, i - 6):i + w].min() for i in range(len(g))])                 # se corre apenas antes del golpe y sostiene
    s = np.empty_like(g); c = 0.0                                                                # baja rapido, vuelve despacio
    for i, x in enumerate(g): c += (x - c) * (.45 if x < c else .05); s[i] = c
    a = 10 ** (np.interp(np.arange(len(M)) / (SR // 100), np.arange(len(s)) + .5, s) / 20); M2 = M * a[:, None]; m2 = nivel(M2)
    on = np.flatnonzero(np.diff(np.r_[0, son.astype(int), 0])); mal = []; ev = list(zip(on[::2], on[1::2]))
    for a0, b0 in ev:
        q = a0 + int(np.argmax(e[a0:b0])); d = e[q] - m2[q]
        if d < MARGEN - 3: mal.append((float(round(q / 100, 1)), round(float(d), 1)))
    h = v > -40; print(f'jerarquia: voz {np.median(v[h]) if h.any() else 0:.0f} dB > efectos {np.median([e[a0:b0].max() for a0, b0 in ev]) if ev else 0:.0f} > musica {np.median(m2[m2 > -60]) if (m2 > -60).any() else 0:.0f} | {len(ev)} efectos')
    if mal: print('  OJO, efectos que la musica casi tapa (segundo, dB de ventaja):', mal, '-> subirles vol')
    return M2, mal
def mezclar(bundle, ident, video, salida, jsx):   # jsx = el archivo del video: se controla que no sea quieto ni repetitivo
    import variedad
    a, b = variedad.revisar(jsx), revisar(bundle, ident)
    if not (a and b): sys.exit(1)
    P = {}
    for p in ('voz', 'fx', 'musica'):
        P[p] = pista(bundle, ident, p)
    V, E, M = (leer(P[p]) for p in ('voz', 'fx', 'musica')); n = max(map(len, (V, E, M))); V, E, M = (np.pad(est(x), ((0, n - len(x)), (0, 0))) for x in (V, E, M))
    for k, x in zip('vem', (V, E, M)): sf.write(f'/tmp/_{k}.wav', x, SR, subtype='FLOAT')
    f = (f"[1]equalizer=f=2200:t=q:w=0.7:g=-4,volume={SUBE_FX}dB[e];"      # deja libre la zona de las palabras
         "[e][0]sidechaincompress=threshold=0.03:ratio=2.2:attack=10:release=160:knee=6[fx]")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/_v.wav', '-i', '/tmp/_e.wav', '-filter_complex', f, '-map', '[fx]', '-c:a', 'pcm_f32le', '/tmp/_fx.wav'], check=True)
    E = leer('/tmp/_fx.wav'); E = np.pad(E, ((0, max(0, n - len(E))), (0, 0)))[:n]
    M, _ = jerarquia(V, E, M); m = '/tmp/mezcla.wav'; sf.write(m, V + E + M, SR, subtype='FLOAT')
    i = lufs(leer(m))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', video, '-i', m, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', f'volume={-14 - i:.2f}dB,alimiter=limit=0.84:attack=2:release=80:level=false', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', salida], check=True)
    print('mezcla: de', round(i, 1), 'a -14 LUFS')
if __name__ == '__main__':
    if sys.argv[1:2] == ['revisar']: sys.exit(0 if revisar(*sys.argv[2:4]) else 1)
    if sys.argv[1:2] == ['mezclar']: mezclar(*sys.argv[2:7])
    else: efectos(); parejo('public/vo/*.wav', -18); parejo('public/music/*.wav', -18)
