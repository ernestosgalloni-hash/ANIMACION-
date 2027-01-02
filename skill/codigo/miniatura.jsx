// MINIATURAS del canal. Siempre la misma estructura: etiqueta de serie + titulo de 2 renglones arriba, UN personaje grande al centro (o dos enfrentados, con `rival`), fondo del lugar del tema.
import '@fontsource/anton/400.css';
import React from 'react';import {AbsoluteFill, Img, Sequence, staticFile} from 'remotion';import {Figure, Emote} from './lib';import {Iluminar, LUCES} from './luz';
export const SERIES = {at: ['ANTIGUO TESTAMENTO', '#F2A31B'], nt: ['NUEVO TESTAMENTO', '#2E9BE6'], historia: ['HISTORIA DE LA IGLESIA', '#E23B2E'], interpreta: ['CÓMO SE INTERPRETA', '#8E5BE8']};
const Titulo = ({lineas, color, y, ancho = 910}) => { let yy = y; return <>{lineas.map((l, i) => { const fuerte = l.startsWith('*'), t = l.replace('*', ''), size = Math.min(fuerte ? 250 : 190, ancho / (t.length * .43)); const top = yy; yy += size * 1.13 + (fuerte ? 26 : 8);
  return <div key={i} style={{position: 'absolute', top, left: 0, width: 1080, textAlign: 'center'}}><span style={{display: 'inline-block', fontFamily: 'Anton', fontSize: size, lineHeight: 1.13, padding: fuerte ? '0 34px 6px' : 0, color: '#fff', background: fuerte ? color : 'none', transform: fuerte ? 'rotate(-2deg)' : 'none', textShadow: fuerte ? '0 5px 0 rgba(0,0,0,.28)' : '0 0 34px rgba(0,0,0,.75), 0 8px 0 rgba(0,0,0,.6)', WebkitTextStroke: fuerte ? 0 : '3px rgba(0,0,0,.55)', boxShadow: fuerte ? '0 14px 34px rgba(0,0,0,.5)' : 'none'}}>{t}</span></div>; })}</>; };
/** Etiqueta de arriba. Video suelto: el tipo de tema. Video de una serie: `saga={['Los bautistas', 2]}` muestra el nombre y el numero (nunca el total: la serie puede crecer). */
const Etiqueta = ({texto, numero, color}) => { const f = Math.min(numero ? 42 : 36, (numero ? 700 : 840) / (texto.length * .78)); const base = {display: 'flex', alignItems: 'center', fontFamily: 'Montserrat', fontWeight: 900, color: '#fff'};
  return <div style={{position: 'absolute', top: numero ? 250 : 262, width: 1080, display: 'flex', justifyContent: 'center', alignItems: 'stretch'}}><span style={{...base, fontSize: f, letterSpacing: 3, whiteSpace: 'nowrap', background: 'rgba(8,5,14,.72)', borderBottom: `8px solid ${color}`, padding: '8px 24px'}}>{texto}</span>{numero && <span style={{...base, fontSize: 62, lineHeight: 1, background: color, padding: '8px 26px', textShadow: '0 4px 0 rgba(0,0,0,.28)'}}>{numero}</span>}</div>; };
export const Miniatura = ({fondo, serie = 'at', saga = null, lineas, luz = 'dia', personaje, rival = null, foco = '50% 40%', zoomF = 1.2, fondoY = 180, emote, alto = 0, s = 4.55, x = 540, y = 1600, giro = -4, cabeza = 6}) => {
  const L = LUCES[luz], [nombre, color] = SERIES[serie];
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <AbsoluteFill style={{filter: 'contrast(1.1) saturate(1.16)'}}>
      <Img src={staticFile(fondo)} style={{position: 'absolute', width: 1080, height: 1920, objectFit: 'cover', objectPosition: foco, transform: `translateY(${fondoY}px) scale(${zoomF * 1.02})`, transformOrigin: '50% 62%', filter: `blur(1.6px) saturate(${L.sat ?? 1.1}) brightness(1.12)`}} />
      {L.tinte && <AbsoluteFill style={{background: L.tinte, mixBlendMode: 'multiply'}} />}
      {<AbsoluteFill style={{background: `radial-gradient(circle at 50% 62%, ${L.color}aa, transparent 44%)`, mixBlendMode: 'screen'}} />}
      <AbsoluteFill style={{background: 'linear-gradient(rgba(8,5,14,.72), rgba(8,5,14,.5) 30%, transparent 44%, transparent 80%, rgba(8,5,14,.5))'}} />
      {(rival ? [[personaje, 282, 1500, 3.95, 2, 5, false], [rival, 798, 1500, 3.95, -2, 5, true]] : [[personaje, x, y, s, giro, cabeza, false]]).map(([p, px, py, ps, g, c, flip], i) =>
        <AbsoluteFill key={i} style={{transform: `rotate(${g}deg)`, transformOrigin: `${px}px 1900px`, filter: `drop-shadow(0 0 26px ${L.color}cc)`}}><Iluminar x={px} y={py} s={ps} sol={L.sol} color={L.color} sombra={L.sombra} oscura={0} fuerza={.85}><Figure x={px} y={py} s={ps} bob={false} headRot={c} flip={flip} {...p} /></Iluminar></AbsoluteFill>)}
      {emote && !rival && <Emote at={-40} x={x + 20} y={y - 92 * s - alto} s={s * .5} type={emote} snd={null} />}
    </AbsoluteFill>
    <Etiqueta texto={saga ? saga[0].toUpperCase() : nombre} numero={saga ? saga[1] : null} color={color} />
    <Titulo lineas={lineas} color={color} y={352} />
    <AbsoluteFill style={{boxShadow: `inset 0 0 0 18px ${color}`}} />
  </AbsoluteFill>; };
/** Ultimos 4 cuadros del video: la miniatura, para poder elegirla como portada desde el celular si la cuenta no deja subir imagen. <Portada en={FIN} {...MINI} /> y sumar 4 a la duracion. */
export const Portada = ({en, ...p}) => <Sequence from={en} durationInFrames={4}><Miniatura {...p} /></Sequence>;
