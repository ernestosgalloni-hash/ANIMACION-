# Genera un WAV por "beat" (frase corta) y un timeline con el frame de inicio de cada beat.
import json, sys, os, numpy as np, soundfile as sf
FPS, GAP, LEAD = 30, 1, 4               # GAP = pausa entre frases (corte directo); un beat puede pedir mas con "pausa": frames
VEL = 1.04                                 # velocidad de la voz
beats = json.load(open(sys.argv[1]))          # [{"id": "b1", "text": "..."}]
TEMPO = 0.95                                # velocidad de la voz del canal sin cambiar el tono; con los recortes no hace falta acelerarla
def acelerar(s, sr):
    if TEMPO == 1: return s
    import subprocess; sf.write('/tmp/_a.wav', s, sr); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/_a.wav', '-af', f'rubberband=tempo={TEMPO}', '/tmp/_b.wav'], check=True); return sf.read('/tmp/_b.wav')[0]
def recortar(s, sr, borde=(.04, .10), interno=.20, queda=.14):
    """Recorte de edicion: saca el aire de las puntas y acorta las pausas de adentro (coma, respiracion) a `queda` segundos. Los margenes protegen consonantes suaves."""
    h = sr // 100; n = len(s) // h; e = 20 * np.log10(np.sqrt((s[:n * h].reshape(-1, h) ** 2).mean(1)) + 1e-7); hab = e > e.max() - 36; i = np.flatnonzero(hab)
    a, b = max(0, int(i[0] * h - borde[0] * sr)), min(len(s), int((i[-1] + 1) * h + borde[1] * sr)); tro, ini, k = [], a, i[0]; cor = []
    for p, q in zip(i, i[1:]):
        if (q - p) * .01 > interno: cor.append((ini, int((p + 1) * h + queda / 2 * sr))); tro.append(s[ini:cor[-1][1]]); ini = int(q * h - queda / 2 * sr)
    cor.append((ini, b)); tro.append(s[ini:b]); f = int(.006 * sr); r = np.linspace(0, 1, f)
    for j, x in enumerate(tro): x = x.copy(); x[:f] *= r; x[-f:] *= r[::-1]; tro[j] = x
    return np.concatenate(tro), cor
def llevar(t, cor, sr):                    # segundo de la grabacion -> segundo despues de los recortes
    n, ac = t * sr, 0
    for p, q in cor:
        if n < p: return ac / sr
        if n <= q: return (ac + n - p) / sr
        ac += q - p
    return ac / sr
out = sys.argv[2]                             # p.ej. src/qf/demo_tl.json
voice = sys.argv[3] if len(sys.argv) > 3 else 'em_alex'   # una CARPETA con <id>.wav (la voz maestra del canal) o una voz de Kokoro para borradores
LISTA = os.path.isdir(voice)
if not LISTA:
    from kokoro_onnx import Kokoro
    k = Kokoro('/home/claude/models/kokoro-v1.0.onnx', '/home/claude/models/voices-v1.0.bin')
os.makedirs('public/vo', exist_ok=True)
t, tl = LEAD, {}
for b in beats:
    s, sr = sf.read(f"{voice}/{b['id']}.wav") if LISTA else k.create(b['text'], voice=voice, speed=VEL, lang='es')
    if LISTA: s = acelerar(s if s.ndim == 1 else s.mean(1), sr)
    s, cor = recortar(s, sr)
    fn = f"vo/{b['id']}.wav"; sf.write('public/' + fn, s, sr)
    d = int(np.ceil(len(s) / sr * FPS))
    tl[b['id']] = {'start': t, 'dur': d, 'file': fn}
    pj = f"{voice}/{b['id']}_pal.json"          # tiempos por palabra que midio generar.py: [{w, de, a}]
    if LISTA and os.path.exists(pj): tl[b['id']]['pal'] = [{'w': p['w'], 'de': t + round(llevar(p['de'] / TEMPO, cor, sr) * FPS), 'a': t + round(llevar(p['a'] / TEMPO, cor, sr) * FPS)} for p in json.load(open(pj))]
    t += d + b.get('pausa', GAP)
tl['_total'] = t + 24
json.dump(tl, open(out, 'w'), indent=1); print(tl['_total'] / FPS, 's')
