import sys,os,numpy as np
from PIL import Image,ImageFilter,ImageDraw,ImageFont
G=dict(zip('hobbies online experience dam-toolkit folding-landscape grid-ecosystem lrrk2 hobby-dance hobby-games social-preview'.split(),(.22,.6,.45,.7,.3,.5,.25,.3,.3,.35)))
def caption(im):
    # drawn at 4x and reduced, so letter edges stay clean
    q=4; l=Image.new('RGBA',(im.width*q,im.height*q),(0,0,0,0)); d=ImageDraw.Draw(l); F='/usr/share/fonts/truetype/liberation/LiberationMono-%s.ttf'
    x=72*q; d.rectangle((x,222*q,x+88*q,227*q),fill='#dc143c')
    d.text((x,310*q),'Karthik Rajesh',font=ImageFont.truetype(F%'Bold',72*q),fill='#d4af37',anchor='ls'); d.text((x+2*q,366*q),'Biology, complex systems and code',font=ImageFont.truetype(F%'Regular',30*q),fill='#e4e2dd',anchor='ls')
    l=l.resize(im.size,Image.LANCZOS); im=im.convert('RGBA'); im.alpha_composite(l); return im.convert('RGB')
for k in sys.argv[1:]:
    im=Image.open(f'f_{k}.png').convert('RGB'); a=np.asarray(im,float)/255
    if k in G:
        b=np.clip(a.max(2,keepdims=True)-.72,0,1)/.28*a; bi=Image.fromarray((b*255).astype('uint8'))
        for rad,w in((10,.5),(34,.6)): a=1-(1-a)*(1-np.clip(np.asarray(bi.filter(ImageFilter.GaussianBlur(rad)),float)/255*w*G[k],0,1))
    a+=np.random.RandomState(0).normal(0,.0022,a.shape)
    if k=='social-preview': a=np.asarray(caption(Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8'))),float)/255
    q=92 if k=='social-preview' else 88; o=f'images/renders/{k}.jpg'
    if k=='social-preview': o=o.replace('renders/','')
    while 1:
        Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save(o,quality=q,optimize=True,progressive=True)
        if os.path.getsize(o)<195000: break
        q-=3
    print(k,im.size,q,os.path.getsize(o))
