// REALISMO EN 2D: luz, textura, profundidad, contacto con el piso. Lo normal es usar <EscenaViva>, que junta todo.
import React, {useId, useEffect, useLayoutEffect, useRef, useState} from 'react';
import {AbsoluteFill, useCurrentFrame, staticFile, delayRender, continueRender} from 'remotion';
import {Actor, PISTA} from './lib';
const S = Math.sin, azar = (i, k) => { const q = S(i * 91.7 + k * 37.3) * 43758.5; return q - Math.floor(q); };
/** LUZ del lugar. sol = [azimut, altura]: 180 izquierda, 270 arriba, 0 derecha, 90 abajo. tinte = color que baña toda la escena (multiplica). */
export const LUCES = {
  dia: {sol: [215, 42], color: '#FFE9C4', sombra: '#4A3A5C', rayos: .42, niebla: .28, aire: '255,214,150'},
  atardecer: {sol: [200, 30], color: '#FFC987', sombra: '#54284A', rayos: .5, niebla: .34, aire: '255,160,90', tinte: '#FFD2AE', largo: .8},
  noche: {sol: [300, 50], color: '#C6D8FF', sombra: '#141C3C', rayos: 0, niebla: .16, aire: '120,150,220', tinte: '#7088CC', sat: .35, oscura: .5, polvo: '#BFD0FF'},
  fuego: {sol: [150, 36], color: '#FFB469', sombra: '#3A1428', rayos: 0, niebla: .2, aire: '255,130,50', tinte: '#B98268', brasa: true, polvo: '#FF9A3C'},
  tormenta: {sol: [250, 48], color: '#D6E4FF', sombra: '#232E48', rayos: 0, niebla: .22, aire: '150,170,200', tinte: '#8C9BBC', sat: .4, polvo: '#C8D4E8'},
  interior: {sol: [235, 46], color: '#FFE2AE', sombra: '#33263A', rayos: .5, niebla: .14, aire: '255,214,150'},
  gloria: {sol: [265, 52], color: '#FFF8E2', sombra: '#7C6A98', rayos: .7, niebla: .36, aire: '255,240,200'},
};
const titila = (f) => .82 + .1 * S(f / 2.3) + .08 * S(f / 1.37 + 1) + .07 * S(f / 5.1);
const fogonazo = (f, rayo) => Math.max(0, ...rayo.map((a) => { const k = f - a; return k < 0 || k > 14 ? 0 : [1, .75, .2, .7, .9, .55, .4, .3, .22, .16, .12, .08, .05, .03, .01][k]; }));
/** Envuelve a UN personaje. x, y, s = los mismos del personaje. */
export const Iluminar = ({x, y, s = 2, sol = [215, 42], color = '#FFE9C4', sombra = '#4A3A5C', largo = 0.5, textura = 1, fuerza = 1, oscura = 0.42, children}) => {
  const id = useId().replace(/:/g, ''); const a = (sol[0] * Math.PI) / 180, dx = Math.cos(a), dy = S(a), pie = y + 148 * s;
  const caja = {filterUnits: 'userSpaceOnUse', x: Math.round(x - 190 * s), y: Math.round(y - 260 * s), width: Math.round(380 * s), height: Math.round(425 * s), colorInterpolationFilters: 'sRGB'};
  const luz = (src, sc, k, el, r) => <feDiffuseLighting in={src} surfaceScale={sc} diffuseConstant={k} lightingColor="#fff" result={r}><feDistantLight azimuth={sol[0]} elevation={el} /></feDiffuseLighting>;
  return <>
    <svg width="0" height="0" style={{position: 'absolute'}}><filter id={`v${id}`} {...caja}>
      <feColorMatrix in="SourceAlpha" type="matrix" values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 1.6 -.6" result="sil" />
      <feGaussianBlur in="sil" stdDeviation={9 * s} result="h" />{luz('h', 13 * s, 1.12, sol[1], 'vol0')}<feGaussianBlur in="vol0" stdDeviation={2.4 * s} result="vol" />
      <feFlood floodColor={sombra} result="fs" /><feBlend in="fs" in2="vol" mode="screen" result="volc" />
      <feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 -.9 -1.2 -.5 2.15 0" result="noblanco" />
      <feImage href={staticFile('texturas/tela.png')} x={Math.round(x - 190 * s)} y={Math.round(y - 260 * s)} width={512} height={512} preserveAspectRatio="none" result="ti" /><feTile in="ti" result="tela" />
      <feComposite in="tela" in2="noblanco" operator="in" result="telam" />
      <feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .3 .6 .1 0 0" result="lum" /><feGaussianBlur in="lum" stdDeviation={.9 * s} result="rel" />{luz('rel', 1.1 * s, 1.27, 52, 'detalle')}
      <feComposite in="detalle" in2="noblanco" operator="in" result="detm" />
      <feBlend in="telam" in2="SourceGraphic" mode="multiply" result="m1" /><feComposite in="m1" in2="SourceGraphic" operator="arithmetic" k1="0" k2={textura} k3={1 - textura} k4="0" result="m1b" /><feBlend in="detm" in2="m1b" mode="multiply" result="m2" /><feBlend in="m2" in2="volc" mode="multiply" result="m3" />
      <feComposite in="m3" in2="SourceGraphic" operator="arithmetic" k1="0" k2={fuerza} k3={1 - fuerza} k4="0" result="m4" />
      <feOffset in="sil" dx={-dx * 3.2 * s} dy={-dy * 3.2 * s} result="o" /><feGaussianBlur in="o" stdDeviation={1.7 * s} result="ob" /><feComposite in="sil" in2="ob" operator="out" result="borde" /><feFlood floodColor={color} floodOpacity=".8" /><feComposite in2="borde" operator="in" result="bc" /><feBlend in="bc" in2="m4" mode="screen" result="m5" />
      <feOffset in="sil" dx={dx * 3 * s} dy={-2 * s} result="o2" /><feGaussianBlur in="o2" stdDeviation={2.2 * s} result="ob2" /><feComposite in="sil" in2="ob2" operator="out" result="b2" /><feFlood floodColor="#9DB4E8" floodOpacity=".28" /><feComposite in2="b2" operator="in" result="bf" /><feBlend in="bf" in2="m5" mode="screen" result="fin" />
      <feComposite in="fin" in2="SourceAlpha" operator="in" /></filter></svg>
    <AbsoluteFill style={{transformOrigin: `${x}px ${pie}px`, transform: `skewX(${-dx * 48}deg) scaleY(${-largo})`, filter: `brightness(0) blur(${4 * s}px)`, opacity: oscura, WebkitMaskImage: `linear-gradient(transparent ${pie - 300 * s}px, #000 ${pie - 20 * s}px)`}}>{React.Children.map(children, (c) => React.cloneElement(c, {mudo: true, icoVol: 0}))}</AbsoluteFill>
    <div style={{position: 'absolute', left: x - 95 * s, top: pie - 16 * s, width: 210 * s, height: 36 * s, borderRadius: '50%', background: 'radial-gradient(rgba(25,12,8,.55), rgba(25,12,8,.28) 45%, transparent 72%)'}} />
    <AbsoluteFill style={{filter: `url(#v${id})`}}>{children}</AbsoluteFill></>;
};
const cargar = (src) => new Promise((ok, mal) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => mal(new Error('no se pudo cargar ' + src)); i.src = staticFile(src); });
const memo = {};
const preparar = (src, prof, foco) => memo[src + foco] || (memo[src + foco] = (async () => { const W = 1080, H = 1920; const [im, pr] = await Promise.all([cargar(src), cargar(prof)]);
  const cv = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c.getContext('2d', {willReadFrequently: true}); };
  const e = Math.max(W / im.width, H / im.height), w = im.width * e, h = im.height * e, L = [(W - w) / 2, (H - h) / 2, w, h];
  const a = cv(), b = cv(), d = cv(); a.drawImage(im, ...L); b.filter = 'blur(6px)'; b.drawImage(im, ...L); d.drawImage(pr, ...L);
  const A = a.getImageData(0, 0, W, H), B = b.getImageData(0, 0, W, H).data, D0 = d.getImageData(0, 0, W, H).data, D = new Float32Array(W * H);
  for (let i = 0, j = 0; i < W * H; i++, j += 4) { const p = D0[j] / 255; D[i] = p; const q = Math.min(1, Math.abs(p - foco) * 1.5); for (let k = 0; k < 3; k++) A.data[j + k] += (B[j + k] - A.data[j + k]) * q; }   // foco: nitido donde pisan, suave lejos
  return {C: A.data, D}; })());
