import json,os,shutil,numpy as np
from PIL import Image,ImageFilter,ImageDraw
from scipy import ndimage
S='src37/';K=3
os.makedirs('toc37',exist_ok=True);os.makedirs('acc37',exist_ok=True)
L=lambda n:np.array(Image.open(S+n+'.png').convert('RGBA'))
def up(a,k=K):
    im=Image.fromarray(a.astype(np.uint8));return np.array(im.resize((im.width*k,im.height*k),Image.LANCZOS))
def sv(d,n,a): Image.fromarray(np.asarray(a).astype(np.uint8)).save(f'{d}/{n}.png')
def crop(a,x0,y0,x1,y1): return a[y0:y1,x0:x1].copy()
def tight(im): return im.crop(im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox())
def poly(a,p,keep=True):
    m=Image.new('L',(a.shape[1],a.shape[0]),0);ImageDraw.Draw(m).polygon(p,fill=255);m=np.asarray(m)>0
    a=a.copy();a[(~m if keep else m),3]=0;return a
xy=lambda a:np.mgrid[:a.shape[0],:a.shape[1]]
T={};A={}
def P(p): return [(x*K,y*K) for x,y in p]
# --- tocados
for n in 'corona_reina kidaris_persa tiara_babilonica corona_sacro_imperio bonete_tres_picos birrete_doctor peluca_egipcia casco_asirio_conico casco_israelita corona_bizantina'.split(): sv('toc37',n,up(L(n)))
a=L('diadema_helenistica');y,x=xy(a);a[y>47+27*((x-125)/108.)**2,3]=0;sv('toc37','diadema_helenistica',up(a))
a=L('diadema_imperial_romana');y,x=xy(a);a[y>66+36*((x-118)/108.)**2,3]=0
hole=(y>25)&(y<42)&(x>108)&(x<128)&(a[...,3]<200); a[hole]=[225,215,205,255]; sv('toc37','diadema_imperial_romana',up(a))
a=L('tocado_reina_saba');y,x=xy(a);a[(y>123)|((y>110)&((x<70)|(x>152))),3]=0;sv('toc37','tocado_reina_saba',up(a))
a=L('talit_cabeza');im=Image.fromarray(a);l=im.crop((0,0,80,im.height));c=im.crop((80,0,118,im.height)).resize((70,im.height),Image.LANCZOS);r=im.crop((118,0,im.width,im.height))
n=Image.new('RGBA',(im.width+32,im.height));n.paste(l,(0,0));n.paste(c,(80,0));n.paste(r,(150,0));sv('toc37','talit_cabeza',up(np.array(n)))
sv('toc37','gorro_lutero',L('gorro_lutero'))
b=lambda ratio,depth,sag=0,**k:dict(band='bottom',ref='auto',ratio=ratio,depth=depth,sag=sag,**k)
def fw(n,ratio,depth,sag):
    a=np.array(Image.open(f'toc37/{n}.png'));xs=np.where((a[...,3]>128).any(0))[0]
    return dict(band='bottom',ref=[int(xs.min()),int(xs.max())],ratio=ratio,depth=depth,sag=sag)
