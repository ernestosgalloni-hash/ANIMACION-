import React from 'react';
import {registerRoot, Composition, AbsoluteFill, Sequence, Audio, staticFile, useCurrentFrame} from 'remotion';
import {Bg, Figure, Pop, Camera, Fade, Title, RedX, Check, Sfx, Voz, Musica, Ambiente, ramp} from './lib';
import TL from './demo_tl.json';
const b = (k) => TL[k].start;
const fin = (k) => TL[k].start + TL[k].dur;   // fin de la frase: ahi van los efectos fuertes
const Esc = ({de, a, kind, children}) => <Sequence from={de} durationInFrames={a - de + 12}><Fade n={de ? 12 : 1}><Bg kind={kind} /><Camera dur={a - de}>{children}</Camera></Fade></Sequence>;
const Rayo = ({at}) => { const k = useCurrentFrame() - at; return k < 0 || k > 9 ? null : <AbsoluteFill style={{background: '#fff', opacity: [1, .9, .25, .8, .5, .35, .2, .1, .05, 0][k]}} />; };
const Choque = ({at, x, y}) => { const k = useCurrentFrame() - at; return k < 0 || k > 8 ? null : <div style={{position: 'absolute', left: x - 90, top: y - 90, width: 180, height: 180, borderRadius: 90, background: 'radial-gradient(circle,#fff,#FFD45E 40%,transparent 70%)', transform: `scale(${1 + k * .15})`, opacity: 1 - k / 9}} />; };
const Golpes = () => { const f = useCurrentFrame(); const d0 = fin('b4') - b('b4') + 10; const hits = [d0 + 4, d0 + 20]; const d = Math.max(0, ...hits.map((h) => Math.max(0, 1 - Math.abs(f - h) / 8))); return <>
  <Figure x={360 + d * 90} y={1150} s={2.1} pose="point" dress={{type: 'armor', c1: '#8C8F96', c2: '#7A1F2B'}} /><Figure x={740 - d * 90} y={1150} s={2.1} flip pose="point" dress={{type: 'armor', c1: '#6B5A3A', c2: '#2F4F9E'}} />
  {hits.map((h) => <React.Fragment key={h}><Choque at={h} x={550} y={1120} /></React.Fragment>)}</>; };
const T = ({at, children, y = 420}) => <><Title at={at} y={y} size={92}>{children}</Title></>;
// SONIDO: cuatro capas. 1 voz; 2 ambiente del lugar (cambia en cada corte); 3 musica que crece, se corta y vuelve distinta; 4 acentos sueltos en los huecos entre frases.
const c = (k) => b(k) - 10;
const Sonido = () => <><Voz tl={TL} />
  <Ambiente name="327_tormenta_en_la_ciudad" de={0} a={c('b2') + 8} vol={0.9} ent={2} />
  <Ambiente name="146_viento_fuerte_en_los_arboles" de={c('b2')} a={c('b3') + 8} vol={0.6} />
  <Ambiente name="317_multitud_sudafricana_uno" de={c('b3')} a={c('b4') + 6} vol={0.55} sube={0.8} />
  <Ambiente name="68_multitud" de={c('b4')} a={c('b5')} vol={0.7} sube={1} sal={3} />
  <Ambiente name="151_pajaros_e_insectos_en_la_pradera" de={fin('b5') + 26} a={TL._total + 20} vol={0.9} ent={30} sal={25} />
  <Musica name="tension" de={0} a={c('b5')} vol={0.1} sube={0.22} sal={3} />
  <Musica name="emotivo" de={fin('b5') + 12} a={TL._total + 20} vol={0.2} ent={24} sal={25} />
  <Sfx at={2} name="126_trueno_lejano" vol={0.3} /><Sfx at={fin('b1') + 5} name="61_trueno" vol={0.42} />
  <Sfx at={c('b2') + 8} name="t_suave1" vol={0.4} /><Sfx at={fin('b2') + 2} name="108_cuerno_epico" vol={0.32} len={60} />
  <Sfx at={c('b3') + 33} name="i_mal" vol={0.4} /><Sfx at={fin('b3') + 4} name="73_espada" vol={0.3} />
  <Sfx at={fin('b4') + 4} name="129_espada_choque_metal" vol={0.34} /><Sfx at={fin('b4') + 20} name="100_escudo_metal" vol={0.34} len={9} />
  <Sfx at={b('b5') + 8} name="13_latido" vol={0.45} len={24} /><Sfx at={0} hit={fin('b5') + 3} name="09_subida_corta" vol={0.4} /><Sfx at={fin('b5') + 4} name="07_impacto" vol={0.42} /><Sfx at={fin('b5') + 6} name="203_caida_grave_lenta_uno" vol={0.28} len={50} />
  <Sfx at={c('b6') + 38} name="i_bien" vol={0.4} /><Sfx at={fin('b6') + 4} name="130_campanas_lejanas" vol={0.5} /></>;
const Demo = () => { const f = useCurrentFrame(); return <AbsoluteFill style={{background: '#000'}}>
  <Esc de={0} a={b('b2') - 10} kind="blue"><T at={12}>Jerusalén</T><Figure x={540} y={1200} s={2.4} pose="idle" /><Rayo at={fin('b1') + 5} /></Esc>
  
  <Esc de={b('b2') - 10} a={b('b3') - 10} kind="sepia"><Pop at={10}><Figure x={540} y={1150} s={2.6} pose="idle" acc={{hat: 'crown'}} dress={{type: 'royal', c1: '#7A1F2B', c2: '#C9A227'}} /></Pop><T at={28}>Un rey</T></Esc>
  
  <Esc de={b('b3') - 10} a={b('b4') - 10} kind="blue"><Figure x={540} y={1150} s={2.6} pose="idle" /><RedX at={30} x={540} y={1050} size={420} /></Esc>
  
  <Esc de={b('b4') - 10} a={b('b5') - 10} kind="sepia"><Golpes /></Esc>
  
  <Esc de={b('b5') - 10} a={b('b6') - 10} kind="space"><Rayo at={fin('b5') - b('b5') + 14} />{f > fin('b5') + 9 && <Figure x={540} y={1150} s={3} pose="idle" acc={{hat: 'crown'}} />}</Esc>
  
  <Esc de={b('b6') - 10} a={TL._total + 20} kind="sepia"><T at={10}>En pie</T><Check at={34} x={540} y={1000} size={360} /></Esc>
  <Sonido /></AbsoluteFill>; };
const Tst = () => <AbsoluteFill>{['01_pop_texto', '04_whoosh_corto', '05_whoosh_largo', '07_impacto', '61_trueno', '80_puerta_pesada', '129_espada_choque_metal', 'p_luz'].map((n, i) => <Sfx key={n} at={60 + i * 150} name={n} vol={0.5} />)}<Sfx at={0} hit={1320} name="09_subida_corta" /></AbsoluteFill>;
registerRoot(() => <><Composition id="Demo" component={Demo} durationInFrames={TL._total + 20} fps={30} width={1080} height={1920} /><Composition id="Tst" component={Tst} durationInFrames={1400} fps={30} width={64} height={64} /></>);