/** FONDO EN PROFUNDIDAD: cada punto se mueve segun que tan cerca esta (mapa de profundidad/). mov = px que se corre lo mas cercano a lo largo de `dur`; zoom = cuanto se acerca la camara.
 *  children = (piso, cam, lienzo) => ...: el lienzo va ADENTRO de <Cine fondo={lienzo}>, si no las luces no lo tocan; piso(x, y) da el corrimiento del suelo en ese punto, para que los personajes no patinen. */
export const FondoVivo = ({src, prof, dur = 150, mov = 60, zoom = .05, foco = .45, children}) => {
  const f = useCurrentFrame(), W = 1080, H = 1920; const ref = useRef(null), espera = useRef(null); const [m, setM] = useState(null);
  const P = prof || `profundidad/${src.split('/').pop()}`;
  useEffect(() => { let vivo = true; const h = delayRender('fondo ' + src, {timeoutInMilliseconds: 110000}); preparar(src, P, foco).then((r) => { if (vivo) { espera.current = h; setM(r); } else continueRender(h); }); return () => { vivo = false; continueRender(h); }; }, [src, P, foco]);
  const u = Math.min(1, f / dur), cam = mov * (u - .5), z = zoom * u, borde = 1.02 + Math.abs(mov) / 1080;
  const D = (x, y) => m ? m.D[Math.max(0, Math.min(H - 1, Math.round(y))) * W + Math.max(0, Math.min(W - 1, Math.round(x)))] : 0;
  const piso = (x, y) => { const d = D(x, y), e = 1 + z * (.35 + d); return {x: W / 2 + (x - W / 2) * e + cam * d, y: H * .45 + (y - H * .45) * e, e}; };
  useLayoutEffect(() => { if (!m || !ref.current) return; const g = ref.current.getContext('2d'), I = g.createImageData(W, H), o = I.data, {C, D} = m;
    for (let y = 0, k = 0; y < H; y++) for (let x = 0; x < W; x++, k += 4) { let d = D[y * W + x], sx = x, sy = y;
      for (let r = 0; r < 2; r++) { const e = (1 + z * (.35 + d)) * borde; sx = W / 2 + (x - cam * d - W / 2) / e; sy = H * .45 + (y - H * .45) / e; const ix = sx < 0 ? 0 : sx > W - 2 ? W - 2 : sx | 0, iy = sy < 0 ? 0 : sy > H - 2 ? H - 2 : sy | 0; if (!r) d = D[iy * W + ix]; }
      if (sx < 0) sx = 0; else if (sx > W - 1.001) sx = W - 1.001; if (sy < 0) sy = 0; else if (sy > H - 1.001) sy = H - 1.001;
      const ix = sx | 0, iy = sy | 0, a = sx - ix, b = sy - iy, p = (iy * W + ix) * 4, w0 = (1 - a) * (1 - b), w1 = a * (1 - b), w2 = (1 - a) * b, w3 = a * b, q = p + W * 4;
      o[k] = C[p] * w0 + C[p + 4] * w1 + C[q] * w2 + C[q + 4] * w3; o[k + 1] = C[p + 1] * w0 + C[p + 5] * w1 + C[q + 1] * w2 + C[q + 5] * w3; o[k + 2] = C[p + 2] * w0 + C[p + 6] * w1 + C[q + 2] * w2 + C[q + 6] * w3; o[k + 3] = 255; }
    g.putImageData(I, 0, 0); if (espera.current != null) { const h = espera.current; espera.current = null; requestAnimationFrame(() => requestAnimationFrame(() => continueRender(h))); } }, [m, f, cam, z, borde]);
  const lienzo = <canvas ref={ref} width={W} height={H} style={{position: 'absolute'}} />;
  return typeof children === 'function' ? children(piso, cam, lienzo) : <>{lienzo}{children}</>;
};
/** Algo muy cerca de la camara, desenfocado: 'pasto' | 'ramas' | 'rocas' | 'columnas'. Se mueve mas que todo lo demas. */
export const PrimerPlano = ({tipo = 'pasto', cam = 0, color = '#3A3318', viento = 1}) => { const f = useCurrentFrame(); const c = cam * 2.2; let el = null;
  if (tipo === 'pasto') el = Array.from({length: 70}, (_, i) => { const l = i % 2, x = l ? 1100 - azar(i, 1) * 300 : -20 + azar(i, 1) * 300, h = 70 + azar(i, 2) * 210, w = (azar(i, 3) - .5) * 170 + viento * 16 * S(f / 14 + x / 90); return <path key={i} d={`M${x} 1940 Q${x + w * .2} ${1940 - h * .6} ${x + w} ${1940 - h} Q${x + w * .3 + 9} ${1940 - h * .5} ${x + 13} 1940 Z`} fill={[color, '#8A7038', '#5E5426', '#A98A4A'][i % 4]} />; });
  if (tipo === 'ramas') el = Array.from({length: 46}, (_, i) => { const l = i % 2, x = l ? 1100 - azar(i, 1) * 330 : -20 + azar(i, 1) * 330, y = azar(i, 2) * (l ? 330 : 260) * (1 - Math.abs(x - (l ? 1100 : -20)) / 420) - 10, r = azar(i, 3) * 360 + viento * 6 * S(f / 13 + i); return <ellipse key={i} cx={x} cy={y} rx={34 + azar(i, 4) * 30} ry={13} transform={`rotate(${r} ${x} ${y})`} fill={i % 3 ? color : '#2E3A1C'} />; });
  if (tipo === 'rocas') el = [[-60, 1960, 330, 190], [190, 1990, 200, 110], [1120, 1970, 300, 230], [900, 1995, 190, 90]].map(([x, y, a, b], i) => <ellipse key={i} cx={x} cy={y} rx={a} ry={b} fill={color} />);
  if (tipo === 'columnas') el = [[-50, 150], [985, 150]].map(([x, w], i) => <g key={i}><rect x={x} y={-20} width={w} height={1960} fill={color} />{[.2, .45, .7].map((u) => <rect key={u} x={x + w * u} y={-20} width={9} height={1960} fill="#fff" opacity=".07" />)}</g>);
  const [y0, al] = {pasto: [1560, 400], ramas: [-40, 480], rocas: [1720, 240], columnas: [0, 1920]}[tipo];
  return <svg width="1160" height={al} viewBox={`-40 ${y0} 1160 ${al}`} style={{position: 'absolute', left: -40, top: y0, filter: `blur(${tipo === 'pasto' ? 5 : 11}px)`, transform: `translateX(${c}px)`, opacity: .93}}>{el}</svg>; };
