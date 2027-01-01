// LUZ: le da a las figuras dibujadas volumen, textura de tela, borde iluminado y sombra en el piso, y a toda la escena aire y color de cine.
import React, {useId} from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
/** sol = [azimut, altura] en grados (0 = derecha, 90 = abajo, 180 = izquierda, 270 = arriba). piso = y del suelo donde apoyan los pies. */
export const Iluminar = ({sol = [215, 38], color = '#FFE2B0', sombra = '#3A2A3E', piso = 1500, largo = 0.55, textura = 1, children}) => {
  const id = useId().replace(/:/g, ''); const a = (sol[0] * Math.PI) / 180, dx = Math.cos(a), dy = Math.sin(a);
  return <>
    <svg width="0" height="0" style={{position: 'absolute'}}>
      <filter id={`v${id}`} x="0" y="0" width="100%" height="100%" colorInterpolationFilters="sRGB">
        <feGaussianBlur in="SourceAlpha" stdDeviation="26" result="h" />
        <feDiffuseLighting in="h" surfaceScale="22" diffuseConstant="1.15" lightingColor={color} result="dif"><feDistantLight azimuth={sol[0]} elevation={sol[1]} /></feDiffuseLighting>
        <feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  .3 .6 .1 0 0" result="lum" />
        <feTurbulence type="fractalNoise" baseFrequency="0.55 0.16" numOctaves="3" seed="4" result="hilo" />
        <feDiffuseLighting in="hilo" surfaceScale={0.55 * textura} diffuseConstant="1.27" lightingColor="#fff" result="tela"><feDistantLight azimuth={sol[0]} elevation="52" /></feDiffuseLighting>
        <feGaussianBlur in="lum" stdDeviation="2.2" result="rel" />
        <feDiffuseLighting in="rel" surfaceScale="2.6" diffuseConstant="1.31" lightingColor="#fff" result="detalle"><feDistantLight azimuth={sol[0]} elevation="50" /></feDiffuseLighting>
        <feBlend in="SourceGraphic" in2="tela" mode="multiply" result="m1" /><feBlend in="m1" in2="detalle" mode="multiply" result="m2" />
        <feFlood floodColor={sombra} floodOpacity=".62" /><feBlend in2="dif" mode="screen" result="amb" /><feBlend in="m2" in2="amb" mode="multiply" result="m3" />
        <feOffset in="SourceAlpha" dx={-dx * 9} dy={-dy * 9} result="o" /><feGaussianBlur in="o" stdDeviation="5" result="ob" /><feComposite in="SourceAlpha" in2="ob" operator="out" result="borde" />
        <feFlood floodColor="#FFF0CC" floodOpacity=".95" /><feComposite in2="borde" operator="in" result="bc" /><feBlend in="bc" in2="m3" mode="screen" result="fin" /><feComposite in="fin" in2="SourceAlpha" operator="in" />
      </filter>
    </svg>
    <AbsoluteFill style={{transformOrigin: `540px ${piso}px`, transform: `skewX(${dx * 48}deg) scaleY(${-largo})`, filter: 'brightness(0) blur(9px)', opacity: 0.5, WebkitMaskImage: `linear-gradient(transparent ${piso - 900}px, #000 ${piso}px)`}}>{children}</AbsoluteFill>
    <AbsoluteFill style={{filter: `url(#v${id})`}}>{children}</AbsoluteFill></>;
};
/** Aire y revelado: neblina a la altura del horizonte, rayos desde el sol, polvo, grano, vineta y color (sombras frias, luces calidas). */
export const Cine = ({sol = [215, 38], niebla = 0.35, horizonte = 1050, rayos = 0.5, children}) => {
  const f = useCurrentFrame(); const id = useId().replace(/:/g, ''); const izq = Math.cos((sol[0] * Math.PI) / 180) < 0;
  return <AbsoluteFill style={{filter: 'contrast(1.1) saturate(1.06)'}}>{children}
    <AbsoluteFill style={{background: `linear-gradient(transparent ${horizonte - 500}px, rgba(255,214,150,${niebla}) ${horizonte}px, transparent ${horizonte + 420}px)`, mixBlendMode: 'screen'}} />
    <AbsoluteFill style={{background: `conic-gradient(from ${izq ? 95 : 205}deg at ${izq ? '-8%' : '108%'} -6%, transparent 0deg, rgba(255,226,170,.5) 9deg, transparent 15deg, rgba(255,226,170,.32) 23deg, transparent 31deg, rgba(255,226,170,.42) 40deg, transparent 52deg)`, mixBlendMode: 'screen', opacity: rayos, filter: 'blur(16px)'}} />
    {Array.from({length: 46}, (_, i) => { const r = (k) => { const q = Math.sin(i * 91.7 + k * 37.3) * 43758.5; return q - Math.floor(q); }; const z = r(3); return <div key={i} style={{position: 'absolute', left: (r(1) * 1180 + f * (0.3 + z)) % 1180 - 50, top: (r(2) * 1920 - f * 0.4 * z + 1920) % 1920, width: 3 + z * 7, height: 3 + z * 7, borderRadius: 9, background: '#FFE9BE', opacity: .15 + .4 * r(4), filter: `blur(${1 + z * 2.5}px)`}} />; })}
    <AbsoluteFill style={{background: 'linear-gradient(rgba(255,190,110,.16), rgba(30,40,80,.24))', mixBlendMode: 'soft-light'}} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 46%, transparent 48%, rgba(12,8,20,.62))'}} />
    <svg width="1080" height="1920" style={{position: 'absolute', mixBlendMode: 'overlay', opacity: .2}}><filter id={`g${id}`}><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed={f % 12} /><feColorMatrix type="saturate" values="0" /></filter><rect width="1080" height="1920" filter={`url(#g${id})`} /></svg>
  </AbsoluteFill>;
};