T.update(corona_reina=b(1.08,.36,.05),kidaris_persa=fw('kidaris_persa',1.1,.4,.05),tiara_babilonica=fw('tiara_babilonica',1.1,.4,.05),corona_sacro_imperio=fw('corona_sacro_imperio',1.14,.42,.03),bonete_tres_picos=b(1.12,.36),birrete_doctor=b(1.12,.38),
 diadema_helenistica=dict(band=70*K,ref=[16*K,234*K],ratio=1.07,depth=.4,sag=0),diadema_imperial_romana=dict(band=96*K,ref=[12*K,226*K],ratio=1.07,depth=.5,sag=0),
 tocado_reina_saba=dict(band=108*K,ref=[28*K,196*K],ratio=1.08,depth=.38,sag=0),gorro_lutero=dict(band=700,ref=[170,1280],ratio=1.1,depth=.42,sag=0),
 peluca_egipcia=dict(kind='cavity',cav_poly=P([(61,76),(105,68),(153,76),(158,165),(158,198),(60,198),(60,165)]),grow=1,head=[107*K,122*K,60*K]),
 talit_cabeza=dict(kind='cavity',cav_poly=P([(115,7),(149,42),(150,155),(80,155),(81,42)]),grow=1,head=[115*K,66*K,46*K]),
 casco_asirio_conico=dict(kind='cavity',cav_poly=P([(37,201),(60,196),(83,201),(85,240),(92,254),(101,240),(103,201),(126,196),(147,201),(139,225),(142,265),(44,265),(43,225)]),grow=1,head=[92*K,216*K,66*K]),
 casco_israelita=dict(kind='cavity',cav_poly=P([(40,143),(62,139),(88,141),(86,178),(92,198),(100,203),(109,198),(114,178),(112,141),(140,139),(162,143),(156,190),(161,235),(161,275),(39,275),(40,235),(43,190)]),grow=1,head=[100*K,196*K,72*K]),
 corona_bizantina=dict(kind='cavity',cav_rect=[0,0,0,0],head=[111*K,180*K,75*K]))
a=L('tiara_babilonica');y,x=xy(a);a[y>174+12*((x-64)/53.)**2,3]=0
q=Image.fromarray(up(a,4));q=q.resize((q.width,int(q.height*.74)),Image.LANCZOS);sv('toc37','tiara_babilonica',np.array(q))
T['tiara_babilonica']=dict(band=int(181*4*.74),ref=[11*4,117*4],ratio=1.1,depth=.42,sag=0)
# --- nuevos de Gemini
import glob
def big(pat,n,s=2):
    f=glob.glob('/tmp/claude-tool-results/*/mcp-Google_Drive-blob-'+pat+'*')[0];im=np.array(Image.open(f).convert('RGB').resize((966,966),Image.LANCZOS)).astype(float)
    bg=np.median(im[:6].reshape(-1,3),0);d=np.abs(im-bg).max(2);near=d<16;l,k=ndimage.label(near);z=ndimage.sum(near,l,range(1,k+1));out=np.isin(l,np.where(z>900)[0]+1)
    al=np.clip((d-10)/60,0,1);ed=ndimage.binary_dilation(out,iterations=3);A_=np.where(out,0,np.where(ed,al,1))
    rgb=np.where((ed&(A_>0))[...,None],((im-bg*(1-A_[...,None]))/np.maximum(A_,.2)[...,None]).clip(0,255),im)
    return np.dstack([rgb,A_*255])