/** Polvareda donde algo toca el piso: at = frame, x, y = punto del suelo. */
export const Polvo = ({at, x, y, s = 1, color = '196,160,116'}) => { const k = useCurrentFrame() - at; if (k < 0 || k > 32) return null; return <>{Array.from({length: 13}, (_, i) => { const l = i % 2 ? 1 : -1, q = 1 - Math.exp(-k / 8), r = (26 + azar(i, 1) * 34) * s * (.5 + q); return <div key={i} style={{position: 'absolute', left: x + l * (20 + azar(i, 2) * 130) * s * q - r, top: y - (azar(i, 3) * 54 * q + 4) * s - r, width: r * 2, height: r * 2, borderRadius: r, background: `radial-gradient(rgba(${color},.6), rgba(${color},.22) 50%, transparent 70%)`, opacity: (1 - k / 32) * .9}} />; })}</>; };
/** Sombras que pasan por encima de todo: 'nubes' | 'hojas'. */
export const SombraPasa = ({tipo = 'nubes'}) => { const f = useCurrentFrame(); return <AbsoluteFill style={{mixBlendMode: 'multiply', overflow: 'hidden', WebkitMaskImage: 'linear-gradient(transparent 620px, #000 1150px)'}}>{tipo === 'nubes' ? [[-500, 900, 700, 300], [300, 1350, 620, 260], [-1100, 1500, 800, 330]].map(([x, y, a, b], i) => <div key={i} style={{position: 'absolute', left: x + f * 4.2, top: y - b, width: a * 1.6, height: b * 2, borderRadius: '50%', background: 'radial-gradient(rgba(70,56,84,.3), rgba(70,56,84,.18) 45%, transparent 70%)'}} />)
  : <svg width="1080" height="1920" style={{filter: 'blur(9px)', opacity: .3}}>{Array.from({length: 170}, (_, i) => { const x = azar(i, 1) * 1180 - 50 + 14 * S(f / 19 + i), y = azar(i, 2) * 1900 + 9 * S(f / 15 + i * 2); return <ellipse key={i} cx={x} cy={y} rx={50} ry={20} fill="#2E2A48" transform={`rotate(${azar(i, 3) * 180 + 6 * S(f / 12 + i)} ${x} ${y})`} />; })}</svg>}</AbsoluteFill>; };
