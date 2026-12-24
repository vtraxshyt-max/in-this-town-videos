from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from collections import deque
src=Image.open('/root/.claude/uploads/806c0a33-374c-51f2-8d41-ec04373166b7/e028abb4-image.png').convert('RGBA').crop((300,0,800,450))
K=4;im=src.resize((500*K,450*K),Image.LANCZOS);k=K/2
W=[(262,895),(240,850),(225,800),(218,760),(214,715),(238,755),(268,784),(243,735),(231,690),(233,640),(250,663),(290,684),(270,650),(255,612),(250,580),(250,545),(258,520),(270,550),(302,582),(308,572),(322,600),(308,565),(306,520),(312,480),(316,455),(325,430),(333,408),(336,425),(337,460),(343,500),(345,450),(349,420),(353,385),(373,360),(368,390),(364,418),(375,385),(385,367),(395,385),(412,415),(430,442),(417,410),(408,385),(405,359),(409,358),(420,375),(435,405),(453,440),(470,455),(490,478),(505,492),(520,507),(512,488),(530,493),(545,508),(560,522),(550,503),(537,478),(527,455),(524,430),(537,402),(546,420),(554,437),(549,452),(560,470),(578,490),(592,512),(583,490),(576,465),(568,440),(560,422),(556,400),(555,378),(566,365),(575,380),(584,398),(590,415),(605,440),(618,475),(632,503),(628,485),(643,515),(632,485),(625,455),(618,430),(614,400),(613,388),(618,388),(630,415),(650,460),(660,485),(672,512),(682,550),(682,585),(677,620),(666,650),(685,620),(697,580),(700,545),(712,590),(718,630),(715,660),(705,700),(692,725),(708,705),(724,685),(730,700),(728,735),(736,768),(742,790),(744,810),(740,850),(725,893),(725,920),(262,920)]
m=Image.new('L',im.size,255);d=ImageDraw.Draw(m);d.polygon([(x*k,y*k) for x,y in W],fill=0)
low=Image.new('L',im.size,255);d=ImageDraw.Draw(low);d.rectangle([0,822*k,im.size[0],im.size[1]],fill=0)
for P in([(183,780),(192,808),(205,835),(235,880),(262,895),(240,850),(225,800),(215,760)],[(768,770),(760,820),(748,860),(725,893),(740,850),(744,800),(742,770)]):d.polygon([(x*k,y*k) for x,y in P],fill=255)
a=np.asarray(im).astype(float);A=a[...,3].copy();rgb=a[...,:3]
A[A<90]=0
# keep only the big connected piece of the cut-out
s=np.asarray(Image.fromarray((A>90).astype('uint8')*255).resize((500,450)))>127
seen=np.zeros_like(s);q=deque([(100,240)]);seen[100,240]=1
while q:
    y,x=q.popleft()
    for u,v in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
        if 0<=u<450 and 0<=v<500 and s[u,v] and not seen[u,v]:seen[u,v]=1;q.append((u,v))
keep=Image.fromarray(seen.astype('uint8')*255).filter(ImageFilter.MaxFilter(3)).resize(im.size)
M=np.minimum(np.minimum(np.asarray(m),np.asarray(low)),np.asarray(keep)).astype(float)
# no face ink may stay in the hair
ink=((rgb.max(2)<120)|((rgb[...,0]-rgb[...,1])>50))&(np.arange(im.size[1])[:,None]>340*k)
ink=np.asarray(Image.fromarray(ink.astype('uint8')*255).filter(ImageFilter.MaxFilter(7)));M[ink>0]=0
M=np.asarray(Image.fromarray(M.astype('uint8')).filter(ImageFilter.GaussianBlur(1.1))).astype(float)
g=rgb.mean(2,keepdims=True);rgb=np.where(A[...,None]>200,rgb*.4+g*.6,238);rgb=np.clip((rgb-228)*1.12+231,0,255)
# bleed colour outwards so the edges never go dark
out=np.dstack([rgb,np.minimum(A,M)]).astype('uint8');Image.fromarray(out).save('av/hair.png',optimize=True)
bg=Image.new('RGB',im.size,(200,60,60));bg.paste(Image.fromarray(out),mask=Image.fromarray(out[...,3]));bg.resize((1000,900)).save('hm.png')
