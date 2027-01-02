"""Vista previa ANTES de renderizar: una imagen fija por frase, con la voz real. Tarda minutos, no horas.
Uso (desde video/):  python3 previa.py src/qf/<tema>.jsx <IdComposicion> src/qf/<tema>_tl.json "Vista previa - YouTube.mp4" [beat=cuadro ...]
Cada imagen sale del 62% de la frase (cuando la accion ya se ve); `b4=330` elige otro cuadro. Deja ademas una lamina .jpg con todas las escenas numeradas."""
import sys, json, subprocess, os, shutil, numpy as np, soundfile as sf
src, comp, tlf, out = sys.argv[1:5]; TL = json.load(open(tlf)); fijo = dict(a.split('=') for a in sys.argv[5:]); FPS = 30
T = '/tmp/previa'; shutil.rmtree(T, ignore_errors=True); os.makedirs(T); NAV = '--browser-executable=/usr/bin/google-chrome'
run = lambda c: subprocess.run(c, check=True, stdout=subprocess.DEVNULL)
run(['npx', 'remotion', 'bundle', src, f'--out-dir={T}/b'])
ids = [k for k in TL if k != '_total']; tot = TL['_total']; lista = []; voz = None
for i, k in enumerate(ids):
    b = TL[k]; f = int(fijo.get(k, b['start'] + b['dur'] * .62)); png = f'{T}/{i:02d}.png'
    run(['npx', 'remotion', 'still', f'{T}/b', comp, png, f'--frame={f}', '--scale=0.5', NAV])
    a = 0 if i == 0 else b['start']; z = TL[ids[i + 1]]['start'] if i + 1 < len(ids) else tot
    run(['convert', png, '-gravity', 'NorthWest', '-fill', 'white', '-undercolor', '#000a', '-pointsize', '30', '-annotate', '+14+12', f' {i + 1} ', f'{T}/n{i:02d}.png'])
    lista.append(f"file '{T}/n{i:02d}.png'\nduration {(z - a) / FPS}")
    x, sr = sf.read('public/' + b['file']); x = x if x.ndim == 1 else x.mean(1)
    if voz is None: voz = np.zeros(int(tot / FPS * sr) + sr)
    j = int(b['start'] / FPS * sr); voz[j:j + len(x)] += x[:len(voz) - j]; print(k, 'cuadro', f, flush=True)
open(f'{T}/l.txt', 'w').write('\n'.join(lista + [lista[-1].split('\n')[0]])); sf.write(f'{T}/v.wav', voz[:int(tot / FPS * sr)], sr)
run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{T}/l.txt', '-i', f'{T}/v.wav', '-vf', 'fps=30,format=yuv420p', '-af', 'loudnorm=I=-16', '-c:v', 'libx264', '-crf', '23', '-c:a', 'aac', '-ar', '48000', '-shortest', '-movflags', '+faststart', out])
run(['montage'] + [f'{T}/n{i:02d}.png' for i in range(len(ids))] + ['-resize', '360x', '-tile', '5x', '-geometry', '+6+6', '-background', '#1c1420', out.rsplit('.', 1)[0] + '.jpg'])
