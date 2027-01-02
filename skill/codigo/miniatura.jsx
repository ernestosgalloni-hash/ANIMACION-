// MINIATURAS del canal. Siempre la misma estructura: etiqueta de serie + titulo de 2 renglones arriba, UN personaje grande al centro, fondo del tema desenfocado.
import '@fontsource/anton/400.css';
import React from 'react';import {AbsoluteFill, Img, staticFile} from 'remotion';import {Figure, Emote} from './lib';import {Iluminar, LUCES} from './luz';
export const SERIES = {at: ['ANTIGUO TESTAMENTO', '#F2A31B'], nt: ['NUEVO TESTAMENTO', '#2E9BE6'], historia: ['HISTORIA DE LA IGLESIA', '#E23B2E'], interpreta: ['CÓMO SE INTERPRETA', '#8E5BE8']};
const Titulo = ({lineas, color, y, ancho = 910}) => { let yy = y; return <>{lineas.map((l, i) => { const fuerte = l.startsWith('*'), t = l.replace('*', ''), size = Math.min(fuerte ? 250 : 190, ancho / (t.length * .43)); const top = yy; yy += size * 1.13 + (fuerte ? 26 : 8);
  return <div key={i} style={{position: 'absolute', top, left: 0, width: 1080, textAlign: 'center'}}><span style={{display: 'inline-block', fontFamily: 'Anton', fontSize: size, lineHeight: 1.13, padding: fuerte ? '0 34px 6px' : 0, color: '#fff', background: fuerte ? color : 'none', transform: fuerte ? 'rotate(-2deg)' : 'none', textShadow: fuerte ? '0 5px 0 rgba(0,0,0,.28)' : '0 0 34px rgba(0,0,0,.75), 0 8px 0 rgba(0,0,0,.6)', WebkitTextStroke: fuerte ? 0 : '3px rgba(0,0,0,.55)', boxShadow: fuerte ? '0 14px 34px rgba(0,0,0,.5)' : 'none'}}>{t}</span></div>; })}</>; };
export const Miniatura = ({fondo, serie = 'at', lineas, luz = 'dia', personaje, estilo = 'A', foco = '50% 40%', zoomF = 1.2, fondoY = 180, emote, alto = 0, s = 4.55, x = 540, y = 1600, giro = -4, cabeza = 6}) => {
  const L = LUCES[luz], [nombre, color] = SERIES[serie], B = estilo === 'B';
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <AbsoluteFill style={{filter: 'contrast(1.1) saturate(1.16)'}}>
      <Img src={staticFile(fondo)} style={{position: 'absolute', width: 1080, height: 1920, objectFit: 'cover', objectPosition: foco, transform: `translateY(${fondoY}px) scale(${zoomF * 1.02})`, transformOrigin: '50% 62%', filter: `blur(${B ? 7 : 1.6}px) saturate(${B ? .25 : L.sat ?? 1.1}) brightness(${B ? 1.15 : 1.12})`}} />
      {L.tinte && !B && <AbsoluteFill style={{background: L.tinte, mixBlendMode: 'multiply'}} />}
      {B && <AbsoluteFill style={{background: color, mixBlendMode: 'multiply'}} />}{B && <AbsoluteFill style={{background: 'rgba(14,8,20,.16)'}} />}
      {B && <svg width="1080" height="1920" style={{position: 'absolute'}}><defs><radialGradient id="ry"><stop offset=".25" stopColor="#fff" stopOpacity=".34" /><stop offset="1" stopColor="#fff" stopOpacity="0" /></radialGradient></defs>{Array.from({length: 18}, (_, i) => <path key={i} d="M0 0 L-95 -1300 L95 -1300 Z" fill="url(#ry)" transform={`translate(540 1180) rotate(${i * 20 + 5})`} />)}<circle cx="540" cy="1180" r="350" fill={color} /><circle cx="540" cy="1180" r="350" fill="none" stroke="#fff" strokeWidth="16" /></svg>}
      {!B && <AbsoluteFill style={{background: `radial-gradient(circle at 50% 62%, ${L.color}aa, transparent 44%)`, mixBlendMode: 'screen'}} />}
      <AbsoluteFill style={{background: 'linear-gradient(rgba(8,5,14,.72), rgba(8,5,14,.5) 30%, transparent 44%, transparent 80%, rgba(8,5,14,.5))'}} />
      <AbsoluteFill style={{transform: `rotate(${giro}deg)`, transformOrigin: '540px 1900px', filter: `drop-shadow(0 0 26px ${B ? 'rgba(0,0,0,.55)' : L.color + 'cc'})`}}><Iluminar x={x} y={y} s={s} sol={L.sol} color={L.color} sombra={L.sombra} oscura={0} fuerza={.85}><Figure x={x} y={y} s={s} bob={false} headRot={cabeza} {...personaje} /></Iluminar></AbsoluteFill>
      {emote && <Emote at={-40} x={x + 20} y={y - 92 * s - alto} s={s * .5} type={emote} snd={null} />}
    </AbsoluteFill>
    <div style={{position: 'absolute', top: 262, width: 1080, textAlign: 'center'}}><span style={{display: 'inline-block', fontFamily: 'Montserrat', fontWeight: 900, fontSize: 36, letterSpacing: 3, color: '#fff', background: 'rgba(8,5,14,.72)', borderBottom: `8px solid ${color}`, padding: '8px 24px'}}>{nombre}</span></div>
    <Titulo lineas={lineas} color={color} y={352} />
    <AbsoluteFill style={{boxShadow: `inset 0 0 0 18px ${color}`}} />
  </AbsoluteFill>; };
