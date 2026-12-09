from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
S=1024; F='vis/MBStudioUI/fonts/'
img=Image.new('RGBA',(S,S),(0,0,0,0))
# telaio: quadrato arrotondato stile macOS (margine 100, raggio 185)
m=100; box=(m,m,S-m,S-m)
sh=Image.new('RGBA',(S,S),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((m,m+14,S-m,S-m+14),185,fill=(0,0,0,170))
img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
grad=Image.new('RGBA',(S,S)); gd=ImageDraw.Draw(grad)
for y in range(S):
    t=y/S; c=int(0x1a*(1-t)+0x09*t); gd.line([(0,y),(S,y)],fill=(c,c,c+1,255))
mask=Image.new('L',(S,S),0); ImageDraw.Draw(mask).rounded_rectangle(box,185,fill=255)
img.paste(grad,(0,0),mask)
d=ImageDraw.Draw(img)
d.rounded_rectangle(box,185,outline=(60,62,66,255),width=3)
# vano incassato con la curva della stanza: misura (grigia) e corretta (piatta, verde)
r=(190,300,S-190,640)
d.rounded_rectangle(r,10,fill=(5,5,6,255),outline=(38,40,43,255),width=3)
for i in range(1,8):
    x=r[0]+(r[2]-r[0])*i/8; d.line([(x,r[1]+8),(x,r[3]-8)],fill=(24,25,27,255),width=2)
mid=(r[1]+r[3])/2
pts=[]
for i in range(0,201):
    t=i/200; x=r[0]+20+(r[2]-r[0]-40)*t
    y=mid+70*math.sin(t*9)*math.exp(-t*2.2)+18*math.sin(t*31)*(1-t)
    pts.append((x,y))
d.line(pts,fill=(155,157,162,255),width=7,joint='curve')
gl=Image.new('RGBA',(S,S),(0,0,0,0)); g2=ImageDraw.Draw(gl)
g2.line([(r[0]+20,mid-2),(r[2]-20,mid-2)],fill=(62,224,92,255),width=16)
img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(10)))
d.line([(r[0]+20,mid-2),(r[2]-20,mid-2)],fill=(140,255,160,255),width=7)
# scritta
f=ImageFont.truetype(F+'BebasNeue-Regular.ttf',150)
t='STANZALINEARE'; w=d.textlength(t,font=f)
while w>S-2*170:
    f=ImageFont.truetype(F+'BebasNeue-Regular.ttf',f.size-4); w=d.textlength(t,font=f)
d.text(((S-w)/2,680),t,font=f,fill=(243,243,241,255))
# logo MBSTUDIO91 stampato
wm=Image.open('vis/MBStudioUI/brand/mbstudio91-wordmark.png')
ww=440; wm=wm.resize((ww,int(246*ww/2071)),Image.LANCZOS)
a=wm.split()[3]; white=Image.new('RGBA',wm.size,(243,243,241,255)); white.putalpha(a.point(lambda v:int(v*.9)))
img.alpha_composite(white,((S-ww)//2,200))
# LED verde in alto a destra
led=Image.new('RGBA',(S,S),(0,0,0,0)); ImageDraw.Draw(led).ellipse((790,205,830,245),fill=(62,224,92,255))
img.alpha_composite(led.filter(ImageFilter.GaussianBlur(9))); ImageDraw.Draw(img).ellipse((798,213,822,237),fill=(150,255,165,255))
img.save('icon.png')
img.save('icon.ico',sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])
img.resize((256,256),Image.LANCZOS).save('/home/claude/kit/icon-anteprima.png')
