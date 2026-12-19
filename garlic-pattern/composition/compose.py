import sys, random, numpy as np, cv2
from PIL import Image
from scipy import ndimage as nd
seed=int(sys.argv[1]); out=sys.argv[2]; target=float(sys.argv[3]) if len(sys.argv)>3 else 0.18
rng=random.Random(seed)
W,H=2400,3600; BG=np.array([249,245,234],np.float32)
def load(n,erode=0):
    a=np.array(Image.open(f'units/{n}.png')).astype(np.float32)
    if erode: a[...,3]=cv2.erode(a[...,3],np.ones((3,3)),iterations=erode)
    return a
U={'hero':load('bulb_stems',2),'braid':load('braid',1),'bulb':load('single_bulb',1),'star':load('star_flower',1)}
def xform(img,scale,ang,flip):
    if flip: img=img[:,::-1]
    h,w=img.shape[:2]; img=cv2.resize(img,(max(1,int(w*scale)),max(1,int(h*scale))),interpolation=cv2.INTER_AREA if scale<1 else cv2.INTER_CUBIC)
    h,w=img.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),ang,1)
    c,s=abs(M[0,0]),abs(M[0,1]); nw,nh=int(h*s+w*c),int(h*c+w*s)
    M[0,2]+=nw/2-w/2; M[1,2]+=nh/2-h/2
    # premultiply to avoid dark fringes
    pre=img.copy(); pre[...,:3]*=pre[...,3:4]/255
    r=cv2.warpAffine(pre,M,(nw,nh),flags=cv2.INTER_LINEAR,borderValue=0)
    a=r[...,3:4]/255; r[...,:3]=np.where(a>1e-3,r[...,:3]/np.maximum(a,1e-3),0); return r
placed=[]; cov=np.zeros((H,W),np.float32)
def alpha_at(r,cx,cy):
    h,w=r.shape[:2]; x0,y0=int(cx-w/2),int(cy-h/2)
    m=np.zeros((H,W),np.float32)
    xs0,ys0=max(0,x0),max(0,y0); xs1,ys1=min(W,x0+w),min(H,y0+h)
    if xs1<=xs0 or ys1<=ys0: return m
    m[ys0:ys1,xs0:xs1]=r[ys0-y0:ys1-y0,xs0-x0:xs1-x0,3]/255; return m
def ok_variety(kind,cx,cy,scale,ang,flip,rad):
    for p in placed:
        if p['kind']!=kind: continue
        if (p['cx']-cx)**2+(p['cy']-cy)**2<rad**2:
            same=abs(((p['ang']-ang+180)%360)-180)<35 and p['flip']==flip and abs(p['scale']/scale-1)<0.2
            if same: return False
    return True
def place(kind,cx,cy,scale,ang,flip,z):
    r=xform(U[kind],scale,ang,flip)
    placed.append(dict(kind=kind,cx=cx,cy=cy,scale=scale,ang=ang,flip=flip,z=z,r=r))
    global cov; cov=np.maximum(cov,alpha_at(r,cx,cy))
def choose(kind,cx,cy,smin,smax,amax,rad,tries=30):
    for _ in range(tries):
        s=rng.uniform(smin,smax); a=rng.uniform(-amax,amax); f=rng.random()<0.5
        if ok_variety(kind,cx,cy,s,a,f,rad): return s,a,f
    return s,a,f
# heroes on a jittered staggered grid, different sizes and directions
cols,rows=2,3
for j in range(rows):
    for i in range(cols):
        cx=(i+0.5+(0.5 if j%2 else 0))*W/cols+rng.uniform(-150,150); cy=(j+0.5)*H/rows+rng.uniform(-120,120)
        if cx>W+100: cx-=W
        if rng.random()<0.15: continue
        s,a,f=choose('hero',cx,cy,1.15,1.75,70,1600)
        place('hero',cx,cy,s,a,f,rng.uniform(2,4))
# braids
for k in range(5):
    cx,cy=rng.uniform(0,W),rng.uniform(0,H)
    s,a,f=choose('braid',cx,cy,1.0,1.5,60,1400)
    place('braid',cx,cy,s,a,f,rng.uniform(1,5))
# fill gaps with bulbs/stars sized to the gap, so they overlap neighbours
for it in range(90):
    empty=(cov<0.3).astype(np.uint8); empty[[0,-1],:]=0; empty[:,[0,-1]]=0
    frac=(cov<0.3).mean()
    d=cv2.distanceTransform(empty,cv2.DIST_L2,5)
    if d.max()<target: break
    ys,xs=np.where(d>d.max()*0.6); k=rng.randrange(len(ys)); cy,cx=int(ys[k]),int(xs[k]); g=d[cy,cx]
    kind=rng.choice(['bulb','star','braid','hero'] if g>260 else ['bulb','star'])
    base=max(U[kind].shape[:2])*(0.6 if kind=='hero' else 1)
    lo,hi=(2.0*g)/base,(2.9*g)/base   # bigger than the gap -> overlaps / touches neighbours
    lo,hi=max(lo,1.1 if kind!='braid' else 0.9),max(hi,1.4 if kind!='braid' else 1.1)
    s,a,f=choose(kind,cx,cy,lo,min(hi,2.2),180 if kind!='braid' else 60,500)
    place(kind,cx,cy,s,a,f,rng.uniform(0,6))
print('units',len(placed),'bg left',round(float((cov<0.3).mean()),3))
canvas=np.ones((H,W,3),np.float32)*BG
for p in sorted(placed,key=lambda p:p['z']):
    r=p['r']; h,w=r.shape[:2]; x0,y0=int(p['cx']-w/2),int(p['cy']-h/2)
    xs0,ys0=max(0,x0),max(0,y0); xs1,ys1=min(W,x0+w),min(H,y0+h)
    if xs1<=xs0 or ys1<=ys0: continue
    sub=r[ys0-y0:ys1-y0,xs0-x0:xs1-x0]; a=sub[...,3:4]/255
    # soft shadow for layering
    sh=cv2.GaussianBlur(a[...,0],(0,0),6)[...,None]*0.18
    region=canvas[ys0:ys1,xs0:xs1]; region*=1-sh
    canvas[ys0:ys1,xs0:xs1]=region*(1-a)+sub[...,:3]*a
Image.fromarray(np.clip(canvas,0,255).astype('uint8')).save(out,quality=94)
Image.fromarray(np.clip(canvas,0,255).astype('uint8')).resize((W//3,H//3)).save(out.replace('.jpg','_small.jpg'))
