// SUBTITULOS del canal: discretos, un renglon chico al pie. Misma letra que las miniaturas; la palabra clave va en el color de la serie, sin recuadro. Datos: subtitulos.py.
// <Subtitulos datos={SUB} serie="at" /> al final de la composicion. `ocultar={[[120, 190]]}`: tramos con texto propio en pantalla (versiculo, titulo, cartel). `tinta={[[a, b]]}`: tramos sobre pergamino o papel claro, con letra oscura.
import '@fontsource/anton/400.css';
import React from 'react';import {useCurrentFrame} from 'remotion';
const CLARO = {at: '#FFC04D', nt: '#7CC4FF', historia: '#FF8A7A', interpreta: '#C4A3FF'};      // el color de cada serie, aclarado para que se lea sobre cualquier fondo
export const Subtitulos = ({datos, serie = 'at', y = 1530, ocultar = [], tinta = [], size = 56}) => {
  const f = useCurrentFrame(), i = datos.findIndex((d) => f >= d.de && f < d.a), g = datos[i];
  if (!g || ocultar.some(([a, b]) => f >= a && f < b)) return null;
  const largo = g.p.map((w) => w.w).join(' ').length, px = Math.min(size, 860 / (largo * .46));
  const ti = tinta.some(([a, b]) => f >= a && f < b), base = ti ? '#2E1C0E' : '#fff', clave = ti ? '#A3201C' : CLARO[serie];      // sobre pergamino o papel: letra de tinta
  return <div style={{position: 'absolute', left: 90, width: 900, top: y, transform: 'translateY(-50%)', opacity: Math.min(1, (f - g.de + 1) / 3), textAlign: 'center', whiteSpace: 'nowrap', fontFamily: 'Anton', fontSize: px, lineHeight: 1.2, letterSpacing: .8, color: base, WebkitTextStroke: ti ? '6px rgba(246,234,208,.85)' : '5px rgba(8,5,14,.6)', paintOrder: 'stroke fill', textShadow: ti ? 'none' : '0 2px 12px rgba(0,0,0,.55)'}}>
    {g.p.map((w, k) => <span key={k} style={{color: w.k ? clave : base}}>{w.w}{k < g.p.length - 1 ? ' ' : ''}</span>)}</div>; };
