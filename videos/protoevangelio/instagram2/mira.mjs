import {selectComposition, renderStill, openBrowser} from '@remotion/renderer';
const [,, b, id, out, ...fr] = process.argv; const br = await openBrowser('chrome', {browserExecutable: '/usr/bin/google-chrome'});
const c = await selectComposition({serveUrl: b, id, puppeteerInstance: br, timeoutInMilliseconds: 180000});
for (const f of fr) { try { await renderStill({composition: c, serveUrl: b, output: `${out}/${String(f).padStart(4, '0')}.jpg`, frame: +f, imageFormat: 'jpeg', scale: .4, puppeteerInstance: br, timeoutInMilliseconds: 180000}); } catch (e) { console.log(f, String(e).slice(0, 300)); } }
await br.close({silent: true}); process.exit(0);
