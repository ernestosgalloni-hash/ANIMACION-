import React from 'react';
import {registerRoot, Composition, AbsoluteFill} from 'remotion';
import {Figure} from './lib';
import T from './fit_t.json'; import A from './fit_a.json';
const it=[...Object.keys(T).map(k=>[k,'t']),...Object.keys(A).map(k=>[k,'a'])];
const D=()=><AbsoluteFill style={{background:'#4678B4'}}>{it.map(([k,t],i)=>{const x=240+(i%4)*480,y=345+Math.floor(i/4)*665;return <React.Fragment key={k}>
<Figure x={x} y={y} s={1.75} bob={false} photoHat={t==='t'?{id:k,dir:'toc',...T[k]}:null} photoAcc={t==='a'?[{id:k,dir:'acc',...A[k]}]:[]}/>
<div style={{position:'absolute',left:x-240,width:480,top:y+266,textAlign:'center',font:'26px sans-serif',color:'#fff'}}>{k}</div></React.Fragment>})}</AbsoluteFill>;
registerRoot(()=><Composition id="D" component={D} durationInFrames={30} fps={30} width={1920} height={2680}/>);
