import React from 'react';
import {registerRoot, Composition, AbsoluteFill, Sequence, Audio, staticFile, useCurrentFrame} from 'remotion';
import {Bg, Figure, Pop, Camera, Fade, Title, RedX, Check, Sfx, Voz, Musica, ramp} from './lib';
import TL from './demo_tl.json';
const b = (k) => TL[k].start;
const fin = (k) => TL[k].start + TL[k].dur;   // fin de la frase: ahi van los efectos fuertes
const Esc = ({de, a, kind, children}) => <Sequence from={de} durationInFrames={a - de + 12}><Fade n={de ? 12 : 1}><Bg kind={kind} /><Camera dur={a - de}>{children}</Camera></Fade></Sequence>;
const Rayo = ({at}) => { const k = useCurrentFrame() - at; return k < 0 || k > 9 ? null : <AbsoluteFill style={{background: '#fff', opacity: [1, .9, .25, .8, .5, .35, .2, .1, .05, 0][k]}} />; };
const Choque = ({at, x, y}) => { const k = useCurrentFrame() - at; return k < 0 || k > 8 ? null : <div style={{position: 'absolute', left: x - 90, top: y - 90, width: 180, height: 180, borderRadius: 90, background: 'radial-gradient(circle,#fff,#FFD45E 40%,transparent 70%)', transform: `scale(${1 + k * .15})`, opacity: 1 - k / 9}} />; };
const Golpes = () => { const f = useCurrentFrame(); const d0 = fin('b4') - b('b4') + 10; const hits = [d0 + 4, d0 + 20]; const d = Math.max(0, ...hits.map((h) => Math.max(0, 1 - Math.abs(f - h) / 8))); return <>
  <Figure x={360 + d * 90} y={1150} s={2.1} pose="point" dress={{type: 'armor', c1: '#8C8F96', c2: '#7A1F2B'}} /><Figure x={740 - d * 90} y={1150} s={2.1} flip pose="point" dress={{type: 'armor', c1: '#6B5A3A', c2: '#2F4F9E'}} />
  {hits.map((h) => <React.Fragment key={h}><Choque at={h} x={550} y={1120} /><Sfx at={h} name="129_espada_choque_metal" vol={h === hits[0] ? 0.35 : 0.25} /></React.Fragment>)}</>; };
const T = ({at, children, y = 420}) => <><Title at={at} y={y} size={92}>{children}</Title></>;
const Demo = () => { const f = useCurrentFrame(); return <AbsoluteFill style={{background: '#000'}}>
  <Esc de={0} a={b('b2') - 10} kind="blue"><T at={12}>Jerusalén</T><Figure x={540} y={1200} s={2.4} pose="idle" /><Rayo at={fin('b1') + 5} /><Sfx at={fin('b1') + 5} name="61_trueno" vol={0.4} /><Sfx at={0} name="59_viento" vol={0.4} /></Esc>
  <Sfx at={b('b2') - 2} name="t_suave1" vol={0.4} />
  <Esc de={b('b2') - 10} a={b('b3') - 10} kind="sepia"><Sfx at={12} name="i_aparece" vol={0.4} /><Pop at={10}><Figure x={540} y={1150} s={2.6} pose="idle" acc={{hat: 'crown'}} dress={{type: 'royal', c1: '#7A1F2B', c2: '#C9A227'}} /></Pop><T at={28}>Un rey</T></Esc>
  <Sfx at={b('b3') - 2} name="t_suave2" vol={0.4} />
  <Esc de={b('b3') - 10} a={b('b4') - 10} kind="blue"><Figure x={540} y={1150} s={2.6} pose="idle" /><Sfx at={33} name="i_mal" vol={0.4} /><RedX at={30} x={540} y={1050} size={420} /></Esc>
  <Sfx at={b('b4') - 2} name="t_suave1" vol={0.4} />
  <Esc de={b('b4') - 10} a={b('b5') - 10} kind="sepia"><Golpes /></Esc>
  <Sfx at={b('b5') - 2} name="t_suave2" vol={0.4} />
  <Esc de={b('b5') - 10} a={b('b6') - 10} kind="space"><Rayo at={fin('b5') - b('b5') + 14} /><Sfx at={fin('b5') - b('b5') + 14} name="07_impacto" vol={0.35} />{f > fin('b5') + 9 && <Figure x={540} y={1150} s={3} pose="idle" acc={{hat: 'crown'}} />}</Esc>
  <Sfx at={b('b6') - 2} name="t_suave1" vol={0.4} />
  <Esc de={b('b6') - 10} a={TL._total + 20} kind="sepia"><T at={10}>En pie</T><Sfx at={38} name="i_bien" vol={0.4} /><Check at={34} x={540} y={1000} size={360} /></Esc>
  <Voz tl={TL} /><Musica name="tension" /></AbsoluteFill>; };
const Tst = () => <AbsoluteFill>{['01_pop_texto', '04_whoosh_corto', '05_whoosh_largo', '07_impacto', '61_trueno', '80_puerta_pesada', '129_espada_choque_metal', 'p_luz'].map((n, i) => <Sfx key={n} at={60 + i * 150} name={n} vol={0.5} />)}<Sfx at={0} hit={1320} name="09_subida_corta" /></AbsoluteFill>;
registerRoot(() => <><Composition id="Demo" component={Demo} durationInFrames={TL._total + 20} fps={30} width={1080} height={1920} /><Composition id="Tst" component={Tst} durationInFrames={1400} fps={30} width={64} height={64} /></>);
