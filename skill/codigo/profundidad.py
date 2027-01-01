"""Mapa de profundidad (blanco = cerca) de cada fondo, para moverlo en capas con <FondoVivo>.
python3 profundidad.py <carpeta de fondos> <carpeta de salida>   Modelo: depth_anything_v2_vits.onnx (Apache 2.0), de github.com/fabio-sim/Depth-Anything-ONNX, release v2.0.0"""
import sys, glob, os, numpy as np, cv2, onnxruntime as ort
M = os.environ.get('MODELO', '/tmp/dav2s.onnx'); S = ort.InferenceSession(M); N = S.get_inputs()[0].name
def prof(im):
    h, w = im.shape[:2]; x = cv2.resize(im, (518, 518), interpolation=cv2.INTER_AREA)[:, :, ::-1] / 255.
    x = ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype('float32')
    d = np.squeeze(S.run(None, {N: x})[0]); lo, hi = np.percentile(d, [1, 99]); d = np.clip((d - lo) / (hi - lo + 1e-6), 0, 1)
    d = cv2.dilate(d, np.ones((7, 7))); return cv2.GaussianBlur(cv2.resize(d.astype('float32'), (540, 960), interpolation=cv2.INTER_CUBIC), (0, 0), 3).clip(0, 1)
if __name__ == '__main__':
    os.makedirs(sys.argv[2], exist_ok=True)
    for f in sorted(glob.glob(sys.argv[1] + '/**/*.jpg', recursive=True)):
        o = f'{sys.argv[2]}/{os.path.basename(f)[:-4]}.jpg'
        if os.path.exists(o) or os.path.basename(f).startswith('pergamino'): continue
        cv2.imwrite(o, (prof(cv2.imread(f)) * 255).astype('uint8'), [cv2.IMWRITE_JPEG_QUALITY, 90])
