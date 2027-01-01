# Genera un WAV por "beat" (frase corta) y un timeline con el frame de inicio de cada beat.
import json, sys, os, numpy as np, soundfile as sf
FPS, GAP, LEAD = 30, 4, 4               # GAP = pausa entre frases (0,4 s); un beat puede pedir mas con "pausa": frames
VEL = 1.04                                 # velocidad de la voz
beats = json.load(open(sys.argv[1]))          # [{"id": "b1", "text": "..."}]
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
    nz = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, nz[0] - 500): nz[-1] + 900]
    fn = f"vo/{b['id']}.wav"; sf.write('public/' + fn, s, sr)
    d = int(np.ceil(len(s) / sr * FPS))
    tl[b['id']] = {'start': t, 'dur': d, 'file': fn}
    t += d + b.get('pausa', GAP)
tl['_total'] = t + 24
json.dump(tl, open(out, 'w'), indent=1); print(tl['_total'] / FPS, 's')