Z=big('1798595176113','z');y,x=xy(Z);Z[(np.abs(x-482)<297)&(y>621.5+28.5*((x-482)/297.)**2),3]=0;sv('toc37','gorro_zuinglio',Z)
T['gorro_zuinglio']=dict(band=645,ref=[150,815],ratio=1.16,depth=.42,sag=0)
Z=big('1798595176710','c');sv('toc37','casco_centurion',Z);H=lambda p:[(a/2,b/2) for a,b in p]
T['casco_centurion']=dict(kind='cavity',cav_poly=H([(718,1156),(1216,1156),(1214,1290),(1150,1365),(1146,1445),(786,1445),(782,1365),(722,1290)]),grow=1,head=[483,664,166])
Z=big('1798595594603','f');y,x=xy(Z);Z[(np.abs(x-483)<275)&(y>699+50*((x-483)/262.)**2),3]=0;sv('toc37','casco_filisteo_penacho',Z)
T['casco_filisteo_penacho']=dict(band=735,ref=[222,746],ratio=1.1,depth=.45,sag=0)
# --- accesorios
def acc(n,a,**k): sv('acc37',n,a);A[n]=dict(src=n+'.png',**k)
a=L('talit');a[48:182,100:138,3]=0;acc('talit',up(a),layer='body',ref=[30*K,210*K],width=106,refY=45*K,at=[0,-32])
acc('estola_sacerdotal',up(L('estola_sacerdotal')),layer='body',width=72,refY=42*K,at=[0,-34])
E=L('efod_sumo_sacerdote');v=E[...,:3].astype(int);y,x=xy(E);E[(y>225)&(v.min(2)>120)&(v.max(2)-v.min(2)<45)&((x<26)|(x>138)),3]=0
acc('efod_sumo_sacerdote',up(E),layer='body',width=96,refY=22*K,at=[0,-34],)
W=Image.fromarray(up(L('capa_purpura')));W=W.resize((W.width,int(W.height*1.42)),Image.LANCZOS)
acc('capa_purpura',np.array(W),layer='body',width=122,refY=int(45*K*1.42),at=[0,-34])
a=L('palio_arzobispal');g=(a[...,:3].astype(int).max(2)-a[...,:3].astype(int).min(2)<9)&(a[...,0]>185)&(a[...,3]>200);l,k=ndimage.label(g);s=ndimage.sum(g,l,range(1,k+1));a[ndimage.binary_dilation(l==1+np.argmax(s),iterations=2),3]=0
pl=Image.fromarray(up(a,2));pl=pl.resize((pl.width,int(pl.height*.8)),Image.LANCZOS)
acc('palio_arzobispal',np.array(pl),layer='body',width=84,refY=320,at=[0,4])
a=L('espada_cinto');v=a[...,:3].astype(int);y,x=xy(a);a[(v.min(2)>150)&(v.max(2)-v.min(2)<40)&(y>74)&(y<100)&(x>45)&(x<80),3]=0
pd=np.abs((x-25)*.84-(y-20)*.55);sw=a.copy();sw[pd>27,3]=0;be=a.copy();be[(pd<=27)|((y>54)&(x<118)),3]=0
sw=tight(Image.fromarray(up(sw)));be=tight(Image.fromarray(up(be)));sw=sw.rotate(-8,expand=True,resample=Image.BICUBIC);sc=.52;sw=tight(sw.resize((int(sw.width*sc),int(sw.height*sc)),Image.LANCZOS))
c=Image.new('RGBA',(be.width+120,max(be.height,sw.height)+60));c.paste(be,(90,40));c.alpha_composite(sw,(20,0));bw=be.width
acc('espada_cinto',np.array(c),layer='body',ref=[90,90+bw],width=94,refY=100,at=[0,56])
J=L('joyas_reina')
N=crop(J,82,0,350,268);l,k=ndimage.label(ndimage.binary_dilation(N[...,3]>60,iterations=2));s=ndimage.sum(N[...,3]>60,l,range(1,k+1));N[l!=1+np.argmax(s),3]=0
acc('collar_reina',up(N,2),layer='body',width=66,refY=60,at=[0,-34])
def pair(l,r,w,gap,rot=0,px=10):
    ims=[]
    for q,sg in((l,1),(r,-1)):
        im=tight(Image.fromarray(q));im=im.resize((w*px,int(im.height*w*px/im.width)),Image.LANCZOS)
        if rot: im=im.rotate(sg*-rot,expand=True,resample=Image.BICUBIC)
        ims.append(im)
    c=Image.new('RGBA',(gap*px+max(i.width for i in ims),max(i.height for i in ims)))
    c.paste(ims[0],(0,0));c.paste(ims[1],(gap*px,0));return np.array(c)
