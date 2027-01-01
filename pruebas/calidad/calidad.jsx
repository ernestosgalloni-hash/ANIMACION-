import React from 'react';import {registerRoot, Composition, AbsoluteFill, Img, staticFile} from 'remotion';import {Actor} from './lib';import {Iluminar, Cine} from './luz';import {Escena3D} from './tres';import FIT from './fit_demo.json';
const hat = (id) => ({id, dir: 'tocados', ...FIT[id]});
const Fondo = ({b = 0}) => <AbsoluteFill><Img src={staticFile('fondos/sitiada.jpg')} style={{width: 1080, height: 1920, objectFit: 'cover', filter: b ? `blur(${b}px)` : 'none', transform: 'scale(1.03)'}} /></AbsoluteFill>;
const Gente = () => <><Actor x={350} y={1330} s={2} seed={0} alto={80} emo={[[0, 'decision', 1]]} photoHat={hat('corona')} acc={{hair: 'short', hairC: '#3B2A1C', beard: 'short', beardC: '#3B2A1C'}} dress={{type: 'robe', c1: '#7A1F2B', c2: '#C9A227', belt: 'sash'}} />
  <Actor x={790} y={1345} s={1.9} seed={3} flip alto={80} emo={[[0, 'miedo', 2]]} photoHat={hat('casco_israelita')} dress={{type: 'armor', c1: '#9A8156', c2: '#2F4F9E'}} /></>;
const Hoy = () => <AbsoluteFill><Fondo /><Gente /></AbsoluteFill>;
const A = () => <Cine niebla={.22}><Fondo b={2} /><Iluminar piso={1625}><Gente /></Iluminar></Cine>;
const B = () => <Cine niebla={.22}><Fondo b={2.4} /><Escena3D /></Cine>;
const R = (id, c) => <Composition id={id} component={c} durationInFrames={60} fps={30} width={1080} height={1920} />;
registerRoot(() => <>{R('Hoy', Hoy)}{R('A', A)}{R('B', B)}</>);
