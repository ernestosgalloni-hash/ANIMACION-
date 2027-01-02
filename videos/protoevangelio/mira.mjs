// node mira.mjs <Id> <tl.json> [beat@u ...]  -> /tmp/m/<Id>.jpg  (sin lista: todos al 62%)
import {bundle} from '@remotion/bundler';import {openBrowser, selectComposition, renderStill} from '@remotion/renderer';import fs from 'fs';import {execSync} from 'child_process';
const [id, tlf, ...L] = process.argv.slice(2), TL = JSON.parse(fs.readFileSync(tlf)); const out = `/tmp/m_${id}`; fs.rmSync(out, {recursive: true, force: true}); fs.mkdirSync(out, {recursive: true});
const serveUrl = process.env.B || await bundle({entryPoint: process.cwd() + '/src/qf/proto.jsx'}); console.log('B=' + serveUrl);
const browserExecutable = '/usr/bin/google-chrome', br = await openBrowser('chrome', {browserExecutable}); const comp = await selectComposition({serveUrl, id, puppeteerInstance: br, browserExecutable});
const ks = L.length ? L : Object.keys(TL).filter((k) => k !== '_total'); let i = 0;
for (const q of ks) { const [k, u = '.62'] = q.split('@'); const fr = Math.round(TL[k].start + TL[k].dur * Number(u)); const o = `${out}/${String(i++).padStart(2, '0')}.png`;
  try { await renderStill({composition: comp, serveUrl, output: o, frame: fr, scale: .34, puppeteerInstance: br, browserExecutable, timeoutInMilliseconds: 120000}); execSync(`convert ${o} -gravity NorthWest -fill white -undercolor '#000a' -pointsize 22 -annotate +4+4 ' ${q} f${fr} ' ${o}`); } catch (e) { console.log('ERROR', q, String(e.message).slice(0, 400)); } }
await br.close({silent: true}); execSync(`montage ${out}/*.png -tile 5x -geometry +5+5 -background '#222' -quality 82 /tmp/${id}.jpg`);
