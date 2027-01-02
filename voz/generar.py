"""Voz del canal con Qwen3-TTS (el modelo de Voicebox), en GitHub Actions.
python voz/generar.py <pedido.json> <shard> <salida>
  {"modo":"disenar","texto":...,"candidatas":[{"id","instruct","semilla"}]}      -> voces inventadas a partir de una descripcion
  {"modo":"narrar","voz":"maestra","semilla":N,"beats":[{"id","text"}]}          -> clona SIEMPRE voz/maestra.wav (+ .txt), misma semilla y ajustes
Cada audio se transcribe y se compara con el texto; si sale mal se reintenta con la semilla siguiente."""
import difflib, json, re, sys, time
from pathlib import Path
import librosa, numpy as np, soundfile as sf, torch
from faster_whisper import WhisperModel
from qwen_tts import Qwen3TTSModel
P = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')); shard = int(sys.argv[2]); out = Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
torch.set_num_threads(4); W = WhisperModel('small', device='cpu', compute_type='int8')
norm = lambda t: ' '.join(re.sub(r'[^\wáéíóúüñ ]', ' ', t.lower()).split())
def parecido(w, sr, t):   # se le pasa el audio ya leido a 16 kHz: evita el lector de archivos, que falla con PyAV nuevo
    try:
        x = librosa.resample(w.astype('float32'), orig_sr=sr, target_sr=16000)
        return difflib.SequenceMatcher(None, autojunk=False, a=norm(t), b=norm(' '.join(s.text for s in W.transcribe(x, language='es', beam_size=1)[0]))).ratio()
    except Exception as e: print('control no disponible:', e, flush=True); return 1.0
D = P['modo'] == 'disenar'; L = (P['candidatas'] if D else P.get('bloques', []) * len(P.get('variantes', [1])) or P['beats'])[shard::P.get('maquinas', 6)]
if not L: sys.exit()
M = Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-' + ('VoiceDesign' if D else 'Base'), device_map='cpu', dtype=torch.bfloat16 if re.search('avx512_bf16|amx_bf16', Path('/proc/cpuinfo').read_text()) else torch.float32)   # sin esas instrucciones, bfloat16 tarda 50 veces mas
clon = lambda v: M.create_voice_clone_prompt(ref_audio=f"voz/{v}.wav", ref_text=Path(f"voz/{v}.txt").read_text(encoding='utf-8').strip())
def voz(v, timbre=None):   # timbre = otra muestra de la que se toma la identidad; v pone la forma de hablar
    a = clon(v)
    if timbre:
        for i, j in zip(a, clon(timbre)): i.ref_spk_embedding = j.ref_spk_embedding
    return a
if not D: pr = voz(P['voz'], P.get('timbre'))
def medir(x, sr):   # tono tipico (Hz) y segundos hablados
    y = librosa.resample(np.asarray(x, dtype='float32'), orig_sr=sr, target_sr=16000); f = librosa.pyin(y, fmin=60, fmax=300, sr=16000)[0]; f = f[~np.isnan(f)]
    return float(np.median(f)) if len(f) else 0.0, sum(b - a for a, b in librosa.effects.split(y, top_db=35)) / 16000
if not D:
    mx, msr = sf.read(f"voz/{P['voz']}.wav"); TONO, seg = medir(mx, msr); VEL = len(Path(f"voz/{P['voz']}.txt").read_text(encoding='utf-8').strip()) / seg; print('maestra', round(TONO), 'Hz', round(VEL, 1), 'letras/s', flush=True)
if P.get('tomas') and not P.get('bloques'):   # modo ensayo: guarda todas las tomas para elegir
    for b in L:
        if b.get('voz'): pr = clon(b['voz'])
        for k in range(P['tomas']):
            s = P['semilla'] + k * 1000; torch.manual_seed(s); t0 = time.time(); t = b['text']
            w, sr = M.generate_voice_clone(text=t, language='Spanish', voice_clone_prompt=pr, max_new_tokens=int(max(1.5, len(t) / 13) * 12 * 2.2) + 24, **b.get('ajustes', {})); x = np.asarray(w[0])
            sf.write(out / f"{b['id']}_{k}.wav", x, sr); print(b['id'], k, round(parecido(x, sr, t), 2), round(time.time() - t0), 's', flush=True)
    sys.exit()
