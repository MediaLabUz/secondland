from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
K=2
W,H=1080*K,1920*K
BG=(14,14,16); LIME=(208,255,58); WH=(246,246,244); GR=(160,160,164); INK=(14,14,16); CARD=(28,28,32)
F="/usr/share/fonts/opentype/inter/Inter-%s.otf"
def f(w,s): return ImageFont.truetype(F%w,int(s*K))
g=Image.new("RGB",(W,H),BG); gd=ImageDraw.Draw(g)
gd.ellipse([560*K,-300*K,1360*K,500*K],fill=(70,92,10))
gd.ellipse([-400*K,1500*K,300*K,2200*K],fill=(40,52,8))
img=g.filter(ImageFilter.GaussianBlur(170*K))
d=ImageDraw.Draw(img)
def T(x,y,t,font,fill): d.text((x*K,y*K),t,font=font,fill=fill)
def tw(t,font): return d.textlength(t,font=font)/K
def wrap(t,font,mw):
    out=[];cur=""
    for w in t.split():
        n=(cur+" "+w).strip()
        if tw(n,font)<=mw: cur=n
        else: out.append(cur);cur=w
    out.append(cur);return out
# header
T(80,100,"secondland",f("Bold",46),WH)
d.ellipse([(80+262)*K,(100+38)*K,(80+262+14)*K,(100+52)*K],fill=LIME)
pf=f("SemiBold",26); lab="TELEGRAM-КАНАЛ"; w=tw(lab,pf)
d.rounded_rectangle([(1000-w-52)*K,96*K,1000*K,152*K],radius=28*K,outline=LIME,width=3*K)
T(1000-w-26,109,lab,pf,LIME)
# headline
hf=f("Black",166); y=225
for t,c in [("ПРОДАЙ",WH),("ЛИШНЕЕ.",WH),("КУПИ",LIME),("ЛУЧШЕЕ.",LIME)]:
    T(72,y,t,hf,c); y+=152
# sticker
S=int(210*K); st=Image.new("RGBA",(S,S),(0,0,0,0)); sd=ImageDraw.Draw(st)
sd.ellipse([4,4,S-4,S-4],fill=LIME)
sd.ellipse([16,16,S-16,S-16],outline=INK,width=3)
def ct(t,font,yy):
    wv=sd.textlength(t,font=font); sd.text(((S-wv)/2,yy),t,font=font,fill=INK)
ct("от людей",f("Black",34),int(52*K)); ct("к людям",f("Black",34),int(92*K))
ct("без посредников",f("Bold",19),int(138*K))
st=st.rotate(-12,resample=Image.BICUBIC,expand=True)
img.paste(st,(int(715*K),int(520*K)),st)
d=ImageDraw.Draw(img)
# sub
sf=f("Medium",40); y=880
for l in wrap("Telegram-канал, где люди продают и покупают одежду по сниженным ценам.",sf*0+40 if False else f("Medium",40),900) if False else wrap("Telegram-канал, где люди продают и покупают одежду по сниженным ценам.",f("Medium",40),900):
    T(80,y,l,f("Medium",40),GR); y+=58
# cards
def card(x,y,w,h,fill,tag,title,desc,fg,sub,arrow_bg,arrow_fg,outline=None):
    d.rounded_rectangle([x*K,y*K,(x+w)*K,(y+h)*K],radius=44*K,fill=fill,outline=outline,width=3*K if outline else 0)
    T(x+36,y+34,tag,f("Bold",26),sub)
    ty=y+84
    for l in wrap(title,f("ExtraBold",50),w-72):
        T(x+36,ty,l,f("ExtraBold",50),fg); ty+=58
    dy=ty+14
    for l in wrap(desc,f("Medium",29),w-72):
        T(x+36,dy,l,f("Medium",29),sub); dy+=40
    # arrow circle
    cx,cy,r=x+w-36-44,y+h-36-44,44
    d.ellipse([(cx-r)*K,(cy-r)*K,(cx+r)*K,(cy+r)*K],fill=arrow_bg)
    a=[(cx-16,cy+16),(cx+16,cy-16)]
    d.line([(p[0]*K,p[1]*K) for p in a],fill=arrow_fg,width=7*K)
    d.line([((cx-2)*K,(cy-16)*K),((cx+16)*K,(cy-16)*K),((cx+16)*K,(cy+2)*K)],fill=arrow_fg,width=7*K,joint="curve")
cy0=1070; ch=420
card(80,cy0,445,ch,LIME,"01 · ПРОДАВАЙ","Свои вещи — в деньги","Выложи фото, назови цену и найди покупателя.",INK,(40,50,10),INK,LIME)
card(555,cy0,445,ch,CARD,"02 · ПОКУПАЙ","Находи вещи дешевле","Следи за новыми лотами от людей по сниженным ценам.",WH,GR,LIME,INK,outline=(60,60,66))
# button
by=1560
d.rounded_rectangle([80*K,by*K,1000*K,(by+170)*K],radius=85*K,fill=LIME)
bf=f("Black",56); label="ПЕРЕЙТИ В КАНАЛ"
lw=tw(label,bf); total=96+lw+70; x0=540-total/2
cx,cy=x0+38,by+85
pts=[(-38,-4),(38,-36),(17,36),(-2,13),(-13,28),(-15,6)]
d.polygon([((cx+px)*K,(cy+py)*K) for px,py in pts],fill=INK)
d.polygon([((cx+px)*K,(cy+py)*K) for px,py in [(-15,6),(32,-28),(-2,13)]],fill=(95,120,20))
T(x0+96,by+85-38,label,bf,INK)
ax=x0+96+lw+30
d.line([(ax*K,(by+85)*K),((ax+40)*K,(by+85)*K)],fill=INK,width=8*K)
d.line([((ax+22)*K,(by+65)*K),((ax+42)*K,(by+85)*K),((ax+22)*K,(by+105)*K)],fill=INK,width=8*K,joint="curve")
cf=f("SemiBold",31); c="Подписка бесплатная  ·  заходи и смотри"
T(540-tw(c,cf)/2,by+200,c,cf,GR)
img.save("landing.png")
