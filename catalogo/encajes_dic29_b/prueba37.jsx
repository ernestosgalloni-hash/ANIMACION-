import React from 'react';
import {registerRoot, Composition, AbsoluteFill} from 'remotion';
import {Figure} from './lib';
import T from './fit_t37.json'; import A from './fit_a37.json';
const it=[...Object.keys(T).map(k=>[k,'t']),...Object.keys(A).map(k=>[k,'a'])];
const N=7,CW=330,CH=640;
const D=()=><AbsoluteFill style={{background:'#4678B4'}}>{it.map(([k,t],i)=>{const x=CW/2+(i%N)*CW,y=375+Math.floor(i/N)*CH;return <React.Fragment key={k}>
<Figure x={x} y={y} s={1.45} bob={false} photoHat={t==='t'?{id:k,dir:'toc37',...T[k]}:null} photoAcc={t==='a'?[{id:k,dir:'acc37',...A[k]}]:[]}/>
<div style={{position:'absolute',left:x-CW/2,width:CW,top:y+222,textAlign:'center',font:'22px sans-serif',color:'#fff'}}>{k}</div></React.Fragment>})}</AbsoluteFill>;
registerRoot(()=><Composition id="D" component={D} durationInFrames={30} fps={30} width={N*CW} height={Math.ceil(it.length/N)*CH+10}/>);
