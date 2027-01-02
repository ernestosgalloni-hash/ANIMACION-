import React from 'react';import {registerRoot, Composition, AbsoluteFill, Sequence, Img, staticFile, useCurrentFrame, Easing} from 'remotion';
import {Empuje, Sfx, Voz, Banda, Bg, Actor, Camera, PunchIn, Iris, PageFlip, DiagonalWipe, InkSpread, LightLeak, ZoomFrom, PaperTear, DoorsOpen, Shatter, CardSlide, InkText, HandCircle, Tree, Spotlight, LowerThird, DateStamp, OriginalWord, HeavenRays, VerseCard, Crowd, ChainsBreak, Earthquake, Divine, WordClash, Callout, TypeText, Underline, Ticker, NamedRow, Vignette, FallingLeaves, Floaters, LightShafts, Candlelight, Fog, WindStreaks, Drop, Magnifier, Fireflies, BigQuestion, Recoil, ramp} from './lib';
import {EscenaViva} from './luz';import {Subtitulos} from './subtitulos';import {Serpiente, Pie, Cuadro, Grieta, Fruto, Hilo, Hoja, Tallado, Haz} from './piezas';
import FIT from './fit_tocados.json';import ACC from './fit_acc.json';
import {Miniatura} from './miniatura';
export const reloj = (TL) => ({b: (k, u = 0) => TL[k].start + Math.round(TL[k].dur * u), fin: (k) => TL[k].start + TL[k].dur, c: (k) => TL[k].start - 7, FIN: TL._total + 20});
export const hat = (id) => ({id, dir: 'tocados', ...FIT[id]}), ac = (id) => ({id, dir: 'accesorios', ...ACC[id]});
// ---------- personajes ----------
export const ADAN = {acc: {hair: 'short', hairC: '#6B4A2E', beard: 'short', beardC: '#6B4A2E'}, dress: {type: 'leaves'}};
export const EVA = {acc: {hair: 'long', hairC: '#4A2E1C'}, dress: {type: 'leaves', top: true}};
export const IRENEO = {acc: {hair: 'short', hairC: '#A9A29A', beard: 'long', beardC: '#B9B2A8'}, dress: {type: 'greek', c1: '#E8DCC0', c2: '#4E6B4A'}};
export const LUTERO = {photoHat: hat('gorro_lutero'), acc: {hair: 'short', hairC: '#3B2A1C'}, dress: {type: 'gown', c1: '#34343E'}};
export const CALVINO = {photoHat: hat('gorro_calvino'), photoAcc: [ac('bandas_ginebra')], acc: {beard: 'long', beardC: '#5A3A22'}, dress: {type: 'gown', c1: '#2E2E38'}};
export const RABINO = {photoHat: hat('kipa'), photoAcc: [ac('talit')], acc: {hair: 'short', hairC: '#57493C', beard: 'long', beardC: '#57493C'}, dress: {type: 'tunic', c1: '#D9CDB4'}};
export const MARIA = {photoHat: hat('velo_blanco'), pose: 'pray', dress: {type: 'robe', c1: '#3E62A4'}};
export const CRUZ = {sol: [250, 48], color: '#E6DCE8', sombra: '#2A2440', rayos: 0, niebla: .2, aire: '170,150,190', tinte: '#C9C4DA', sat: .8, polvo: '#D8D0E0'};
// ---------- armado de escenas ----------
// entra: 'izq'|'der'|'arriba' (empuje) o tr={Componente}: la nueva se abre sobre la vieja (cola = la vieja queda debajo).
/** Sacudida de camara corta (sin grietas dibujadas). */
export const Temblor = ({at, dur = 12, amp = 16, children}) => { const k = useCurrentFrame() - at, m = k >= 0 && k < dur ? amp * (1 - k / dur) : 0; return <AbsoluteFill style={{transform: m ? `translate(${m * Math.sin(k * 2.6)}px, ${m * Math.cos(k * 3.3)}px) scale(1.03)` : 'none'}}>{children}</AbsoluteFill>; };
export const Esc = ({de, a, entra, sale, tr: Tr, trp = {}, cola = 0, viva, temblor, children}) => { const dur = a - de, largo = dur + (sale ? 13 : cola); const dentro = viva ? <EscenaViva dur={largo} {...viva}>{children}</EscenaViva> : children; const Env = temblor ? Temblor : React.Fragment, ep = temblor || {};
  return <Sequence from={de} durationInFrames={largo}>{Tr ? <Tr at={0} snd={null} {...trp}><AbsoluteFill style={{background: '#000'}}><Empuje dur={dur} entra={null} sale={sale || null}><Env {...ep}>{dentro}</Env></Empuje></AbsoluteFill></Tr> : <Empuje dur={dur} entra={entra || null} sale={sale || null}><Env {...ep}>{dentro}</Env></Empuje>}</Sequence>; };