e=pair(crop(J,20,40,72,206),crop(J,416,40,484,206),11,88);acc('aros_reina',e,layer='face',width=99,refY=0,at=[0,-88])
z=pair(crop(J,18,240,158,370),crop(J,318,240,458,370),26,100,rot=10);acc('brazaletes_reina',z,layer='top',width=130,refY=.5,at=[0,22])
G=L('grilletes');acc('grilletes',G,layer='top',width=112,refY=100,at=[0,40])
for n,w in(('escudo_israelita',78),('escudo_filisteo',78),('escudo_romano',62)): acc(n,up(L(n)),layer='top',width=w,refY=.5,at=[-54,34])
acc('lanza',up(L('lanza')),layer='top',width=72*.33 if L('lanza').shape[1]<60 else 72,refY=.62,at=[54,34])
acc('bolsa_monedas',up(L('bolsa_monedas')),layer='body',width=44,refY=.5,at=[22,58])
rot=lambda a,d:np.array(tight(Image.fromarray(a).rotate(d,expand=True,resample=Image.BICUBIC)))
r=rot(L('baston_anciano'),30);acc('baston_anciano',r,layer='top',width=175*r.shape[1]/r.shape[0],refY=.32,at=[56,34])
r=rot(L('muletas'),28);acc('muletas',r,layer='top',width=205*r.shape[1]/r.shape[0],refY=.42,at=[62,40])
Q=L('arco_carcaj');y,x=xy(Q);ln=55+(x-75)*.655
b1=Q.copy();b1[y>ln+4,3]=0;b1[(y>ln-14)&(x>150)&(x<460)&(y>120),3]=np.where((y>ln-14)&(x>150)&(x<460)&(y>120),0,b1[...,3])[(y>ln-14)&(x>150)&(x<460)&(y>120)];q=Image.fromarray(b1);ImageDraw.Draw(q).line([(66,50),(545,360)],fill=(214,200,170,255),width=3);b1=np.array(q);r=rot(b1,-57);acc('arco',r,layer='top',width=165*r.shape[1]/r.shape[0],refY=.5,at=[62,34])
b2=Q.copy();b2[y<=ln+3,3]=0;r=rot(b2,-30);acc('carcaj',r,layer='back',width=150*r.shape[1]/r.shape[0],refY=.4,at=[-22,-14])
V=L('venda_ojos');V[150:,286:,3]=0;V[185:,:,3]=0;y,x=xy(V);V[(x>=88)&(x<=468)&(y>150-14*((x-278)/190.)**2),3]=0;acc('venda_ojos',V,layer='face',crop_x=[88,468],ref=[88,468],width=93,refY=88,at=[0,-98])
acc('pipa',L('pipa'),layer='face',ref=[492,519],width=2.4,refY=26,at=[4,-72])
# --- rehechos (Ernesto, 29 dic): de frente, a medida del cuerpo y de los brazos
def big2(pat,s,thr=60):
    f=glob.glob('/tmp/claude-tool-results/*/mcp-Google_Drive-blob-'+pat+'*')[0];q=Image.open(f).convert('RGB');vw={1024:1024}.get(q.width,2576 if q.width>1.3*q.height else 1932);print(pat,q.size,vw);im=np.array(q.resize((int(vw*s),int(q.height*vw/q.width*s)),Image.LANCZOS)).astype(float)
    bg=np.median(im[:6].reshape(-1,3),0);d=np.abs(im-bg).max(2);near=d<16;l,k=ndimage.label(near);z=ndimage.sum(near,l,range(1,k+1));out=np.isin(l,np.where(z>thr)[0]+1)
    al=np.clip((d-10)/60,0,1);ed=ndimage.binary_dilation(out,iterations=3);A_=np.where(out,0,np.where(ed,al,1))
    rgb=np.where((ed&(A_>0))[...,None],((im-bg*(1-A_[...,None]))/np.maximum(A_,.2)[...,None]).clip(0,255),im)
    return np.dstack([rgb,A_*255])