/** Lluvia con gotas que salpican y piso mojado que refleja. */
export const Lluvia = ({fuerza = 1, piso = 1500}) => { const f = useCurrentFrame(); return <><AbsoluteFill style={{background: `linear-gradient(transparent ${piso - 60}px, rgba(170,195,230,.28) ${piso + 90}px, rgba(170,195,230,.1))`, mixBlendMode: 'screen'}} /><svg width="1080" height="1920" style={{position: 'absolute'}}>{Array.from({length: Math.round(130 * fuerza)}, (_, i) => { const z = .5 + azar(i, 3), v = 75 * z, y = (azar(i, 2) * 2100 + f * v) % 2100 - 100, x = azar(i, 1) * 1300 - y * .12; return <line key={i} x1={x} y1={y} x2={x - 9 * z} y2={y + 70 * z} stroke="#DCE8FF" strokeWidth={1.2 + z} opacity={.16 + .2 * z} />; })}
  {Array.from({length: 46}, (_, i) => { const p = 9 + (i % 5), k = (f + i * 3) % p, n = Math.floor((f + i * 3) / p), x = azar(i + n * 7, 5) * 1080, y = piso - 20 + azar(i + n * 7, 6) * (1900 - piso); return <ellipse key={'g' + i} cx={x} cy={y} rx={4 + k * 3.4} ry={1.5 + k * 1.1} fill="none" stroke="#E6F0FF" strokeWidth="2" opacity={.6 * (1 - k / p)} />; })}</svg></>; };
