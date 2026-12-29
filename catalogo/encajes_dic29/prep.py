import json,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage
S='/home/claude/gen/cut3/'
def L(n): return np.array(Image.open(S+n+'.png')).astype(float)
def sv(n,a,d): Image.fromarray(a.clip(0,255).astype(np.uint8)).save(f'{d}/{n}.png')
bg=np.array([219,219,218.])
toc='bonnet_ejercito_salvacion velo_madre_teresa toca_monja_negra toca_monja_medieval velo_nupcial_rojo corona_imperial sombrero_ala_ancha_negro ushanka panuelo_bordado_flecos gorra_militar bombin'.split()
acc='collar_cruz_obispo estola_bordada_gorjal escapulario_cuero charreteras corona_flores'.split()
for n in toc+acc:
    a=L(n);yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]
    if n in('collar_cruz_obispo','estola_bordada_gorjal','corona_flores','panuelo_bordado_flecos'):
        rgb=a[...,:3];sat=rgb.max(2)-rgb.min(2);m=(sat<20)&(rgb.min(2)>185)&(a[...,3]>0)
        if n=='collar_cruz_obispo': m&=(yy<290)|((np.abs(rgb-bg).max(2)<9))
        if n=='estola_bordada_gorjal': m&=yy>540
        # solo zonas que no sean un filo de un pixel
        soft=np.array(Image.fromarray(((~ndimage.binary_dilation(m))*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)))
        a[...,3]=np.minimum(a[...,3],soft)
    if n=='velo_madre_teresa':
        lim=560-115*((xx-275)/275.)**2;a[...,3]*=np.clip(lim-yy,0,1)
    if n=='velo_nupcial_rojo':
        lim=548-62*((xx-281)/281.)**2;a[...,3]*=np.clip(lim-yy,0,1)
    if n=='collar_cruz_obispo':
        a[(yy>22)&(yy<92)&(xx>38)&(xx<364)&(yy>22+((np.abs(xx-201)>140)*0)),3]=0 if False else a[(yy>22)&(yy<92)&(xx>38)&(xx<364),3]
        a[(yy<92)&(xx>32)&(xx<370)&(np.abs(xx-201)<165-(yy)*.35),3]=0
    if n=='collar_cruz_obispo': a[:34,:,3]=0
    sv(n,a,'toc' if n in toc else 'acc')
nada=[0,0,0,0]
T={
'bonnet_ejercito_salvacion':dict(kind='cavity',cav_ellipse=[229,240,106,112],grow=1,head=[229,257,138]),
'velo_madre_teresa':dict(kind='cavity',cav_poly=[(172,250),(185,180),(215,112),(260,88),(300,80),(330,98),(368,150),(384,210),(392,270),(382,330),(355,375),(250,455),(210,440),(188,400),(178,330)],grow=1,head=[280,220,136]),
'toca_monja_negra':dict(kind='cavity',cav_rect=nada,head=[278,240,143]),
'toca_monja_medieval':dict(kind='cavity',cav_rect=nada,head=[278,250,143]),
'velo_nupcial_rojo':dict(kind='cavity',cav_poly=[(184,190),(230,180),(262,192),(282,202),(300,192),(335,180),(380,190),(383,300),(383,362),(183,362),(183,300)],grow=1,open_below=True,head=[282,246,101]),
'ushanka':dict(kind='cavity',cav_poly=[(112,244),(385,244),(372,300),(345,370),(320,400),(175,400),(150,370),(124,300)],grow=1,head=[248,262,152]),
'panuelo_bordado_flecos':dict(kind='cavity',cav_rect=nada,head=[245,212,168]),
'corona_imperial':dict(band='bottom',ref=[36,400],ratio=1.12,depth=.4,sag=.05),
'sombrero_ala_ancha_negro':dict(band='bottom',ref='max',ratio=1.8,depth=.36,sag=0),
'gorra_militar':dict(band=500,ref=[125,900],ratio=1.08,depth=.34,sag=0),
'bombin':dict(band='bottom',ref='max',ratio=1.5,depth=.38,sag=0)}
A={
'collar_cruz_obispo':dict(layer='body',width=60,at=[0,-34],refY=34),
'estola_bordada_gorjal':dict(layer='body',width=102,at=[0,-62],refY=0),
'escapulario_cuero':dict(layer='body',width=60,at=[0,-37],refY=0),
'charreteras':dict(layer='top',width=128,at=[0,-40],refY=0),
'corona_flores':dict(layer='ring',width=122,at=[0,-121],refY=.5,split=.42,squash=.7)}
for d in(T,A):
    for k in d: d[k]={'src':k+'.png',**d[k]}
json.dump(T,open('toc.json','w'),indent=1);json.dump(A,open('acc.json','w'),indent=1)
