import React from 'react';import {registerRoot, Composition, AbsoluteFill, Sequence} from 'remotion';
import {Empuje, Sfx, Voz, Banda, Title} from './lib';import {EscenaViva} from './luz';import FIT from './fit_demo.json';import TL from './demo2_tl.json';
const b = (k) => TL[k].start, fin = (k) => TL[k].start + TL[k].dur, c = (k) => b(k) - 7, FIN = TL._total + 26;
const hat = (id) => ({id, dir: 'tocados', ...FIT[id]});
const REY = {seed: 0, alto: 80, capa: '#8E6A1E', photoHat: hat('corona'), acc: {hair: 'short', hairC: '#3B2A1C', beard: 'short', beardC: '#3B2A1C'}, dress: {type: 'robe', c1: '#2F4F9E', c2: '#C9A227', belt: 'sash'}};
const JUDA = {alto: 80, photoHat: hat('casco_israelita'), dress: {type: 'armor', c1: '#9A8156', c2: '#2F4F9E'}};
const ASI = {alto: 150, photoHat: hat('casco_asirio_conico'), acc: {beard: 'assyrian', beardC: '#1E1A17', hair: 'short', hairC: '#1E1A17'}, dress: {type: 'robe', c1: '#7A1F2B', c2: '#3A2A22', belt: 'sash'}};
const Esc = ({de, a, entra, sale, ...p}) => <Sequence from={de} durationInFrames={a - de + (sale ? 13 : 0)}><Empuje dur={a - de} entra={entra || null} sale={sale || null}><EscenaViva dur={a - de + 13} {...p} /></Empuje></Sequence>;
const E = {s2: c('b2'), s4: c('b4'), s5: c('b5'), s6: c('b6'), s7: c('b7')};
const grito = b('b4') + Math.round(TL.b4.dur * .52) - E.s4, reza = b('b5') + Math.round(TL.b5.dur * .6) - E.s5;
const Demo = () => <AbsoluteFill style={{background: '#000'}}>
  <Esc de={0} a={E.s2} sale="izq" fondo="fondos/sitiada.jpg" luz="atardecer" mov={110} zoom={.08} frente="pasto" pasa="nubes" actores={[{...REY, x: 380, y: 1300, s: 2.05, emo: [[0, 'mira', 0]]}, {...JUDA, x: 760, y: 1330, s: 1.9, seed: 4, flip: true}]} />
  <Esc de={E.s2} a={E.s4} entra="izq" sale="arriba" fondo="fondos/valle.jpg" luz="fuego" mov={-90} zoom={.1} frente="rocas" actores={[[200, 1120, 1.45], [890, 1130, 1.45], [540, 1290, 2.1]].map(([x, y, s], i) => ({...ASI, seed: i * 5, x, y, s, va: [[0, x - 260], [62 + i * 6, x]], emo: i === 2 ? [[0, 'calma'], [b('b3') - E.s2 + 4, 'decision', 0]] : undefined}))} />
  <Esc de={E.s4} a={E.s5} entra="arriba" sale="der" fondo="fondos/sitiada.jpg" luz="dia" mov={80} zoom={.07} frente="pasto" pasa="nubes" polvo={[{at: grito + 3, x: 380, y: 1628}]} actores={[{...ASI, seed: 0, x: 330, y: 1330, s: 2, emo: [[0, 'habla', 0], [grito, 'enojo', 1]]}, {...JUDA, x: 790, y: 1340, s: 1.9, seed: 3, flip: true, emo: [[0, 'escucha', 0], [grito + 12, 'miedo', 2]]}]} />
  <Esc de={E.s5} a={E.s6} entra="der" sale="izq" fondo="fondos/murallas.jpg" luz="noche" mov={-60} zoom={.1} actores={[{...REY, x: 540, y: 1290, s: 2.3, emo: [[0, 'calma'], [reza, 'suplica', 0]]}]} />
  <Esc de={E.s6} a={E.s7} entra="izq" sale="arriba" fondo="fondos/valle.jpg" luz="noche" mov={70} zoom={.12} frente="pasto" actores={[{...ASI, x: 300, y: 1180, s: 1.5, seed: 8, emo: [[0, 'mira', 0]]}]} />
  <Esc de={E.s7} a={FIN} entra="arriba" fondo="fondos/sitiada.jpg" luz="gloria" mov={90} zoom={.06} frente="pasto" actores={[{...REY, x: 350, y: 1310, s: 2.05, emo: [[0, 'mira', 1], [b('b7') - E.s7 + 30, 'alegria', 0]]}, {...JUDA, x: 770, y: 1335, s: 1.9, seed: 1, flip: true, emo: [[0, 'mira', 0], [b('b7') - E.s7 + 42, 'alegria', 1]]}]} />
  <Voz tl={TL} /><Banda hasta={FIN} tramos={[[0, 'misterio'], [E.s2, 'peligro'], [E.s5, 'esperanza', {corte: 6}], [E.s6, 'revelacion', {corte: 14}], [E.s7, 'triunfo']]} />
  <Sfx at={E.s2 + 5} name="t_fuego" /><Sfx at={E.s4 + 5} name="t_metal" /><Sfx at={E.s5 + 5} name="t_viento" /><Sfx at={E.s6 + 5} name="t_suave1" /><Sfx at={E.s7 + 5} name="t_cristal" />
  <Sfx at={fin('b1') - 14} name="130_campanas_lejanas" vol={.42} len={50} /><Sfx at={b('b2') + 8} name="108_cuerno_epico" vol={.45} len={70} /><Sfx at={fin('b6') + 1} name="07_impacto" vol={.5} /><Sfx at={fin('b7') + 1} name="54_aplauso" vol={.4} len={40} />
</AbsoluteFill>;
registerRoot(() => <Composition id="Demo" component={Demo} durationInFrames={FIN} fps={30} width={1080} height={1920} />);