/** Aire y revelado: neblina, rayos, polvo, grano, vineta y color. */
export const Cine = ({luz = LUCES.dia, horizonte = 1050, fondo = null, rayo = [], fuego = [180, 1560], children}) => {
  const f = useCurrentFrame(); const {sol, rayos = 0, niebla = .2, aire = '255,214,150', tinte, brasa, sat = 1, polvo = '#FFE9BE'} = luz; const izq = Math.cos((sol[0] * Math.PI) / 180) < 0; const t = brasa ? titila(f) : 1, r = fogonazo(f, rayo);
  return <AbsoluteFill style={{filter: 'contrast(1.06) saturate(1.06)'}}>{sat === 1 ? fondo : <AbsoluteFill style={{filter: `saturate(${sat})`}}>{fondo}</AbsoluteFill>}
    <AbsoluteFill style={{background: `linear-gradient(transparent ${horizonte - 500}px, rgba(${aire},${niebla}) ${horizonte}px, transparent ${horizonte + 420}px)`, mixBlendMode: 'screen'}} />{children}
    {tinte && <AbsoluteFill style={{background: tinte, mixBlendMode: 'multiply', opacity: 1 - .8 * r}} />}
    {brasa && <AbsoluteFill style={{background: `radial-gradient(circle at ${fuego[0]}px ${fuego[1]}px, rgba(255,150,50,${.55 * t}), rgba(255,110,30,${.34 * t}) 32%, transparent 68%)`, mixBlendMode: 'soft-light'}} />}{brasa && <AbsoluteFill style={{background: `radial-gradient(circle at ${fuego[0]}px ${fuego[1]}px, rgba(255,140,50,${.4 * t}), transparent ${50 + 6 * t}%)`, mixBlendMode: 'screen'}} />}
    {rayos > 0 && <AbsoluteFill style={{background: `conic-gradient(from ${izq ? 95 : 205}deg at ${izq ? '-8%' : '108%'} -6%, transparent 0deg, rgba(${aire},.16) 4deg, rgba(${aire},.44) 9deg, rgba(${aire},.12) 14deg, rgba(${aire},.06) 17deg, rgba(${aire},.3) 23deg, rgba(${aire},.08) 30deg, rgba(${aire},.38) 39deg, rgba(${aire},.12) 47deg, transparent 54deg)`, mixBlendMode: 'screen', opacity: rayos * (1 + .12 * S(f / 23))}} />}
    {Array.from({length: 46}, (_, i) => { const z = azar(i, 3), v = brasa ? 3.4 : .4; return <div key={i} style={{position: 'absolute', left: (azar(i, 1) * 1180 + f * (.3 + z) + (brasa ? 20 * S(f / 9 + i) : 0)) % 1180 - 50, top: (((azar(i, 2) * 1920 - f * v * (z + .2)) % 1920) + 1920) % 1920, width: 7 + z * 13, height: 7 + z * 13, background: `radial-gradient(${polvo}, transparent 68%)`, opacity: .2 + .45 * azar(i, 4)}} />; })}
    <AbsoluteFill style={{background: 'linear-gradient(rgba(255,190,110,.16), rgba(30,40,80,.24))', mixBlendMode: 'soft-light'}} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 46%, transparent 48%, rgba(12,8,20,.48))'}} />
    {r > 0 && <AbsoluteFill style={{background: '#EAF1FF', mixBlendMode: 'screen', opacity: r * .46}} />}
    <div style={{position: 'absolute', inset: 0, mixBlendMode: 'overlay', opacity: .085, backgroundImage: `url(${staticFile('texturas/grano.png')})`, backgroundPosition: `${(f * 137) % 512}px ${(f * 211) % 512}px`}} />
  </AbsoluteFill>;
};
/** LA ESCENA COMPLETA. fondo = 'fondos/.../x.jpg' (su mapa: public/profundidad/x.jpg). luz = nombre de LUCES u objeto. actores = lista de props de Actor (se iluminan, pisan el suelo y levantan polvo solos).
 *  mov/zoom = camara. frente = 'pasto' | 'ramas' | 'rocas' | 'columnas'. pasa = 'nubes' | 'hojas'. lluvia, rayo = [frames], polvo = [{at, x, y, s}]. children = lo que va adelante sin iluminar (textos, graficos). */
