// LUZ: volumen, tela, borde iluminado y sombra en el piso para las figuras 2D, sin cambiar sus colores ni su dibujo.
import React, {useId} from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
/** Envuelve a UN personaje. x, y, s = los mismos del personaje. sol = [azimut, altura] en grados: 180 = izquierda, 270 = arriba, 0 = derecha. */
export const Iluminar = ({x, y, s = 2, sol = [215, 42], color = '#FFE9C4', sombra = '#4A3A5C', largo = 0.5, textura = 1, fuerza = 1, oscura = 0.42, children}) => {
  const id = useId().replace(/:/g, ''); const a = (sol[0] * Math.PI) / 180, dx = Math.cos(a), dy = Math.sin(a), pie = y + 148 * s;
  const caja = {filterUnits: 'userSpaceOnUse', x: Math.round(x - 210 * s), y: Math.round(y - 330 * s), width: Math.round(420 * s), height: Math.round(500 * s), colorInterpolationFilters: 'sRGB'};
  const luz = (src, sc, k, el, col = '#fff', r) => <feDiffuseLighting in={src} surfaceScale={sc} diffuseConstant={k} lightingColor={col} result={r}><feDistantLight azimuth={sol[0]} elevation={el} /></feDiffuseLighting>;
  return <>
    <svg width="0" height="0" style={{position: 'absolute'}}><filter id={`v${id}`} {...caja}>
      <feColorMatrix in="SourceAlpha" type="matrix" values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 1.6 -.6" result="sil" />
      <feGaussianBlur in="sil" stdDeviation={9 * s} result="h" />{luz('h', 13 * s, 1.12, sol[1], '#fff', 'vol')}
      <feFlood floodColor={sombra} result="fs" /><feBlend in="fs" in2="vol" mode="screen" result="volc" />
      <feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 -.9 -1.2 -.5 2.15 0" result="noblanco" />
      <feTurbulence type="fractalNoise" baseFrequency={`${1.5 / s} ${1.1 / s}`} numOctaves="3" seed="4" result="hilo" />{luz('hilo', 1.0 * textura, 1.2, 57, '#fff', 'tela')}
      <feComposite in="tela" in2="noblanco" operator="in" result="telam" />
      <feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .3 .6 .1 0 0" result="lum" /><feGaussianBlur in="lum" stdDeviation={.9 * s} result="rel" />{luz('rel', 1.1 * s, 1.27, 52, '#fff', 'detalle')}
      <feBlend in="telam" in2="SourceGraphic" mode="multiply" result="m1" /><feComposite in="detalle" in2="noblanco" operator="in" result="detm" /><feBlend in="detm" in2="m1" mode="multiply" result="m2" /><feBlend in="m2" in2="volc" mode="multiply" result="m3" />
      <feComposite in="m3" in2="SourceGraphic" operator="arithmetic" k1="0" k2={fuerza} k3={1 - fuerza} k4="0" result="m4" />
      <feOffset in="sil" dx={-dx * 3.2 * s} dy={-dy * 3.2 * s} result="o" /><feGaussianBlur in="o" stdDeviation={1.7 * s} result="ob" /><feComposite in="sil" in2="ob" operator="out" result="borde" /><feFlood floodColor={color} floodOpacity=".8" /><feComposite in2="borde" operator="in" result="bc" /><feBlend in="bc" in2="m4" mode="screen" result="m5" />
      <feOffset in="sil" dx={dx * 3 * s} dy={-2 * s} result="o2" /><feGaussianBlur in="o2" stdDeviation={2.2 * s} result="ob2" /><feComposite in="sil" in2="ob2" operator="out" result="b2" /><feFlood floodColor="#9DB4E8" floodOpacity=".28" /><feComposite in2="b2" operator="in" result="bf" /><feBlend in="bf" in2="m5" mode="screen" result="fin" />
      <feComposite in="fin" in2="SourceAlpha" operator="in" /></filter></svg>
    <AbsoluteFill style={{transformOrigin: `${x}px ${pie}px`, transform: `skewX(${-dx * 48}deg) scaleY(${-largo})`, filter: `brightness(0) blur(${4 * s}px)`, opacity: oscura, WebkitMaskImage: `linear-gradient(transparent ${pie - 300 * s}px, #000 ${pie - 20 * s}px)`}}>{children}</AbsoluteFill>
    <div style={{position: 'absolute', left: x - 95 * s, top: pie - 16 * s, width: 210 * s, height: 36 * s, borderRadius: '50%', background: 'radial-gradient(rgba(25,12,8,.55), rgba(25,12,8,.28) 45%, transparent 72%)'}} />
    <AbsoluteFill style={{filter: `url(#v${id})`}}>{children}</AbsoluteFill></>;
};
/** Aire y revelado: neblina a la altura del horizonte, rayos desde el sol, polvo, grano, vineta y color (sombras frias, luces calidas). */
export const Cine = ({sol = [215, 38], niebla = 0.35, horizonte = 1050, rayos = 0.5, fondo = null, children}) => {
  const f = useCurrentFrame(); const id = useId().replace(/:/g, ''); const izq = Math.cos((sol[0] * Math.PI) / 180) < 0;
  return <AbsoluteFill style={{filter: 'contrast(1.06) saturate(1.06)'}}>{fondo}
    <AbsoluteFill style={{background: `linear-gradient(transparent ${horizonte - 500}px, rgba(255,214,150,${niebla}) ${horizonte}px, transparent ${horizonte + 420}px)`, mixBlendMode: 'screen'}} />{children}
    <AbsoluteFill style={{background: `conic-gradient(from ${izq ? 95 : 205}deg at ${izq ? '-8%' : '108%'} -6%, transparent 0deg, rgba(255,226,170,.5) 9deg, transparent 15deg, rgba(255,226,170,.32) 23deg, transparent 31deg, rgba(255,226,170,.42) 40deg, transparent 52deg)`, mixBlendMode: 'screen', opacity: rayos, filter: 'blur(16px)'}} />
    {Array.from({length: 46}, (_, i) => { const r = (k) => { const q = Math.sin(i * 91.7 + k * 37.3) * 43758.5; return q - Math.floor(q); }; const z = r(3); return <div key={i} style={{position: 'absolute', left: (r(1) * 1180 + f * (0.3 + z)) % 1180 - 50, top: (r(2) * 1920 - f * 0.4 * z + 1920) % 1920, width: 3 + z * 7, height: 3 + z * 7, borderRadius: 9, background: '#FFE9BE', opacity: .15 + .4 * r(4), filter: `blur(${1 + z * 2.5}px)`}} />; })}
    <AbsoluteFill style={{background: 'linear-gradient(rgba(255,190,110,.16), rgba(30,40,80,.24))', mixBlendMode: 'soft-light'}} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 46%, transparent 48%, rgba(12,8,20,.48))'}} />
    <svg width="1080" height="1920" style={{position: 'absolute', mixBlendMode: 'overlay', opacity: .13}}><filter id={`g${id}`}><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed={f % 12} /><feColorMatrix type="saturate" values="0" /></filter><rect width="1080" height="1920" filter={`url(#g${id})`} /></svg>
  </AbsoluteFill>;
};
