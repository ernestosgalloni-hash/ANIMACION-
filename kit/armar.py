import json,re,glob,os,hashlib
h=open('index.html').read()
d=json.load(open(glob.glob('/tmp/claude-tool-results/*/toolu_01PFSWQcDrTtGLJ9P1dLCf6W*')[0]))
t=max((x['text'] for x in d),key=len); A=json.loads(t[t.index('{"owned"'):t.rindex('}')+1])['assets']; A.sort(key=lambda a:a['created_at'])
F=open('/home/claude/kit_fondos/index.html').read(); S=re.findall(r'src="(fondos/[^"]+)"',F)
orden=[s for s in S if '/genericos/' in s]+[s for s in S if '/genericos/' not in s]
assert len(A)==len(orden)==218
M={p:a for p,a in zip(orden,A)}
chk={'iglesia_moderna':'bec5279b','celda_monasterio':'549b8b7e','haran':'1be31a3b','sodoma':'9549e26b','vaticano':'9b8229a4','coliseo':'85436650','oxford_colegios':'e2e400ad','patmos':'4e32be58','eden':'3cf5fabe','pergamino':'62dc026f','camino_emaus':'75d27496','claustro_monasterio':'790df809','desierto_judea':'12e15e32','belen_noche':'a2cd9750','east_end_londres':'0bd6f330','estudio_pascal':'d239d219','asis_umbria':'624f03c5','era_trigo':'ae5ffe5f','bosque_efrain':'201dc4b7','templo_dagon':'9bd23ec5','zarza_ardiente':'a1fa1406','gadara_tumbas_cerdos':'bd743a44'}
for k,v in chk.items(): assert any(p.endswith(f'/{k}.jpg') and a['opaque_id'].startswith(v) for p,a in M.items()),k
n=0
for p,a in M.items():
    f='/home/claude/kit_fondos/'+p
    if os.path.exists(f): n+=1; assert hashlib.sha256(open(f,'rb').read()).hexdigest()==a['sha256'],p
print('fondos verificados por contenido:',n)
json.dump({p:a['opaque_id'] for p,a in M.items()},open('fondos_blob.json','w'))
e=lambda s:str(s).replace('&','&amp;').replace('<','&lt;').replace('"','&quot;')
import unicodedata; nn=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()
sec=lambda t,f:f'<section><h2>{t} <small>{len(f)}</small></h2><div class="grid">{"".join(f)}</div></section>'
out=''
NOM={'antiguo_testamento':'Antiguo Testamento','nuevo_testamento':'Nuevo Testamento','historia_iglesia':'Historia de la iglesia','actualidad':'Actualidad','genericos':'Genéricos y mapas'}
for c,t in NOM.items():
    out+=sec('Fondos · '+t,[f'<figure class="bg" data-n="{os.path.basename(p)[:-4].replace("_"," ")} {os.path.basename(p)[:-4]}"><img loading="lazy" src="/_blob/{M[p]["opaque_id"]}" alt=""><figcaption>{os.path.basename(p)[:-4]}</figcaption></figure>' for p in S if f'/{c}/' in p])
for g,s,l in json.load(open('/home/claude/aud/M.json')):
    out+=sec('Música · '+g,[f'<figure class="so" data-n="{e(nn(f"{n} {c} {u} {k}"))} {e((n+" "+c+" "+u).lower())}"><div><b>{n}</b><span>{e(u)}</span></div><button data-p="musica_{s}" data-k="{k}" aria-label="Escuchar {n} 1">1</button><button data-p="musica_{s}" data-k="{k}2" aria-label="Escuchar {n} 2">2</button></figure>' for k,n,c,u in l])
for c,s,l in json.load(open('/home/claude/aud/F.json')):
    out+=sec('Efectos · '+e(c),[f'<figure class="so" data-n="{e(nn(n))} {e(n.lower())} {num}"><div><b>{e(n)}</b><span>n.º {num}, {str(round(du,1)).replace(".",",")} s</span></div><button data-p="efectos_{s}" data-k="{e(i)}" aria-label="Escuchar {e(n)}">▶</button></figure>' for i,num,n,du in l])
h=h.replace('<p style="margin-top:32px',out+'<p style="margin-top:32px',1)
# --- registro propio
R=open('/home/claude/kit_reg/index.html').read(); js=re.findall(r'<script>(\{.*?)</script>',R,re.S)[0]
def r(s,a,b,c=None):
    assert s.count(a)>=1 if c is None else s.count(a)==c,(s.count(a),a[:70]); return s.replace(a,b)
