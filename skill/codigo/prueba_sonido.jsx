import React from 'react';
import {registerRoot, Composition, AbsoluteFill, Sequence, Audio, staticFile, useCurrentFrame} from 'remotion';
import {Bg, Figure, Pop, Camera, Empuje, Title, RedX, Check, Sfx, Voz, Musica, ramp} from './lib';
import TL from './demo_tl.json';
const b = (k) => TL[k].start;
const fin = (k) => TL[k].start + TL[k].dur;   // fin de la frase: ahi van los efectos fuertes
const c = (k) => b(k) - 9;   // el corte cae en el hueco entre frases
const Esc = ({de, a, kind, entra, sale, children}) => <Sequence from={de} durationInFrames={a - de + (sale ? 13 : 0)}><Empuje dur={a - de} entra={entra || null} sale={sale || null}><Bg kind={kind} /><Camera dur={a - de + 13} zoom={[1, 1.1]}>{children}</Camera></Empuje></Sequence>;
const Rayo = ({at}) => { const k = useCurrentFrame() - at; return k < 0 || k > 9 ? null : <AbsoluteFill style={{background: '#fff', opacity: [1, .9, .25, .8, .5, .35, .2, .1, .05, 0][k]}} />; };
const Choque = ({at, x, y}) => { const k = useCurrentFrame() - at; return k < 0 || k > 8 ? null : <div style={{position: 'absolute', left: x - 90, top: y - 90, width: 180, height: 180, borderRadius: 90, background: 'radial-gradient(circle,#fff,#FFD45E 40%,transparent 70%)', transform: `scale(${1 + k * .15})`, opacity: 1 - k / 9}} />; };
const Golpes = () => { const f = useCurrentFrame(); const h0 = fin('b4') - b('b4') + 10; const hits = [h0, h0 + 13]; const d = Math.max(0, ...hits.map((h) => Math.max(0, 1 - Math.abs(f - h) / 8))); return <>
  <Figure x={360 + d * 90} y={1150} s={2.1} pose="point" dress={{type: 'armor', c1: '#8C8F96', c2: '#7A1F2B'}} /><Figure x={740 - d * 90} y={1150} s={2.1} flip pose="point" dress={{type: 'armor', c1: '#6B5A3A', c2: '#2F4F9E'}} />
  {hits.map((h) => <React.Fragment key={h}><Choque at={h} x={550} y={1120} /></React.Fragment>)}</>; };
const T = ({at, children, y = 420}) => <><Title at={at} y={y} size={92}>{children}</Title></>;
// SONIDO (medido en los shorts de referencia): voz casi sin pausas + musica con pulso, pareja + barrido en cada empuje + UN efecto por escena, pegado a lo que se ve. Sin ambiente.
const LUZ = fin('b5') + 1, RAYO = fin('b1') + 1, TILDE = fin('b6') + 3;   // los efectos protagonistas caen apenas termina la frase
const Sonido = () => <><Voz tl={TL} /><Musica name="default" de={0} a={TL._total + 20} vol={0.4} desde={301} ent={1} sal={18} />
  {[['b2', 't_viento'], ['b3', 't_tela'], ['b4', 't_espada'], ['b5', 't_piedra'], ['b6', 't_pagina']].map(([k, n]) => <Sfx key={k} at={c(k) + 6} name={n} vol={0.4} />)}
  <Sfx at={RAYO} name="61_trueno" vol={0.5} len={75} /><Sfx at={b('b2') + 9} name="01_pop_texto" vol={0.45} /><Sfx at={b('b3') + 26} name="40_rechazo" vol={0.45} />
  <Sfx at={fin('b4') + 1} name="129_espada_choque_metal" vol={0.5} len={40} /><Sfx at={fin('b4') + 14} name="129_espada_choque_metal" vol={0.42} />
  <Sfx at={LUZ} name="07_impacto" vol={0.5} /><Sfx at={TILDE} name="i_bien" vol={0.55} /></>;
const Demo = () => { const f = useCurrentFrame(); return <AbsoluteFill style={{background: '#000'}}>
  <Esc de={0} a={c('b2')} kind="blue" sale="arriba"><T at={4}>Jerusalén</T><Figure x={540} y={1200} s={2.4} pose={f > RAYO ? 'handsHead' : 'idle'} poseT={ramp(f, RAYO, RAYO + 5)} /><Rayo at={RAYO} /></Esc>
  <Esc de={c('b2')} a={c('b3')} kind="sepia" entra="arriba" sale="izq"><Pop at={17}><Figure x={540} y={1150} s={2.6} acc={{hat: 'crown'}} dress={{type: 'royal', c1: '#7A1F2B', c2: '#C9A227'}} /></Pop><T at={28}>Un rey</T></Esc>
  <Esc de={c('b3')} a={c('b4')} kind="blue" entra="izq" sale="arriba"><Figure x={540} y={1150} s={2.6} acc={{hat: 'crown'}} dress={{type: 'royal', c1: '#7A1F2B', c2: '#C9A227'}} /><RedX at={35} x={540} y={1120} size={420} /></Esc>
  <Esc de={c('b4')} a={c('b5')} kind="sepia" entra="arriba" sale="izq"><Golpes /></Esc>
  <Esc de={c('b5')} a={c('b6')} kind="space" entra="izq" sale="arriba"><Rayo at={LUZ - c('b5')} />{f < LUZ && <div style={{filter: 'brightness(.28)'}}><Figure x={540} y={1150} s={3} acc={{hat: 'crown'}} dress={{type: 'royal', c1: '#7A1F2B', c2: '#C9A227'}} /></div>}{f >= LUZ && <Figure x={540} y={1150} s={3} pose="up" acc={{hat: 'crown'}} dress={{type: 'royal', c1: '#7A1F2B', c2: '#C9A227'}} />}</Esc>
  <Esc de={c('b6')} a={TL._total + 20} kind="sepia" entra="arriba"><T at={12}>En pie</T><Check at={TILDE - c('b6') - 3} x={540} y={1000} size={360} /></Esc>
  <Sonido /></AbsoluteFill>; };
const Tst = () => <AbsoluteFill>{['01_pop_texto', '04_whoosh_corto', '05_whoosh_largo', '07_impacto', '61_trueno', '80_puerta_pesada', '129_espada_choque_metal', 'p_luz'].map((n, i) => <Sfx key={n} at={60 + i * 150} name={n} vol={0.5} />)}<Sfx at={0} hit={1320} name="09_subida_corta" /></AbsoluteFill>;
registerRoot(() => <><Composition id="Demo" component={Demo} durationInFrames={TL._total + 20} fps={30} width={1080} height={1920} /><Composition id="Tst" component={Tst} durationInFrames={1400} fps={30} width={64} height={64} /></>);
