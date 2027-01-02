"""Mide cada tema y escribe musica.json: desde que segundo arranca mejor (entra), bpm, energia. python3 musica_medir.py <carpeta mp3> <salida.json> <pedido.json>"""
import sys, glob, os, json, subprocess, numpy as np, librosa
U = json.load(open(sys.argv[3]))['pistas'] if len(sys.argv) > 3 else {}; R = {}
for f in sorted(glob.glob(sys.argv[1] + '/*.mp3')):
    n = os.path.basename(f)[:-4]; x, sr = librosa.load(f, sr=22050); T = len(x) / sr
    r = librosa.feature.rms(y=x, hop_length=512)[0]; db = 20 * np.log10(r + 1e-6); on = librosa.onset.onset_strength(y=x, sr=sr); bpm, be = librosa.beat.beat_track(onset_envelope=on, sr=sr); be = librosa.frames_to_time(be, sr=sr)
    t = np.arange(len(db)) * 512 / sr; W = 15; med = lambda a, b: float(db[(t >= a) & (t < b)].mean()) if b <= T else -99     # tramo de 15 s con mas cuerpo, que empiece en un pulso
    ok = [b for b in be if b + 22 < T] or [0.0]; loud = np.array([med(b, b + W) for b in ok]); mx = loud.max(); ent = next(b for b, l in zip(ok, loud) if l > mx - 2.0)
    c = librosa.feature.spectral_centroid(y=x, sr=sr).mean(); pul = float(on.std() / (on.mean() + 1e-6)); hue = float((db < db.max() - 40).mean())
    R[n] = {'entra': round(float(max(0, ent - .03)), 2), 'dur': round(T, 1), 'bpm': round(float(np.atleast_1d(bpm)[0])), 'pulso': round(pul, 2), 'brillo': int(c), 'silencio': round(hue, 2)}
json.dump(R, open(sys.argv[2], 'w'), indent=0)
for k, v in R.items(): print(k, v)