def expresion(x, sr):   # cuanto sube y baja la voz (semitonos) + contraste de fuerza (dB)
    y = librosa.resample(np.asarray(x, dtype='float32'), orig_sr=sr, target_sr=16000); f = librosa.pyin(y, fmin=60, fmax=300, sr=16000)[0]; f = f[~np.isnan(f)]; st = 12 * np.log2(f / np.median(f)); r = librosa.feature.rms(y=y)[0]; r = 20 * np.log10(r[r > r.max() * .03])
    return float(np.median(f)), float(np.percentile(st, 95) - np.percentile(st, 5)), float(r.std())
def sube(x, sr):   # pregunta: semitonos que sube la voz en el ultimo cuarto de segundo hablado respecto de lo anterior (negativo = baja, suena a afirmacion)
    y = librosa.resample(np.asarray(x, dtype='float32'), orig_sr=sr, target_sr=16000); f = librosa.pyin(y, fmin=60, fmax=400, sr=16000)[0]; f = f[~np.isnan(f)]
    return float(12 * np.log2(np.median(f[-6:]) / np.median(f[-45:-10]))) if len(f) > 50 else 0.0
def palabras(x, sr, t):   # segundo exacto en que empieza y termina cada palabra: de aca salen los subtitulos y el momento de cada accion y efecto
    try: return [{'w': p.word.strip(), 'de': round(p.start, 3), 'a': round(p.end, 3)} for s in W.transcribe(librosa.resample(np.asarray(x, dtype='float32'), orig_sr=sr, target_sr=16000), language='es', beam_size=5, word_timestamps=True, initial_prompt=t)[0] for p in s.words]
    except Exception as e: print('sin tiempos por palabra:', e, flush=True); return []
def partir(x, sr, bs):   # corta un bloque dicho de corrido en sus frases, en el punto mas callado entre la ultima palabra de una y la primera de la otra
    y = librosa.resample(x.astype('float32'), orig_sr=sr, target_sr=16000); pal = [(w, p.start, p.end) for s in W.transcribe(y, language='es', beam_size=3, word_timestamps=True)[0] for p in s.words for w in norm(p.word).split()]
    dicho = [(w, i) for i, b in enumerate(bs) for w in norm(b['text']).split()]; A = [0] * len(dicho)
    M_ = difflib.SequenceMatcher(None, [w for w, _ in dicho], [w for w, *_ in pal], autojunk=False); par = {a + k: bb + k for a, bb, n in M_.get_matching_blocks() for k in range(n)}
    cor = [0.0]
    for i in range(1, len(bs)):
        ini = next(j for j, (_, q) in enumerate(dicho) if q == i); u = max((k for k in par if k < ini), default=None); v = min((k for k in par if k >= ini), default=None)
        if u is None or v is None or ini - u > 3 or v - ini > 3: return None
        a, b = pal[par[u]][2] - .06, pal[par[v]][1] + .06; a, b = (a, b) if b - a > .05 else ((a + b) / 2 - .06, (a + b) / 2 + .06)
        z = np.abs(y[int(a * 16000):int(b * 16000)]); h = np.convolve(z, np.ones(320) / 320, 'same'); cor.append(a + int(h.argmin()) / 16000)
    cor.append(len(x) / sr); return [x[int(a * sr):int(b * sr)] for a, b in zip(cor, cor[1:])]
