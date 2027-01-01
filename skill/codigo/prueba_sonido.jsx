import React from 'react';
import {registerRoot, Composition, AbsoluteFill, Sequence, Audio, staticFile, useCurrentFrame} from 'remotion';
import {Bg, Figure, Pop, Camera, Whip, Title, RedX, Check, Sfx, ramp} from './lib';
import TL from './demo_tl.json';
const b = (k) => TL[k].start;
const Esc = ({de, a, kind, children}) => <Sequence from={de} durationInFrames={a - de}><Whip dur={a - de}><Bg kind={kind} /><Camera dur={a - de}>{children}</Camera></Whip></Sequence>;
const Rayo = ({at}) => { const k = useCurrentFrame() - at; return k < 0 || k > 9 ? null : <AbsoluteFill style={{background: '#fff', opacity: [1, .9, .25, .8, .5, .35, .2, .1, .05, 0][k]}} />; };
const Choque = ({at, x, y}) => { const k = useCurrentFrame() - at; return k < 0 || k > 8 ? null : <div style={{position: 'absolute', left: x - 90, top: y - 90, width: 180, height: 180, borderRadius: 90, background: 'radial-gradient(circle,#fff,#FFD45E 40%,transparent 70%)', transform: `scale(${1 + k * .15})`, opacity: 1 - k / 9}} />; };
const Golpes = () => { const f = useCurrentFrame(); const hits = [22, 40, 58]; const d = Math.max(0, ...hits.map((h) => Math.max(0, 1 - Math.abs(f - h) / 8))); return <>
  <Figure x={360 + d * 90} y={1150} s={2.1} pose="point" dress={{type: 'armor', c1: '#8C8F96', c2: '#7A1F2B'}} /><Figure x={740 - d * 90} y={1150} s={2.1} flip pose="point" dress={{type: 'armor', c1: '#6B5A3A', c2: '#2F4F9E'}} />
  {hits.map((h) => <React.Fragment key={h}><Choque at={h} x={550} y={1120} /><Sfx at={h} name="129_espada_choque_metal" vol={0.4} /></React.Fragment>)}</>; };
const T = ({at, children, y = 420}) => <><Title at={at} y={y} size={92}>{children}</Title><Sfx at={at} name="01_pop_texto" vol={0.4} /></>;
const Demo = () => { const f = useCurrentFrame(); return <AbsoluteFill style={{background: '#000'}}>
  <Esc de={0} a={b('b2') - 4} kind="blue"><T at={12}>Jerusalén</T><Figure x={540} y={1200} s={2.4} pose="idle" /><Rayo at={48} /><Sfx at={48} name="61_trueno" vol={0.45} /><Sfx at={0} name="59_viento" vol={0.4} /></Esc>
  <Sfx at={b('b2') - 2} name="05_whoosh_largo" vol={0.4} />
  <Esc de={b('b2') - 4} a={b('b3') - 4} kind="sepia"><Pop at={10}><Figure x={540} y={1150} s={2.6} pose="idle" acc={{hat: 'crown'}} dress={{type: 'royal', c1: '#7A1F2B', c2: '#C9A227'}} /></Pop><Sfx at={10} name="02_pop_suave" vol={0.45} /><T at={28}>Un rey</T></Esc>
  <Sfx at={b('b3') - 2} name="05_whoosh_largo" vol={0.4} />
  <Esc de={b('b3') - 4} a={b('b4') - 4} kind="blue"><Figure x={540} y={1150} s={2.6} pose="idle" /><RedX at={30} x={540} y={1050} size={420} /><Sfx at={32} name="14_negativo" vol={0.45} /></Esc>
  <Sfx at={b('b4') - 2} name="05_whoosh_largo" vol={0.4} />
  <Esc de={b('b4') - 4} a={b('b5') - 4} kind="sepia"><Golpes /></Esc>
  <Esc de={b('b5') - 4} a={b('b6') - 4} kind="space"><Sfx at={0} hit={38} name="09_subida_corta" vol={0.4} /><Rayo at={38} /><Sfx at={38} name="07_impacto" vol={0.5} />{f > b('b5') + 34 && <Figure x={540} y={1150} s={3} pose="idle" acc={{hat: 'crown'}} />}</Esc>
  <Esc de={b('b6') - 4} a={TL._total + 20} kind="sepia"><T at={10}>En pie</T><Check at={34} x={540} y={1000} size={360} /><Sfx at={36} name="10_ding" vol={0.4} /></Esc>
  {Object.entries(TL).filter(([k]) => k !== '_total').map(([k, v]) => <Sequence key={k} from={v.start}><Audio src={staticFile(v.file)} /></Sequence>)}
  <Audio src={staticFile('music/tension.wav')} volume={0.13} /></AbsoluteFill>; };
const Tst = () => <AbsoluteFill>{['01_pop_texto', '04_whoosh_corto', '05_whoosh_largo', '07_impacto', '61_trueno', '80_puerta_pesada', '129_espada_choque_metal', 'p_luz'].map((n, i) => <Sfx key={n} at={60 + i * 150} name={n} vol={0.5} />)}<Sfx at={0} hit={1320} name="09_subida_corta" /></AbsoluteFill>;
registerRoot(() => <><Composition id="Demo" component={Demo} durationInFrames={TL._total + 20} fps={30} width={1080} height={1920} /><Composition id="Tst" component={Tst} durationInFrames={1400} fps={30} width={64} height={64} /></>);
