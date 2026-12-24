import sys,os,numpy as np
from PIL import Image,ImageFilter
G=dict(zip('hobbies online experience dam-toolkit folding-landscape grid-ecosystem lrrk2'.split(),(.22,.6,.45,.7,.3,.5,.25)))
for k in sys.argv[1:]:
    im=Image.open(f'f_{k}.png').convert('RGB'); a=np.asarray(im,float)/255
    if k in G:
        b=np.clip(a.max(2,keepdims=True)-.72,0,1)/.28*a; bi=Image.fromarray((b*255).astype('uint8'))
        for rad,w in((10,.5),(34,.6)): a=1-(1-a)*(1-np.clip(np.asarray(bi.filter(ImageFilter.GaussianBlur(rad)),float)/255*w*G[k],0,1))
    a+=np.random.RandomState(0).normal(0,.0022,a.shape)
    q=88; o=f'images/renders/{k}.jpg'
    while 1:
        Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save(o,quality=q,optimize=True,progressive=True)
        if os.path.getsize(o)<195000: break
        q-=3
    print(k,im.size,q,os.path.getsize(o))