export const Obj = ({src, x, y, w, rot = 0, flip, o = 1}) => <Img src={staticFile(`objetos/${src}.png`)} style={{position: 'absolute', left: x - w / 2, top: y, width: w, transform: `translateY(-50%) rotate(${rot}deg) scaleX(${flip ? -1 : 1})`, opacity: o, filter: 'drop-shadow(0 14px 14px rgba(20,8,4,.5))'}} />;
export const Arbol = ({x, y, w}) => <Img src={staticFile('objetos/rama.png')} style={{position: 'absolute', left: x, top: y, width: w, transform: 'scaleX(-1)', filter: 'drop-shadow(0 18px 16px rgba(20,8,4,.45)) saturate(.85) brightness(.92)'}} />;
export const En = ({de = 0, a = 9999, children}) => { const f = useCurrentFrame(); return f >= de && f < a ? children : null; };
export const Con = ({children}) => children(useCurrentFrame());
export const tx = (s, c = '#F3E6CC', x = {}) => ({position: 'absolute', width: 1080, left: 0, textAlign: 'center', fontFamily: 'Cinzel', fontWeight: 700, fontSize: s, color: c, textShadow: '0 4px 14px rgba(0,0,0,.6)', ...x});
export const versiculo = (k0, vel = 1.5) => { const L = [['Él te herirá', 620], ['en la cabeza,', 740], ['y tú lo herirás', 930], ['en el talón.', 1050]]; let t = k0; return L.map(([s, y], i) => { const a = Math.round(t); t += s.length * vel + 2; return <InkText key={i} snd={null} at={a} y={y} size={112} speed={vel}>{s}</InkText>; }); };
export const IPS = ({at, y = 760, size = 260, cae}) => <Con>{(f) => { const k = Math.max(0, f - cae); return <div style={tx(size, '#3A2614', {top: y, textShadow: '0 2px 0 rgba(255,245,220,.6)', letterSpacing: 18, opacity: ramp(f, at, at + 8)})}>IPS<span style={{display: 'inline-block', position: 'relative', width: size * .78}}><span style={{position: 'absolute', left: 0, bottom: -size * .12, display: 'inline-block', color: '#8E1B1B', transform: `translate(${k * 3}px, ${k * k * 1.9}px) rotate(${k * 7}deg)`, lineHeight: 1}}>E</span><span style={{display: 'inline-block', width: size * .66, height: size * .84, border: '7px dashed #8E1B1B', borderRadius: 14, boxSizing: 'border-box', opacity: ramp(f, cae, cae + 8), verticalAlign: 'baseline'}} /></span></div>; }}</Con>;

export const InkTitulo = ({at}) => <Con>{(f) => <div style={tx(86, '#FFF3D6', {top: 300, opacity: ramp(f, at, at + 10), transform: `translateY(${20 * (1 - ramp(f, at, at + 10))}px)`})}>GÉNESIS 3</div>}</Con>;

// ---------- miniatura ----------
export const Mini = () => <AbsoluteFill><Miniatura fondo="fondos/eden.jpg" serie="at" luz="atardecer" lineas={['¿JESÚS EN', '*GÉNESIS 3?']} personaje={{...EVA, pose: 'handsHead'}} s={4.1} x={700} y={1560} /><Serpiente x={95} y={1540} s={1.55} alza={1.15} lengua /><AbsoluteFill style={{boxShadow: 'inset 0 0 0 18px #F2A31B'}} /></AbsoluteFill>;