export const EscenaViva = ({fondo, prof, dur = 150, luz = 'dia', mov = 60, zoom = .05, frente = null, colorFrente, pasa = null, lluvia = 0, rayo = [], polvo = [], actores = [], fuego, objetos = null, children}) => {
  const L = typeof luz === 'string' ? LUCES[luz] : luz; if (!L) throw new Error(`EscenaViva: no existe la luz "${luz}". Hay: ${Object.keys(LUCES).join(', ')}`); const f = useCurrentFrame();
  if (PISTA) return <>{actores.map((a, i) => <Actor key={i} seed={i * 3} {...a} />)}{children}</>;   // mezcla de sonido: no dibujar nada
  return <><FondoVivo src={fondo} prof={prof} dur={dur} mov={mov} zoom={zoom}>{(piso, cam, lienzo) => <Cine luz={L} rayo={rayo} fuego={fuego} fondo={lienzo}>
    {pasa && <SombraPasa tipo={pasa} />}{objetos && objetos(piso)}
    {[...actores].sort((a, b) => a.y + 150 * (a.s || 2) - b.y - 150 * (b.s || 2)).map((a, i) => { const s = a.s || 2; let X = a.x, Y = a.y; if (a.va) { let n = 0; a.va.forEach(([t], j) => { if (f >= t) n = j; }); const A = a.va[n], B = a.va[n + 1] || A, u = A === B ? 1 : Math.max(0, Math.min(1, (f - A[0]) / (B[0] - A[0]))), q = u < .5 ? 2 * u * u : 1 - 2 * (1 - u) ** 2; X = A[1] + (B[1] - A[1]) * q; Y = (A[2] ?? Y) + ((B[2] ?? Y) - (A[2] ?? Y)) * q; }
      const pie = Y + 148 * s, p = piso(X, pie); const pasos = a.va ? a.va.slice(0, -1).flatMap((A, j) => { const B = a.va[j + 1]; const l = []; for (let t = A[0] + 11; t < B[0]; t += 11) { const u = (t - A[0]) / (B[0] - A[0]), q = u < .5 ? 2 * u * u : 1 - 2 * (1 - u) ** 2; if (Math.abs(B[1] - A[1]) > 5) l.push([t, A[1] + (B[1] - A[1]) * q]); } return l; }) : [];
      return <div key={i} style={{position: 'absolute', inset: 0, transformOrigin: `${X}px ${pie}px`, transform: `translate(${p.x - X}px, ${p.y - pie}px) scale(${p.e})`}}><Iluminar x={X} y={Y} s={s} sol={L.sol} color={L.color} sombra={L.sombra} largo={L.largo} oscura={L.oscura}><Actor seed={i * 3} {...a} /></Iluminar>{!lluvia && pasos.map(([t, x]) => <Polvo key={t} at={t} x={x} y={pie} s={s * .22} />)}</div>; })}
    {polvo.map((p, i) => { const q = piso(p.x, p.y); return <Polvo key={i} {...p} x={q.x} y={q.y} />; })}{lluvia > 0 && <Lluvia fuerza={lluvia} />}{frente && <PrimerPlano tipo={frente} cam={cam} color={colorFrente} viento={lluvia ? 3 : 1} />}</Cine>}</FondoVivo>{children}</>;
};
