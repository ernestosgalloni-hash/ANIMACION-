// SUBTITULOS del canal: la misma letra y el mismo recuadro que las miniaturas. Datos: subtitulos.py.
// <Subtitulos datos={SUB} serie="at" /> al final de la composicion, sobre todo lo demas. `ocultar={[[120, 190]]}`: tramos con texto propio en pantalla (versiculo, titulo, cartel).
import '@fontsource/anton/400.css';
import React from 'react';import {useCurrentFrame, spring} from 'remotion';import {SERIES} from './miniatura';
export const Subtitulos = ({datos, serie = 'at', y = 1420, ocultar = [], size = 92}) => {
  const f = useCurrentFrame(), g = datos.find((d) => f >= d.de && f < d.a);
  if (!g || ocultar.some(([a, b]) => f >= a && f < b)) return null;
  const color = SERIES[serie][1], e = spring({frame: f - g.de, fps: 30, config: {damping: 15, stiffness: 260}, durationInFrames: 9});
  const largo = Math.max(...g.p.map((w) => w.w.length)), px = Math.min(size, 840 / (largo * .46));
  const tr = []; g.p.forEach((w) => { const u = tr[tr.length - 1]; if (w.k && u && u.k) { u.w += ' ' + w.w; } else tr.push({...w}); });
  return <div style={{position: 'absolute', left: 110, width: 860, top: y, transform: `translateY(-50%) scale(${.9 + .1 * e})`, opacity: Math.min(1, .3 + e), textAlign: 'center', textWrap: 'balance', fontFamily: 'Anton', fontSize: px, lineHeight: 1.22, textTransform: 'uppercase', color: '#fff'}}>{tr.map((w, i) => {
    if (!w.k) return <React.Fragment key={i}><span style={{WebkitTextStroke: '10px rgba(8,5,14,.82)', paintOrder: 'stroke fill', textShadow: '0 6px 18px rgba(0,0,0,.55)'}}>{w.w}</span>{' '}</React.Fragment>;
    const k = spring({frame: f - w.t, fps: 30, config: {damping: 11, stiffness: 240}, durationInFrames: 12});
    return <React.Fragment key={i}><span style={{display: 'inline-block', background: color, padding: '0 20px 2px', margin: '4px 2px', transform: `rotate(-2deg) scale(${.82 + .18 * k})`, textShadow: '0 4px 0 rgba(0,0,0,.28)', boxShadow: '0 10px 24px rgba(0,0,0,.45)'}}>{w.w}</span>{' '}</React.Fragment>; })}</div>; };
