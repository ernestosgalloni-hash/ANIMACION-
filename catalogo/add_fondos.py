import json,re,html,os
from PIL import Image
AT,NT,HI,AC,GE='antiguo_testamento','nuevo_testamento','historia_iglesia','actualidad','genericos'
M={'FON-089':(HI,'cueva_estudio_jeronimo'),'FON-090':(HI,'cueva_ermitano_egipto'),'FON-094':(HI,'asis_umbria'),
'FON-095':(HI,'constanza_hoguera'),'FON-096':(HI,'zurich_grossmunster'),'FON-097':(HI,'avila_amurallada'),
'FON-098':(HI,'corte_tudor_hampton'),'FON-099':(AT,'casa_putifar'),'FON-100':(HI,'londres_s18_aldersgate'),
'FON-101':(HI,'barco_vela_s18'),'FON-102':(HI,'india_colonial_serampore'),'FON-103':(AT,'graneros_egipto'),
'FON-104':(HI,'granja_frontera_americana'),'FON-107':(HI,'oxford_colegios'),'FON-108':(AC,'playa_bautismos'),
'FON-109':(AC,'iglesia_barrio_latino'),'FON-110':(HI,'catedral_capilla_hospital'),'FON-111':(AC,'berlin_anos_30'),
'FON-113':(AC,'calcuta_calle'),'FON-114':(AC,'basilica_san_pedro_concilio'),'FON-116':(AC,'megaiglesia_escenario'),
'FON-117':(AC,'estudio_ingles_libros'),'FON-118':(GE,'mapa_mundo_moderno'),'FON-119':(AT,'egipto_plagas'),
'FON-120':(AT,'roca_horeb_agua'),'FON-121':(AT,'becerro_oro_campamento'),'FON-122':(AT,'monte_nebo'),
'FON-123':(AT,'templo_dagon'),'FON-124':(AT,'santuario_silo_noche'),'FON-125':(AT,'campos_cebada_belen'),
'FON-126':(AT,'cueva_engadi'),'FON-127':(AT,'puerto_tiro_cedros'),'FON-128':(AT,'palacio_samaria_vina'),
'FON-130':(AT,'arroyo_querit'),'FON-131':(AT,'casa_viuda_sarepta'),'FON-132':(AT,'damasco_corte_siria'),
'FON-133':(AT,'jerusalen_sitiada_asirios'),'FON-134':(AT,'estatua_oro_dura'),'FON-135':(AT,'rios_babilonia'),
'FON-141':(NT,'camino_emaus')}
K='/home/claude/kit_fondos'; C='/home/claude/kit/catalogo.json'
cat=json.load(open(C)); h=open(f'{K}/index.html').read()
TIT={AT:'Fondos · Antiguo testamento',NT:'Fondos · Nuevo testamento',HI:'Fondos · Historia iglesia',AC:'Fondos · Actualidad',GE:'Fondos · Genericos'}
by={}
for code,(c,n) in M.items():
    src=f'/home/claude/gen/raw/{code}.jpg'
    if not os.path.exists(src): continue
    im=Image.open(src).convert('RGB'); w,hh=im.size; tw=round(hh*9/16)
    if tw<=w: x=(w-tw)//2; im=im.crop((x,0,x+tw,hh))
    else: th=round(w*16/9); y=(hh-th)//2; im=im.crop((0,y,w,y+th))
    im=im.resize((1080,1920),Image.LANCZOS); os.makedirs(f'{K}/fondos/{c}',exist_ok=True)
    im.save(f'{K}/fondos/{c}/{n}.jpg',quality=88)
    key='fondo_'+n
    if key in cat: continue
    cat[key]={'tipo':'fondo','categoria':c,'ruta':f'fondos/{c}/{n}.jpg','usos':[],'artifact':'Kit de shorts — fondos','id':code}
    by.setdefault(c,[]).append(f'<figure class="bg" data-n="{key}"><img loading="lazy" src="fondos/{c}/{n}.jpg" alt=""><figcaption>{html.escape(n)}</figcaption></figure>')
for c,figs in by.items():
    i=h.find(f'<section><h2>{TIT[c]} <small>')
    m=re.compile(r'<small>(\d+)</small></h2><div class="grid">').search(h,i)
    h=h[:m.start()]+f'<small>{int(m.group(1))+len(figs)}</small></h2><div class="grid">'+''.join(figs)+h[m.end():]
json.dump(cat,open(C,'w'),ensure_ascii=False,indent=1); open(f'{K}/index.html','w').write(h)
print({c:len(f) for c,f in by.items()}, len(cat))