js=r(js,"$('m')","$('rm')");js=r(js,"$('tabs')","$('rtabs')");js=r(js,"$('num')","$('rnum')")
js=r(js,"tab=TABS.some(t=>'#'+t[0]===location.hash)?location.hash.slice(1):'videos'","tab='videos'",1);js=r(js,"history.replaceState(null,'','#'+tab);b.blur();pinta();scrollTo(0,0)","b.blur();pinta()",1)
js=r(js,r"/^miniaturas\/[\w.-]+$/",r"/^(miniaturas\/[\w.-]+|\/_blob\/\w+)$/",1)
js=r(js,"document.addEventListener('","$('reg').addEventListener('"); js=r(js,"Cerrá y volvé a abrir la página","Cerrá y volvé a abrir el kit",1)
css='''<style>#reg{--sup:var(--card);--lin:var(--chk);--sua:var(--mut);--ac:#f2a31b;max-width:960px;margin:auto;padding:0 16px 40px;font-size:16px}#reg h2{font-size:21px;margin:26px 0 6px}#reg p{margin:0 0 8px;color:inherit}
#rnum{display:flex;flex-wrap:wrap;gap:4px 22px;padding:16px 0 4px;color:var(--mut)}#rnum b{font-size:24px;color:var(--ink);margin-right:6px}
#rtabs{display:flex;gap:2px;overflow-x:auto;scrollbar-width:none;border-bottom:1px solid var(--lin)}#rtabs button{flex:none;background:none;border:0;border-bottom:3px solid transparent;color:var(--sua);font:600 16px system-ui,sans-serif;padding:0 10px;min-height:46px;cursor:pointer}#rtabs button[aria-selected=true]{color:var(--ink);border-color:var(--ac)}
#reg .t{border-top:1px solid var(--lin);padding:12px 0}#reg .cab{display:grid;grid-template-columns:6px minmax(0,1fr) auto;gap:12px;width:100%;background:none;border:0;color:inherit;font:inherit;text-align:left;cursor:pointer;padding:0;align-items:stretch}#reg .cab i{border-radius:3px;background:var(--c)}#reg .cab b{display:block;font-size:18px;line-height:1.25}#reg .cab small{display:block;color:var(--sua);font-size:15px}
#reg .est{align-self:center;font-size:14px;font-weight:700;border-radius:14px;padding:4px 10px;background:var(--lin);white-space:nowrap}#reg .est.publicado{background:#1f6b46;color:#fff}#reg .est.listo{background:#8a5a0c;color:#fff}#reg .est.produccion{background:#5b3f96;color:#fff}
#reg .cu{padding:12px 0 6px 18px}#reg .pl{background:var(--sup);border-radius:10px;padding:14px;margin:12px 0;display:grid;gap:10px}#reg .pl h3{margin:0;font-size:19px}#reg .pl img{width:130px;border-radius:6px;display:block}#reg .tx{white-space:pre-wrap;background:var(--bg);border-radius:8px;padding:10px;overflow-wrap:anywhere}#reg .et{display:flex;justify-content:space-between;align-items:center;gap:8px;color:var(--sua);font-size:15px}
#reg button.b{min-height:44px;border:0;border-radius:8px;background:var(--lin);color:var(--ink);font:600 16px system-ui,sans-serif;padding:0 14px;cursor:pointer}#reg button.p{background:var(--ac);color:#1d1d1f}#reg input,#reg select{width:100%;min-height:44px;margin:0;font:16px system-ui,sans-serif;color:var(--ink);background:var(--bg);border:1px solid var(--lin);border-radius:8px;padding:0 10px}#reg label{display:grid;gap:4px;color:var(--sua);font-size:15px}#reg form{display:grid;gap:10px;background:var(--sup);border-radius:10px;padding:14px;margin:16px 0}#reg a{color:inherit}#reg p.nota,#reg .nota{color:var(--sua)}button:focus-visible,select:focus-visible{outline:3px solid #2e9be6;outline-offset:2px}
.so{display:flex;align-items:center;gap:6px;padding:8px 8px 8px 12px;grid-column:span 2}.so div{flex:1;min-width:0}.so b{display:block;font-size:15px;line-height:1.25}.so span{display:block;color:var(--mut);font-size:13px;line-height:1.3}.so button{flex:none;min-width:44px;height:44px;border:0;border-radius:22px;background:var(--chk);color:var(--ink);font:600 15px system-ui,sans-serif;cursor:pointer}.so button.on{background:#f2a31b;color:#1d1d1f}#aviso{position:fixed;left:16px;right:16px;bottom:16px;background:#f2a31b;color:#1d1d1f;padding:12px;border-radius:8px;font-weight:600;z-index:5}#aviso:empty{display:none}</style>'''
a=h.index('<div id="kits"');b=h.index('<main>',a)
h=h[:a]+css+'<div id="reg"><div id="rnum"></div><div id="rtabs" role="tablist"></div><div id="rm"><p class="nota" style="padding-top:20px">Cargando el registro…</p></div></div><div id="aviso" role="status"></div>\n'+h[b:]
a=h.index('<script>{\nconst q=');b=h.index('</script>',a)+9
h=h[:a]+r'''<script>{
const q=document.getElementById('q'),main=document.querySelector('main'),reg=document.getElementById('reg'),B=[...document.querySelectorAll('#tabs button')],nn=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
// Los sonidos viejos (sintetizados) van al final de su pestaña.
document.querySelectorAll('main section').forEach(s=>{if(/^Sonidos/.test(s.querySelector('h2').textContent))main.insertBefore(s,main.lastElementChild)});
const S=[...document.querySelectorAll('main section')];
// Cada seccion va a una pestaña segun como empieza su titulo.
const donde=t=>/^(Tocados|Accesorios)/.test(t)?'vestuario':/^(Animaciones|Fondos · Animados)/.test(t)?'animaciones':/^Fondos/.test(t)?'fondos':/^(Música|Sonidos · M)/.test(t)?'musica':/^(Efectos|Sonidos)/.test(t)?'efectos':'objetos';
S.forEach(s=>s.dataset.t=donde(s.querySelector('h2').textContent));
const hay=t=>B.some(b=>b.dataset.t===t);let tab=hay(location.hash.slice(1))?location.hash.slice(1):'registro';
const ver=()=>{const s=nn(q.value.trim());B.forEach(b=>b.setAttribute('aria-selected',!s&&b.dataset.t===tab));reg.classList.toggle('fuera',!!s||tab!=='registro');
S.forEach(x=>{const figs=[...x.querySelectorAll('figure')];figs.forEach(f=>f.classList.toggle('hide',!!s&&!nn(f.dataset.n).includes(s)));const si=s?figs.some(f=>!f.classList.contains('hide')):x.dataset.t===tab;x.classList.toggle('hide',!si);if(si)x.querySelectorAll('video[preload=none]').forEach(v=>v.preload='metadata')})};
q.addEventListener('input',ver);
document.getElementById('tabs').addEventListener('click',v=>{const b=v.target.closest('button');if(!b)return;q.value='';tab=b.dataset.t;history.replaceState(null,'','#'+tab);b.scrollIntoView({inline:'center',block:'nearest'});ver();scrollTo(0,0)});
addEventListener('hashchange',()=>{const t=location.hash.slice(1);if(hay(t)){tab=t;ver()}});
// Musica y efectos: muestras livianas en audio/<grupo>.json
const au=new Audio(),pk={},ur={},av=document.getElementById('aviso');let on=null,rel=0;
const dice=t=>{av.textContent=t;clearTimeout(rel);rel=setTimeout(()=>av.textContent='',3500)},para=()=>{if(on){on.classList.remove('on');on.textContent=on.dataset.v}on=null};
main.addEventListener('click',async v=>{const b=v.target.closest('.so button');if(!b)return;if(b===on){au.pause();para();return}au.pause();para();on=b;b.dataset.v=b.textContent;b.classList.add('on');b.textContent='…';const{p,k}=b.dataset;
try{if(!ur[k]){const d=await(pk[p]??=fetch('audio/'+p+'.json').then(r=>{if(!r.ok)throw 0;return r.json()}).catch(x=>{delete pk[p];throw x}));ur[k]=URL.createObjectURL(new Blob([Uint8Array.from(atob(d[k]),c=>c.charCodeAt(0))],{type:'audio/mpeg'}))}if(on!==b)return;au.src=ur[k];await au.play();b.textContent='■'}
catch(x){if(x?.name==='AbortError')return;if(on===b)para();dice(x?.name==='NotAllowedError'?'Ya cargó: tocalo otra vez.':'No se pudo cargar ese sonido. Probá de nuevo.')}});
au.addEventListener('ended',para);ver();
}</script>'''+h[b:]
h=h.replace('</body>','<script>'+js+'</script></body>')
h=h.replace('placeholder="Buscar ropa, objetos, animaciones o sonidos"','placeholder="Buscar en todo el kit"')
open('final.html','w').write(h);print(len(h))
mock=re.search(r'<body>(<script>.*?window\.__D=D\}</script>)',open('/home/claude/kit_reg/prueba/v.html').read(),re.S).group(1)
T=r'''<script>window.onerror=m=>document.title='ERR '+m;addEventListener('unhandledrejection',e=>document.title='ERR '+e.reason);setTimeout(async()=>{const R=[],c=s=>document.querySelector(s).click();for(const b of document.querySelectorAll('#tabs button')){b.click();R.push(b.textContent+':'+document.querySelectorAll('main section:not(.hide) figure').length+(document.querySelector('#reg.fuera')?'':'+reg '+document.getElementById('rnum').textContent))}
const q=document.getElementById('q');for(const s of['trueno','ÉPICA','nicea','corona']){q.value=s;q.dispatchEvent(new Event('input'));R.push(s+' '+document.querySelectorAll('section:not(.hide) figure:not(.hide)').length)}q.value='';c('[data-t=registro]');c('#rtabs [data-tab=temas]');R.push('temas '+document.querySelectorAll('#rm .t').length);c('#rtabs [data-tab=videos]');c('#rm .cab');R.push('ficha '+document.querySelectorAll('#rm .pl').length);
c('[data-t='+(new URLSearchParams(location.search).get('v')||'registro')+']');const b=document.querySelector('main section:not(.hide) .so button');if(b){b.click();await new Promise(r=>setTimeout(r,900));R.push('boton '+b.textContent)}document.title='RES '+R.join(' | ')+' w'+document.documentElement.scrollWidth+'/'+innerWidth},300)</script>'''
open('prueba.html','w').write(h.replace('<body>','<body>'+mock,1).replace('</body>',T+'</body>'))