# birrete: enderezar la base (venia curvada hacia abajo)
Z=big2('1798597129794',1);u=(np.arange(Z.shape[1])-512)/260.;Sx=74*np.clip(1-u**2,0,1);yo=np.arange(Z.shape[0]);O=np.zeros_like(Z)
for X in range(Z.shape[1]):
    s=Sx[X];ys=np.interp(yo,[0,400,650-s,1023-s,1023],[0,400,650,1023,1023])
    for ch in range(4): O[:,X,ch]=np.interp(ys,yo,Z[:,X,ch])
sv('toc37','birrete_doctor',O);T['birrete_doctor']=dict(band=694,ref=[254,770],ratio=1.1,depth=.42,sag=0)
# espada al cinto y bolsa: cinturon del ancho del cuerpo
a=big2('1798597130578',.6);a=a[int(795*.6):int(1785*.6),int(140*.6):int(1792*.6)]
acc('espada_cinto',a,layer='body',width=94,refY=int(105*.6),at=[0,60])
a=big2('1798597241541',.6);a=a[int(712*.6):int(1735*.6),int(45*.6):int(1885*.6)]
acc('bolsa_monedas',a,layer='body',width=94,refY=int(90*.6),at=[0,60])
# brazaletes y grilletes: uno por muñeca, inclinados como el brazo
px=12
def cuffs(im,w,cy,H,extra=None):
    c=Image.new('RGBA',(130*px,H*px))
    if extra: extra(c)
    q=im.resize((int(w*px),int(im.height*w*px/im.width)),Image.LANCZOS)
    for sg in(-1,1):
        r=(q if sg<0 else q.transpose(Image.FLIP_LEFT_RIGHT)).rotate(sg*8,expand=True,resample=Image.BICUBIC)
        c.alpha_composite(r,(int((65+sg*47.5)*px-r.width/2),int(cy*px-r.height/2)))
    return np.array(c)
b=tight(Image.fromarray(big2('1798597217552',.5).astype(np.uint8)))
acc('brazaletes_reina',cuffs(b,27,12,24),layer='top',ref=[0,130*px],width=130,refY=12*px,at=[0,22])
G=big2('1798597131399',.5,25).astype(np.uint8);cu=tight(Image.fromarray(G[232:364,95:455]));ch=Image.fromarray(G[366:622,340:950])
def cad(c):
    w=int(105*px);k=ch.resize((w,int(ch.height*w/ch.width*.85)),Image.LANCZOS);c.alpha_composite(k,(int(65*px-w/2),int(14*px)))
acc('grilletes',cuffs(cu,27,12,60,cad),layer='top',ref=[0,130*px],width=130,refY=12*px,at=[0,26])
# filacteria de la frente: caja en foto + correa
B=poly(L('filacterias'),[(163,14),(213,6),(272,36),(272,84),(303,98),(303,142),(246,174),(126,131),(126,92),(163,72)])
B=tight(Image.fromarray(B));px=10;c=Image.new('RGBA',(860,300));
tx=Image.open(S+'venda_ojos.png').convert('RGBA').crop((110,70,440,100)).resize((800,62),Image.LANCZOS);t=np.array(tx);cc=np.array(c)
for X in range(800):
    dy=int(150+60*((X-400)/400.)**2);cc[dy:dy+62,X+30]=np.where(t[:,X:X+1,3:]>0,t[:,X:X+1],[60,48,44,255])[:,0]
    cc[dy:dy+5,X+30,:3]=cc[dy:dy+5,X+30,:3]*.6;cc[dy+57:dy+62,X+30,:3]=cc[dy+57:dy+62,X+30,:3]*.6
c=Image.fromarray(cc);w=270;B=B.resize((w,int(B.height*w/B.width)),Image.LANCZOS);c.alpha_composite(B,(430-w//2,20))
acc('filacterias',np.array(c),layer='face',width=86,refY=180,at=[0,-120])
json.dump({k:{'src':k+'.png',**v} for k,v in T.items()},open('toc37.json','w'),indent=1);json.dump(A,open('acc37.json','w'),indent=1);print(len(T),len(A))
