"""Musica original para los shorts con ACE-Step 1.5 (licencia MIT). Corre en GitHub Actions: se pushea musica/pedidos/<nombre>.json y el resultado queda en la rama musica-salida.
pedido: {"dur": 64, "semillas": [1, 2], "base": "...", "pistas": {"nombre": {"p": "descripcion en ingles", "bpm": 96, "tono": "D minor"}}}"""
import sys, json, os, time, subprocess, torch, soundfile as sf, urllib.request
P, i, n, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; os.makedirs(out, exist_ok=True)
d = json.load(open(P)); T = [(k, s) for s in d['semillas'] for k in d['pistas'] if f'{k}-{s}' not in d.get('hechas', [])][i::n]
if not T: sys.exit()
print('cpu', subprocess.run("lscpu | grep -E 'Model name|Flags' | grep -oE 'Model name.*|avx512_bf16|amx_bf16' | tr '\\n' ' '; free -g | sed -n 2p", shell=True, capture_output=True, text=True).stdout, flush=True)
def existe(m):
    try: urllib.request.urlopen(f'https://huggingface.co/api/models/{m}'); return True
    except Exception as e: print(m, e, flush=True); return False
M = next(m for m in d.get('modelos', ['ACE-Step/acestep-v15-turbo-diffusers', 'ACE-Step/acestep-v15-xl-turbo-diffusers']) if existe(m)); print('modelo', M, flush=True)
from diffusers import AceStepPipeline
t = time.time(); pipe = AceStepPipeline.from_pretrained(M, torch_dtype=torch.float32 if 'xl' not in M else torch.bfloat16); print('cargado', round(time.time() - t), flush=True)
pipe.vae.to(torch.float32)
if 'avx512_bf16' not in open('/proc/cpuinfo').read():      # maquina vieja: guarda en bf16 y hace las cuentas pesadas en float32 (si no, tarda horas)
    import torch.nn.functional as F; B = torch.bfloat16
    def en32(fn):
        def g(*a, **k):
            if not any(torch.is_tensor(x) and x.dtype == B for x in a): return fn(*a, **k)
            u = lambda x: x.float() if torch.is_tensor(x) and x.dtype == B else x
            return fn(*[u(x) for x in a], **{q: u(v) for q, v in k.items()}).to(B)
        return g
    for n_ in ('linear', 'scaled_dot_product_attention', 'conv1d', 'conv_transpose1d', 'silu', 'gelu', 'layer_norm', 'rms_norm'): setattr(F, n_, en32(getattr(F, n_)))
    torch.nn.Conv1d._conv_forward = lambda s, x, w, b: F.conv1d(x, w, b, s.stride, s.padding, s.dilation, s.groups)
    print('cuentas en float32', flush=True)
if hasattr(pipe.vae, 'enable_tiling'): pipe.vae.enable_tiling()
for k, s in T:
    q = d['pistas'][k]; t = time.time()
    try:
        L = pipe(prompt=q['p'] + ', ' + d['base'], lyrics='[Instrumental]', audio_duration=float(q.get('dur', d['dur'])), num_inference_steps=8, guidance_scale=1.0, bpm=q.get('bpm'), keyscale=q.get('tono'), timesignature=q.get('compas', '4'), generator=torch.Generator().manual_seed(s * 1000 + 7), output_type='latent').audios
        with torch.no_grad():
            L = torch.as_tensor(L).float(); L = L[None] if L.ndim == 2 else L
            if L.shape[1] != pipe.vae.config.get('decoder_input_channels', 64) and L.shape[2] == 64: L = L.transpose(1, 2)
            a = pipe.vae.decode(L).sample[0].cpu()
        a = (a / (a.abs().max() + 1e-6) * .9).T.numpy(); sf.write('/tmp/a.wav', a, 48000)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/a.wav', '-b:a', '160k', f'{out}/{k}-{s}.mp3'], check=True); print(k, s, a.shape, round(time.time() - t), 's', flush=True)
    except Exception as e:
        import traceback; traceback.print_exc(); print('FALLO', k, s, e, flush=True)
