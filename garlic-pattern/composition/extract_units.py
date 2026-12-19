from PIL import Image; import numpy as np, cv2
from scipy import ndimage as nd
U='/root/.claude/uploads/e12254fb-4991-5f46-b894-cb0e9d2fcf9e/'
def save(img,mask,name,fill=True):
    if fill: mask=nd.binary_fill_holes(mask)
    lab,n=nd.label(mask); 
    if n>1:
        s=nd.sum(mask,lab,range(1,n+1)); mask=lab==(np.argmax(s)+1)
    a=cv2.GaussianBlur(mask.astype(np.float32),(3,3),0)
    ys,xs=np.where(mask); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    rgba=np.dstack([img,(a*255).astype('uint8')])[y0:y1,x0:x1]
    Image.fromarray(rgba).save('units/'+name+'.png'); print(name,rgba.shape)
# image 1: mint background
im=np.array(Image.open(U+'644a4f88-image.jpg').convert('RGB'))
hsv=cv2.cvtColor(im,cv2.COLOR_RGB2HSV)
bg=cv2.inRange(hsv,(45,40,120),(90,255,255))>0
fg=~bg; fg=nd.binary_opening(fg,iterations=1); fg=nd.binary_closing(fg,iterations=2)
fg[780:,520:]=False  # watermark area
save(im,fg,'bulb_stems',fill=False)
# image 2: grabcut per unit
im=np.array(Image.open(U+'d6cd2d3a-image.jpg').convert('RGB'))
def gc(rect,name):
    m=np.zeros(im.shape[:2],np.uint8); b=np.zeros((1,65)); f=np.zeros((1,65))
    hsv=cv2.cvtColor(im,cv2.COLOR_RGB2HSV); H=hsv[...,0].astype(int)
    x,y,w,h=rect; m[:]=0; m[y:y+h,x:x+w]=2
    pinkish=((H>130)|(H<18))&(hsv[...,1]>40)
    m[y:y+h,x:x+w][pinkish[y:y+h,x:x+w]]=3
    cv2.grabCut(cv2.cvtColor(im,cv2.COLOR_RGB2BGR),m,None,b,f,8,cv2.GC_INIT_WITH_MASK)
    mm=(m==1)|(m==3); mm=nd.binary_opening(mm,iterations=1)
    save(im,mm,name)
gc((60,45,240,310),'single_bulb')
hsv2=cv2.cvtColor(im,cv2.COLOR_RGB2HSV);H2=hsv2[...,0].astype(int)
line=((H2>120)|(H2<20))&(hsv2[...,2]<170)&(hsv2[...,1]>50)
reg=np.zeros_like(line);reg[560:780,0:305]=True
ln=line&reg; ln=nd.binary_closing(ln,structure=np.ones((3,3)),iterations=5)
ln=nd.binary_fill_holes(ln); ln=nd.binary_opening(ln,iterations=1)
save(im,ln,'star_flower')
gc((300,0,316,919),'braid')