if P.get('bloques') and not D:   # MODO NORMAL: varias frases de corrido, para que la voz suba entre ellas y baje recien al cerrar la idea
    base = out
    for V, (n, ids) in [(v, b) for v in P.get('variantes', [None]) for b in enumerate(P['bloques'])][shard::P.get('maquinas', 6)]:
        if V: pr = voz(V['voz'], V.get('timbre')); out = base / V['id']; out.mkdir(exist_ok=True)
        bs = [next(b for b in P['beats'] if b['id'] == i) for i in ids]; t = ' '.join(b['text'] for b in bs); op = []
        for k in range(P.get('tomas', 4)):
            s = P['semilla'] + k * 1000; torch.manual_seed(s); t0 = time.time()
            w, sr = M.generate_voice_clone(text=t, language='Spanish', voice_clone_prompt=pr, max_new_tokens=int(max(1.5, len(t) / 13) * 12 * 2) + 24, **P.get('ajustes', {})); x = np.asarray(w[0]); q = parecido(x, sr, t); h, ra, en = expresion(x, sr); _, seg = medir(x, sr); ve = len(t) / max(seg, .1); pz = partir(x, sr, bs)
            pun = ra + en - 40 * max(0, .97 - q) - 4 * max(0, abs(12 * np.log2(h / TONO)) - 2.5) - 100 * (pz is None); pr_ = [sube(s_, sr) for b, s_ in zip(bs, pz or []) if b['text'].rstrip().endswith('?')]; pun += sum(1.2 * max(-6, min(6, v)) for v in pr_); op.append((pun, k, pz)); sf.write(out / f"bloque{n}_{k}.wav", x, sr); print('   preguntas, sube:', [round(v, 1) for v in pr_], flush=True)
            print(f'bloque{n}', k, 'texto', round(q, 2), 'tono', round(h), 'rango', round(ra, 1), 'fuerza', round(en, 1), 'letras/s', round(ve, 1), 'corte', pz is not None, 'puntaje', round(pun, 1), round(time.time() - t0), 's', flush=True)
        pun, k, pz = max(op, key=lambda o: o[0]); print(f'bloque{n} elegida', k, flush=True)
        if pz:
            for b, x in zip(bs, pz): sf.write(out / f"{b['id']}.wav", x, sr); (out / f"{b['id']}_pal.json").write_text(json.dumps(palabras(x, sr, b['text']), ensure_ascii=False), encoding='utf-8')
    sys.exit()
for b in L:
    t = P['texto'] if D else b['text']; tope = int(max(1.5, len(t) / 13) * 12 * 2.2) + 24; mejor = None
    for k in range(3 if D else 5):
        s = (b if D else P)['semilla'] + k * 1000; torch.manual_seed(s); t0 = time.time()
        w, sr = M.generate_voice_design(text=t, language='Spanish', instruct=b['instruct'], max_new_tokens=tope) if D else M.generate_voice_clone(text=t, language='Spanish', voice_clone_prompt=pr, max_new_tokens=tope, **b.get('ajustes', P.get('ajustes', {})))
        x = np.asarray(w[0]); sf.write(out / f"{b['id']}.wav", x, sr) if k == 0 else None; q = parecido(x, sr, t)
        if not D:   # igual a la maestra: hasta 2 semitonos y 25 % de velocidad; lo que se aparta baja el puntaje y se rehace
            h, g = medir(x, sr); dt = abs(12 * np.log2(max(h, 1) / TONO)); dv = abs(len(t) / max(g, .1) / VEL - 1); q -= .15 * (dt > 2) + .15 * (dv > .25); print('   ', round(h), 'Hz', round(len(t) / max(g, .1), 1), 'letras/s', flush=True)
        print(b['id'], s, round(len(w[0]) / sr, 1), 's de audio', round(q, 2), round(time.time() - t0), 's', flush=True)
        if mejor is None or q > mejor[0]: mejor = (q, s, w[0])
        if q >= .9: break
    sf.write(out / f"{b['id']}.wav", mejor[2], sr); (out / f"{b['id']}.json").write_text(json.dumps({'parecido': mejor[0], 'semilla': mejor[1]}))
