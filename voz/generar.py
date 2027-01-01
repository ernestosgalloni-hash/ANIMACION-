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
        return difflib.SequenceMatcher(None, norm(t), norm(' '.join(s.text for s in W.transcribe(x, language='es', beam_size=1)[0]))).ratio()
    except Exception as e: print('control no disponible:', e, flush=True); return 1.0
D = P['modo'] == 'disenar'; L = (P['candidatas'] if D else P['beats'])[shard::P.get('maquinas', 6)]
if not L: sys.exit()
M = Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-' + ('VoiceDesign' if D else 'Base'), device_map='cpu', dtype=torch.bfloat16 if re.search('avx512_bf16|amx_bf16', Path('/proc/cpuinfo').read_text()) else torch.float32)   # sin esas instrucciones, bfloat16 tarda 50 veces mas
clon = lambda v: M.create_voice_clone_prompt(ref_audio=f"voz/{v}.wav", ref_text=Path(f"voz/{v}.txt").read_text(encoding='utf-8').strip())
if not D: pr = clon(P['voz'])
def medir(x, sr):   # tono tipico (Hz) y segundos hablados
    y = librosa.resample(np.asarray(x, dtype='float32'), orig_sr=sr, target_sr=16000); f = librosa.pyin(y, fmin=60, fmax=300, sr=16000)[0]; f = f[~np.isnan(f)]
    return float(np.median(f)) if len(f) else 0.0, sum(b - a for a, b in librosa.effects.split(y, top_db=35)) / 16000
if not D:
    mx, msr = sf.read(f"voz/{P['voz']}.wav"); TONO, seg = medir(mx, msr); VEL = len(Path(f"voz/{P['voz']}.txt").read_text(encoding='utf-8').strip()) / seg; print('maestra', round(TONO), 'Hz', round(VEL, 1), 'letras/s', flush=True)
if P.get('tomas'):   # modo ensayo: guarda todas las tomas para elegir
    for b in L:
        if b.get('voz'): pr = clon(b['voz'])
        for k in range(P['tomas']):
            s = P['semilla'] + k * 1000; torch.manual_seed(s); t0 = time.time(); t = b['text']
            w, sr = M.generate_voice_clone(text=t, language='Spanish', voice_clone_prompt=pr, max_new_tokens=int(max(1.5, len(t) / 13) * 12 * 2.2) + 24, **b.get('ajustes', {})); x = np.asarray(w[0])
            sf.write(out / f"{b['id']}_{k}.wav", x, sr); print(b['id'], k, round(parecido(x, sr, t), 2), round(time.time() - t0), 's', flush=True)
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
