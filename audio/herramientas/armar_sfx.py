import json,re,base64,os,collections
S='/home/claude/sfx_real/';A=json.load(open(S+'fuentes.json'));B=json.load(open(S+'fuentes2.json'))
nm=dict(re.findall(r'^(\d+_\w+)\|(.+)$',open('/home/claude/muestra_sfx.py').read().split("N='''")[1].split("'''")[0],re.M))
CAT=[('Armas y pelea',r'WEAP|SWSH|METLFric_SWING|METLImpt_METAL SWING|Arrow Hit|AMBWar|FGHT|DSGNStngr_Action'),
('Campanas, música y fiesta',r'Church Bells|SBmb|MUSC|Firework|OBJMisc_Cracker|SBfa|MAGMisc_(Magic|Sleigh)|CRWDCheer'),
('Magia y misterio',r'^MAG(?!Misc_Wrap)|^magic|GAMEMisc_Magic|AMBDsgn|DSGNSynth|DSGNStngr|Dark Industrial|DSGNBram|Alarms|DSGNEthr|DSGNTonl|Psycho|Roomtone|DSGNErie|Braam|AEROJet_Unid'),
('Animales y criaturas',r'^ANML|^CREA|DSGNMisc|ICEFric_Dry Ice Squeak'),
('Voces y multitudes',r'^CRWD|^VOX|^HMN|AMBPubl|^NIG|^SA[VW]\d|SBbra|SBspa|SBvma|^WHST|Character Elf'),
('Naturaleza',r'AMBSwmp|AMBTrop|AMBPark|AMBSubn_Ambience|^WIND(?!Dsgn_Wind)|^RAIN|^STORM|SBsna|^THUN|^HAIL|^WATR(?!Plmb)|^FIRE(?!Whsh)|[Cc]amp ?fire|^ice|^ICE'),
('Golpes e impactos',r'Booms|^Impact|DSGNImpt|DSGNBass|METLImpt|WOODImpt|^GORE|EXPL|Vibrato Impact|Cartoon Airy'),
('Barridos y transiciones',r'[Ww]oosh|Whoosh|WINDDsgn|^Transition|Cartoon (Transition|Pull)|FIREWhsh|METLMisc'),
('Ciudad, vehículos y máquinas',r'^VEH|^AMB|^TRN|^AERO|^BOAT|^MACH|^ROBT|MOVEMisc|^WIR\d|WATRPlmb'),
('Interfaz y dibujito',r'^Interface|^UI|^Cartoon|^Accept|^Deny|^Button|^Ting|^Game Entry|^Readout|^TOON|^ELEC|^COMStatic|SBvr_AM|BEEP|^GAMEMisc_X'),
('Objetos',r'.')]
def cat(f):
    for c,r in CAT:
        if re.search(r,f): return c
items=[];P=collections.OrderedDict()
for D,n in((A,1),(B,2)):
    for k,v in D.items(): items.append(dict(id=k,num=int(k.split('_')[0]),nombre=v.get('nombre') or nm[k],cat=cat(v['fuente']),dur=v['dur'],tipo=v['tipo'],fuente=v['fuente']))
assert len(items)==347 and all(os.path.exists(S+i['id']+'.mp3') for i in items)
items.sort(key=lambda i:i['num']);slug=lambda c:re.sub('[^a-z]+','_',c.lower().replace('í','i').replace('ú','u').replace('á','a')).strip('_')
for c in sorted({i['cat'] for i in items}):
    n=1;cur={};sz=0
    def dump():
        p=f'packs/{slug(c)}_{n}.json';json.dump(cur,open(p,'w'),indent=0)
        for k in cur: P[k]=p
    for i in [x for x in items if x['cat']==c]:
        b=base64.b64encode(open(S+i['id']+'.mp3','rb').read()).decode()
        if sz+len(b)>2_600_000: dump();n+=1;cur={};sz=0
        cur[i['id']]=b;sz+=len(b)
    dump()
for i in items: i['pack']=P[i['id']]
open('efectos.json','w').write('[\n'+',\n'.join(json.dumps(i,ensure_ascii=False) for i in items)+'\n]')
print(collections.Counter(i['cat'] for i in items),len(set(P.values())))
print([ (i['nombre'],i['fuente'][:30]) for i in items if i['cat']=='Objetos'][:60])
