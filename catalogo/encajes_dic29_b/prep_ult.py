import glob,json,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage
g=lambda p:glob.glob('/tmp/claude-tool-results/*/mcp-Google_Drive-blob-'+p+'*')[0]
def key(p,holes=True,W=1932):
    q=Image.open(g(p)).convert('RGB').resize((W,W),Image.LANCZOS);im=np.array(q).astype(float)
    bgm=np.array([ndimage.zoom(np.array(q.resize((8,8),Image.BOX))[...,c].astype(float)*0+np.median(im[:8].reshape(-1,3),0)[c],W/8,order=1) for c in range(3)]).transpose(1,2,0)
    d=np.abs(im-bgm).max(2);near=d<20;l,k=ndimage.label(near);b=set(np.r_[l[0],l[-1],l[:,0],l[:,-1]])-{0}
    ok=list(b)
    if holes: s=ndimage.sum(near,l,range(1,k+1));ok+=list(np.where(s>120)[0]+1)
    out=np.isin(l,ok);ed=ndimage.binary_dilation(out,iterations=3)&~out
    al=np.where(out,0,np.where(ed,np.clip((d-12)/60,0,1),1))
    rgb=np.where((ed&(al>0))[...,None],((im-bgm*(1-al[...,None]))/np.maximum(al,.25)[...,None]).clip(0,255),im)
    l,k=ndimage.label(al>.1);s=ndimage.sum(al>.1,l,range(1,k+1));al=np.where(np.isin(l,np.where(s<40)[0]+1),0,al)
    return np.dstack([rgb,al*255])
def despill(a):
    r,g_,b=a[...,0],a[...,1],a[...,2];dist=ndimage.distance_transform_edt(a[...,3]>5)
    p=np.clip((b-np.maximum(r,g_*.98)-3)/57.,0,1)*(dist<28);BG=np.array([63,111,168.])
    q=1-p*.95;rgb=((a[...,:3]-BG*(p*.95)[...,None])/np.maximum(q,.2)[...,None]).clip(0,255)
    rgb[...,2]=np.minimum(rgb[...,2],np.maximum(rgb[...,0],rgb[...,1])*1.02+2)
    # tono frio restante cerca del borde: igualar canales hacia el gris
    e=(dist<28)&(rgb[...,1]>rgb[...,0]*1.06)&(rgb[...,2]>rgb[...,0]*1.06);gr=np.minimum(rgb[...,0],rgb.min(2))
    for c in (1,2): rgb[...,c]=np.where(e,gr*1.02+1,rgb[...,c])
    return np.dstack([rgb,a[...,3]*q])
def sv(a,f,m):
    im=Image.fromarray(a.astype(np.uint8));im=im.crop(im.getchannel('A').point(lambda v:255 if v>25 else 0).getbbox());im.thumbnail((m,m),Image.LANCZOS);im.save(f,optimize=True);return im
S=[]
S.append(sv(despill(key('1798598180800')),'/home/claude/gen/bestia_tierra.png',1000))
S.append(sv(despill(key('1798598181438')),'/home/claude/gen/macho_cabrio_daniel8.png',1000))
H=despill(key('1798598249379'))
lab,k=ndimage.label(ndimage.binary_dilation(H[...,3]>60,iterations=5));s=ndimage.sum(lab>0,lab,range(1,k+1));big=np.argsort(s)[-4:]+1
near=ndimage.distance_transform_edt(~np.isin(lab,big),return_indices=True)[1];own=lab[near[0],near[1]]
for i in big:
    cy,cx=ndimage.center_of_mass(lab==i);n={(0,0):'blanco',(0,1):'rojo',(1,0):'negro',(1,1):'palido'}[(int(cy>966),int(cx>966))]
    a=H.copy();a[own!=i,3]=0;S.append(sv(a,f'/home/claude/gen/caballo_{n}.png',900))
# turbante
a=key('1798598287559',False);t=255-np.array(Image.open('/tmp/heb.png').convert('L')).astype(float)
ys,xs=np.where(t>60);t=Image.fromarray(t[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8));w=560;t=np.array(t.resize((w,int(t.height*w/t.width)),Image.LANCZOS))/255.;print('texto',t.shape)
M=np.zeros(a.shape[:2])
for X in range(w):
    u=(X-w/2)/400;y0=int(1303-t.shape[0]/2+34*u*u);M[y0:y0+t.shape[0],966-w//2+X]=t[:,X]
M=ndimage.gaussian_filter(M,.8);li=np.clip(ndimage.shift(M,(4,3))-M,0,1)
for c,v in enumerate((74,42,8)): a[...,c]=a[...,c]*(1-.88*M)+v*.88*M;a[...,c]=a[...,c]*(1-.6*li)+(255,240,180)[c]*.6*li
y,x=np.mgrid[:1932,:1932];a[y>1478+92*((x-966)/512.)**2,3]=0
q=Image.fromarray(a.astype(np.uint8));q=q.resize((966,int(966*.84)),Image.LANCZOS);q.save('tur/turbante_sumo_sacerdote.png');k=.5
json.dump({'turbante_sumo_sacerdote':dict(src='turbante_sumo_sacerdote.png',band=int(1562*.5*.84),ref=[212,756],ratio=1.12,depth=.42,sag=0)},open('tur.json','w'))
C=Image.new('RGB',(2100,1400),(150,120,90))
for i,im in enumerate(S): j=im.copy();j.thumbnail((680,680));C.paste(j,(i%3*700+10,i//3*700+10),j)
C.save('/tmp/s.png')
