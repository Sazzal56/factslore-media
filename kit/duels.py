"""Split-screen races. Every number is computed here, never typed from memory. New batches: append, keep old ones (no repeats)."""
import math,random,skia
from duel import *
NOTE='General information, not financial advice. Made with AI.'
DUELS=[]
def fv(pm,r,months):m=r/12;return pm*((1+m)**months-1)/m if months>0 else 0
def payoff(b,r,pay):
    """balance after each month, and the total paid"""
    out=[b];paid=0
    while b>0:
        b=b*(1+r/12);p=min(pay,b);b-=p;paid+=p;out.append(b)
        assert len(out)<2000
    return out,paid
def who(c,x,s,y=392):pill(c,s,x,y,50,'0d1420','ffffff',maxw=500)
TOP,BOT,LEFT,RIGHT=(0,330,W,954),(0,966,W,1590),(0,330,534,H),(546,330,W,H)
def dim(c,x0,y0,x1,y1,u,a=.42):c.drawRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),P('0d1420',a*ease(u)))
def since(vals,t,fn,dt=1/60):
    """seconds since fn(t) last changed value (for badge pops)"""
    v=fn(t);k=0
    while k<30 and t-k*dt>0 and fn(t-k*dt)==v:k+=1
    return k*dt
# ---------- 1. ten dollars a day ----------
Y1=[(1.1,0),(4.4,1),(8.4,5),(12.6,10)];TEN=[10*365*y for y in(1,5,10)];assert TEN==[3650,18250,36500]
_r=random.Random(7);CUPS=[]
for row in range(9):
    for k in range(6):CUPS.append((52+k*87+(20 if row%2 else 0)+_r.uniform(-9,9),1562-row*66+_r.uniform(-5,5),_r.uniform(-16,16)))
def d1(c,t):
    cols(c);y=interp(t,Y1);f=y/10;end=t>12.9;hp=560*f
    lab=lambda q:'DAY 1' if q<1.15 else f'YEAR {max(1,math.ceil(interp(q,Y1)-1e-6))}'
    if end:rays(c,810,800,900,t,(546,330,W,1560))
    man(c,270,1560-max(0,hp-300),1.0,'buck','sad' if end else 'smug' if f<.35 else 'worry',R=(58,-214) if f<.5 else (150,-330),L=None if f<.5 else (-150,-330),t=t)
    if f<.5:cup(c,270+66,1560-max(0,hp-300)-196,.62)
    for i,(x,yy,ro) in enumerate(CUPS):
        fi=(i+.4)/len(CUPS);u=(f*1.03-fi)/.02
        if u>0:cup(c,x,yy-(1-ease(u))*420,.92,ro)
    n=min(114,int(23*f*5+1e-6))
    for i in range(n+1):
        row,k=divmod(i,5);fi=i/(23*5);u=cl((f*1.03-fi)/.012)
        if u>0:slab(c,810-196+k*98,1560-row*24.4-(1-ease(u))*420,94,24.4)
    man(c,810,1560-24.4*(n/5),1.0,'penny','happy' if end or f>.3 else 'ok',L=(-140,-370) if end else None,R=(140,-370) if end else (86,-240),t=t)
    if not end and f<.3:coin(c,810+92,1560-24.4*(n/5)-262,30)
    who(c,270,'BUCK SPENDS IT');who(c,810,'PENNY SAVES IT')
    tx(c,'-'+money(3650*y) if y>.02 else '-$10',270,512,88,'ff8d7a',maxw=470);tx(c,'+'+money(3650*y) if y>.02 else '+$10',810,512,88,'8df0b0',maxw=470)
    if end:dim(c,0,330,534,H,seg(t,12.9,13.4));confetti(c,RIGHT,t-12.9)
    badge(c,lab(t),540,612,since(None,t,lab),58)
DUELS.append(dict(slug='same-ten-dollars-a-day',title=['SAME $10 A DAY','DIFFERENT HABIT'],end=['10 YEARS LATER',money(TEN[2])+' APART'],T=16.4,tend=12.9,draw=d1,
 sfx=[(.05,'pop')]+[(1.2+i*.31,'coin',.35+.3*i/36) for i in range(37)]+[(4.4,'whoosh',.5),(8.4,'whoosh',.5),(12.85,'win')],
 cap="$10 a day doesn't sound like much either way. Over 10 years it's 3,650 small decisions, and $36,500.\n\nWhat's your $10 a day, and is it worth it to you?\n\nNo interest added, just the $10s. "+NOTE+"\n\n#money #savings #moneyhabits"))
# ---------- 2. new car or jar ----------
M2=[(1.6,0),(5.2,12),(8.9,36),(12.6,60)];assert 600*60==36000
def car(c,x,y,s,body,old,t,who_,mood,wear=0.,roof=None):
    c.save();c.translate(x,y+3*math.sin(t*17)*(.5+old));c.scale(s,s);col=mix(body,'8a7f78',wear*.75);dk=mix(col,'000000',.28)
    if roof:roof()
    p=skia.Path()
    if old:p.moveTo(-150,-150);p.lineTo(-128,-262);p.lineTo(78,-262);p.lineTo(116,-150)
    else:p.moveTo(-190,-140);p.cubicTo(-150,-232,-96,-262,-10,-262);p.cubicTo(64,-262,100,-214,150,-142)
    p.close();c.drawPath(p,P(col));c.save();c.clipPath(p,True);c.drawPath(p,P('bfe6f2',.92));man(c,-6,58,.74,who_,mood,t=t);c.restore();c.drawPath(p,P(dk,1,13))
    if old:rr(c,-242,-158,240,-40,20,col);rr(c,-242,-92,240,-76,0,dk);rr(c,214,-140,244,-104,8,'fff0b0');rr(c,-246,-138,-224,-104,6,'d84a3a')
    else:
        q=skia.Path();q.moveTo(-262,-60);q.cubicTo(-268,-138,-216,-156,-150,-156);q.lineTo(140,-156);q.cubicTo(236,-150,268,-116,266,-56);q.lineTo(262,-40);q.lineTo(-258,-40);q.close();c.drawPath(q,P(col));rr(c,226,-128,262,-100,10,'fff0b0');rr(c,-264,-126,-236,-102,8,'d84a3a')
        if wear<.4:
            for k in range(2):g=(t*1.1+k*.5)%1;a=math.sin(g*math.pi);ln(c,[(-120+k*210-15*a,-176-30*k),(-120+k*210+15*a,-176-30*k)],'ffffff',6,a);ln(c,[(-120+k*210,-176-30*k-15*a),(-120+k*210,-176-30*k+15*a)],'ffffff',6,a)
    for wx in(-146,146):
        c.drawCircle(wx,-38,54,P('1b1d26'));c.drawCircle(wx,-38,26,P('c9ced8'));g=t*7
        for k in range(3):c.drawLine(wx,-38,wx+24*math.cos(g+k*2.09),-38+24*math.sin(g+k*2.09),P('6b7280',1,6))
    if wear>.35:
        for k in range(3):g=(t*.8+k/3)%1;c.drawCircle(-280-90*g,-60-70*g,14+30*g,P('b9b3bd',.5*(1-g)*wear))
    c.restore()
def road(c,y,t,tree,sp=420):
    r=random.Random(int(y))
    for i in range(7):
        x=(i*230+r.uniform(0,80)-t*sp*.35)%1500-200;h=r.uniform(90,170);rr(c,x-9,y-h,x+9,y,4,mix(tree,'000000',.35));c.drawCircle(x,y-h-20,58,P(tree))
    for i in range(6):x=(i*230-t*sp)%1380-150;rr(c,x,y+20,x+120,y+31,5,'ffffff',.5)
def d2(c,t):
    rows(c);m=interp(t,M2);f=m/60;end=t>12.9;lab=lambda q:'MONTH 1' if q<1.65 else f'YEAR {max(1,math.ceil(interp(q,M2)/12-1e-6))}'
    road(c,905,t,'7d4a72');road(c,1535,t,'1c8a7c')
    for k in range(4):
        g=(t*1.25+k/4)%1
        if 1.6<t<12.7:coin(c,143-200*g,820-190*g+260*g*g,24,1-g*.8)
    car(c,345,905,1.0,'e8384f',0,t,'buck','smug' if f<.45 else 'worry' if not end else 'sad',wear=f)
    def roof():jar(c,-24,-268,190,190,f)
    if end:rays(c,335,1250,900,t,BOT)
    car(c,345,1535,1.0,'e9c46a',1,t,'penny','ok' if f<.3 else 'happy',roof=roof)
    if 1.6<t<12.6:
        g=(t*1.7)%1;coin(c,321,1050+110*g,22,1-.3*g)
    who(c,820,'BUCK: NEW CAR',430);who(c,820,'PENNY: OLD CAR',1060)
    tx(c,'PAID',785,560,52,'ffd2c9');tx(c,money(600*m) if m>=1 else '$600',785,662,104,'ff8d7a',maxw=340)
    tx(c,'SAVED',785,1190,52,'c9f5da');tx(c,money(600*m) if m>=1 else '$600',785,1292,104,'8df0b0',maxw=340)
    if end:pill(c,'NOW A USED CAR',800,790,46,'ff8d7a','2a1220',sc=back(seg(t,13,13.4)));pill(c,'STILL HERS',785,1420,46,'8df0b0','07332c',sc=back(seg(t,13.3,13.7)))
    if end:dim(c,0,330,W,954,seg(t,13.2,13.8),.3);confetti(c,BOT,t-12.9)
    badge(c,lab(t),540,960,since(None,t,lab),62)
DUELS.append(dict(slug='new-car-or-jar',title=['SAME $600 A MONTH','NEW CAR OR JAR?'],end=['5 YEARS LATER','SHE KEPT $36,000'],T=18.1,tend=12.9,draw=d2,
 sfx=[(.05,'pop')]+[(1.7+i*.36,'coin',.3+.25*i/30) for i in range(30)]+[(5.2,'whoosh',.5),(8.9,'whoosh',.5),(12.85,'win')],
 vo=[(.25,'Same six hundred dollars a month. He gets the new car. She keeps her old one.'),(12.75,'Five years later, he owns a used car. She has thirty-six thousand dollars.')],
 cap="Same $600 a month for 5 years. His went out the door, hers went in the jar.\n\nTo be fair to Buck: his car is still worth something, and old cars need repairs. So the real gap is smaller than $36,000. It's still a big one.\n\nNew car or jar: which one are you?\n\nExample numbers, no interest added. "+NOTE+"\n\n#carpayment #savings #money"))
# ---------- 3. same debt, who gets free first ----------
BA,PA=payoff(3000,.22,60);BB,PB=payoff(3000,.22,120);assert 11<(len(BA)-1)/12<12;NA,NB=len(BA)-1,len(BB)-1;SAVED=120*(NA-NB)
TF=8.0;M3=[(1.4,0),(TF,NB),(13.8,NA)]
def rock(c,x,y,r,col,s):
    q=random.Random(5);p=skia.Path()
    for i in range(11):
        g=i*2*math.pi/11;k=r*(1+q.uniform(-.09,.07));a=(x+k*math.cos(g),y-r*.93+k*.95*math.sin(g));p.moveTo(*a) if i==0 else p.lineTo(*a)
    p.close();c.drawPath(p,P(col));c.drawPath(p,P(mix(col,'000000',.35),1,8));c.save();c.clipPath(p,True);c.drawCircle(x-r*.35,y-r*1.5,r*.5,P('ffffff',.12));c.restore()
    if r>44:tx(c,s,x,y-r*.78,r*.46,'ffffff',maxw=r*1.6)
def hammer(c,x,y,t):
    a=-58+82*abs(math.sin(t*5.2))**2.2;c.save();c.translate(x,y);c.rotate(a);rr(c,-8,-150,8,20,6,'a9713f');rr(c,-50,-186,50,-132,12,'aab4c2');c.restore()
def d3(c,t):
    rows(c);m=interp(t,M3);i=int(m);ba=BA[min(i,NA)];bb=BB[min(i,NB)];free=m>=NB-.01;tf=TF;end=t>13.9
    lab=lambda q:'MONTH 1' if q<1.45 else f'YEAR {max(1,math.ceil(interp(q,M3)/12-1e-6))}'
    ra=172*math.sqrt(ba/3000);rb=172*math.sqrt(bb/3000);sh=5*math.sin(t*60)*(abs(math.sin(t*5.2))>.93)
    if ra>3:rock(c,472+sh,905,ra,'7d6a86','DEBT')
    man(c,205,905,.98,'buck','ok' if m<20 else 'worry' if not end else 'sad',R=(104,-214),L=(-20,-180),t=t,grey=.0)
    if not end:hammer(c,205+118,905-214,t)
    if not free:
        rock(c,472+sh,1535,rb,'4d7d86','DEBT');man(c,205,1535,.98,'penny','ok',R=(104,-214),L=(-20,-180),t=t+.2);hammer(c,205+118,1535-214,t+.2)
    else:
        u=(t-tf)
        if end:rays(c,330,1290,900,t,BOT)
        jar(c,500,1535,230,260,120*max(0,m-NB)/SAVED);man(c,205,1535-60*abs(math.sin(u*6))*(u<1.6),.98,'penny','happy',L=(-130,-390) if u<1.6 or end else None,R=(130,-390) if u<1.6 or end else (110,-250),t=t)
        if u<2.2:pill(c,'DEBT FREE!',520,1160,70,'ffc933','0d1420',sc=back(seg(u,0,.4)));confetti(c,BOT,u)
        elif not end:g=(t*1.7)%1;coin(c,500,1080+170*g,24,1-.2*g)
    who(c,808,'PAYS $60 A MONTH',430);who(c,808,'PAYS $120 A MONTH' if not free else 'SAVES $120 A MONTH',1060)
    if not free:tx(c,'STILL OWES',805,1330,46,'c9f5da',maxw=300);tx(c,money(bb),805,1420,88,'8df0b0',maxw=310)
    if free:tx(c,'IN THE JAR',805,1330,46,'c9f5da',maxw=300);tx(c,money(120*max(0,m-NB)),805,1420,88,'8df0b0',maxw=310)
    tx(c,'STILL OWES' if not end else 'JUST FINISHED',805,700,46,'ffd2c9',maxw=300);tx(c,money(ba),805,790,88,'ff8d7a',maxw=310);tx(c,'22% INTEREST',805,846,36,'ffffff',a=.75,maxw=300)
    if end:dim(c,0,330,W,954,seg(t,14.1,14.6),.3)
    badge(c,lab(t),540,960,since(None,t,lab),62)
DUELS.append(dict(slug='same-debt-who-gets-free',title=['SAME $3,000 DEBT','WHO GETS FREE FIRST?'],end=['THE DAY HE FINISHED','SHE HAD '+money(SAVED)],T=19.3,tend=13.9,draw=d3,
 sfx=[(.05,'pop')]+[(1.5+k*.6042,'thud',.2) for k in range(20)]+[(TF-.05,'win',.8),(13.85,'win')]+[(9.6+k*.4,'coin',.4) for k in range(10)],
 vo=[(.25,'Same three thousand dollar card debt. He pays sixty a month. She pays a hundred and twenty.'),(13.75,'It took him over eleven years. By then, she had twelve thousand dollars saved.')],
 cap=f"$3,000 on a card at 22% interest. At $60 a month, nearly all of it goes to interest at first, so it takes {NA} months and {money(PA)} in total. At $120 a month it takes {NB} months and {money(PB)}.\n\nPenny then puts the same $120 a month in the jar until Buck is done.\n\nWorked out with no new spending and no fees. "+NOTE+"\n\n#debtfree #creditcard #money"))
# ---------- 4. same twenty dollars, 2000 and 2026 ----------
# US CPI-U all items, not seasonally adjusted: Nov 2000 174.1, Nov 2026 336.040 (US Bureau of Labor Statistics)
RISE=336.040/174.1;IT=[20,int(20/RISE)];assert round(RISE,2)==1.93 and IT[1]==10
FOOD='🍞 🥛 🥚 🍎 🧀 🍌 🥕 🍗 🥫 🍝 🍊 🥔 🧈 🍇 🥦 🍪 🍅 🥖 🍚 🍯'.split();EMO=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf')
def emo(c,e,x,y,s,rot=0,a=1.):
    f=skia.Font(EMO,s);w=f.measureText(e);c.save();c.translate(x,y);c.rotate(rot);c.drawString(e,-w/2,s*.35,f,skia.Paint(AntiAlias=True,Alphaf=a));c.restore()
def cart(c,x,y):
    ln(c,[(x-250,y-300),(x-205,y-300),(x-160,y-70),(x+150,y-70)],'dfe5ee',13);p=skia.Path();p.moveTo(x-196,y-262);p.lineTo(x+200,y-262);p.lineTo(x+160,y-104);p.lineTo(x-164,y-104);p.close();c.drawPath(p,P('ffffff',.2));c.drawPath(p,P('dfe5ee',1,10))
    for k in range(1,6):c.drawLine(x-196+k*66,y-262,x-164+k*54,y-104,P('dfe5ee',.75,5))
    c.drawLine(x-182,y-184,x+182,y-184,P('dfe5ee',.75,5))
    for w in(-120,120):c.drawCircle(x+w,y-28,27,P('1b1d26'));c.drawCircle(x+w,y-28,11,P('c9ced8'))
T4=[1.1+i*.44 for i in range(20)]
def d4(c,t):
    rows(c,top=TEAL,bot=PLUM);end=t>10.4
    for L,(fy,n,price,yr) in enumerate(((905,20,1.0,'2000'),(1535,10,RISE,'2026'))):
        cx=475;got=sum(1 for q in T4[:n] if t>=q+.28);out=L==1 and t>T4[10]
        if end and L==0:rays(c,475,fy-250,900,t,TOP)
        c.save();c.clipRect(skia.Rect.MakeLTRB(*(TOP if L==0 else BOT)))
        man(c,cx-330,fy,.94,'penny',('happy' if got>8 else 'ok') if L==0 else ('shock' if out and t<T4[10]+1.6 else 'sad' if out else 'ok'),R=(92,-296),t=t)
        for i in range(n):
            u=seg(t,T4[i],T4[i]+.28)
            if u>0:row,k=divmod(i,5);emo(c,FOOD[i],cx-134+k*68+(16 if row%2 else 0),fy-150-row*74-(1-ease(u))*230,80,(i*37)%25-12)
        cart(c,cx,fy)
        if L==1:
            for i in range(10,20):  # the ten she could buy in 2000 and he cannot
                u=(t-T4[i])/.7
                if 0<u<1:emo(c,FOOD[i],cx+30+u*330,fy-560+(-190*u+420*u*u)+40,80,u*260,1-u*.7)
        c.restore();leftm=20-price*got;who(c,815,yr,fy-475);tx(c,'LEFT TO SPEND',815,fy-330,38,'ffffff',a=.8,maxw=280);tx(c,f'${leftm:.2f}',815,fy-250,84,'8df0b0' if leftm>=price else 'ff8d7a',maxw=280);tx(c,f'{got} item'+'s'*(got!=1),815,fy-160,60,'ffffff')
        if out:pill(c,'OUT OF MONEY',430,fy-490,58,'ff5a4d',sc=back(seg(t,T4[10],T4[10]+.3)))
    if end:dim(c,0,966,W,1590,seg(t,10.6,11),.25);confetti(c,TOP,t-10.4)
DUELS.append(dict(slug='same-twenty-dollars',title=['SAME $20','2000 vs 2026'],end=['SAME $20.','HALF THE CART.'],T=13.6,tend=10.4,draw=d4,
 sfx=[(.05,'pop')]+[(q+.2,'pop',.5) for q in T4]+[(T4[10]+.05,'lose',.8),(10.35,'thud',.6)],
 cap="The $20 bill didn't change. What it buys did.\n\nIf each item cost $1 in 2000, it costs about $1.93 now, going by average US consumer prices from November 2000 to November 2026. Source: US Bureau of Labor Statistics, CPI-U. Some things rose more than that and some less.\n\nWhat's the price that shocks you most?\n\n"+NOTE+"\n\n#inflation #groceries #thenandnow"))
# ---------- 5. two trees ----------
A5=[(1.6,25),(5.4,35),(9.3,50),(13.0,65)];F1,F2=fv(200,.05,480),fv(200,.05,360);assert round(F1)==305204 and round(F2)==166452
def tree(c,x,y,v,t,seed):
    g=(v/F1)**.55;h=70+520*g;r=30+150*g;q=random.Random(seed)
    if v<=0:return
    p=skia.Path();p.moveTo(x-10-24*g,y);p.quadTo(x-6-6*g,y-h*.5,x-5-7*g,y-h);p.lineTo(x+5+7*g,y-h);p.quadTo(x+6+6*g,y-h*.5,x+10+24*g,y);p.close();c.drawPath(p,P('8a5a36'));s=4*math.sin(t*1.7)
    for dx,dy,k in((0,0,1.),(-.75,.25,.74),(.75,.22,.76),(-.4,-.5,.72),(.45,-.52,.7)):c.drawCircle(x+dx*r+s,y-h+dy*r,r*k,P('2f9e5b'))
    for dx,dy,k in((-.3,-.25,.5),(.4,-.1,.42)):c.drawCircle(x+dx*r+s,y-h+dy*r,r*k,P('4cc27a',.55))
    n=int(v/9000)
    for i in range(n):a=q.uniform(0,6.28);d=q.uniform(.1,1.15)*r;coin(c,x+d*math.cos(a)+s,y-h-r*.08+d*.72*math.sin(a),17)
def d5(c,t):
    cols(c);age=interp(t,A5);end=t>13.2;v1=fv(200,.05,(age-25)*12);v2=fv(200,.05,(age-35)*12);lab=lambda q:f'AGE {int(interp(q,A5)+1e-6)}'
    if end:rays(c,840,900,900,t,(546,330,W,1560))
    if v2>0:tree(c,330,1560,v2,t,4)
    else:c.drawOval(skia.Rect.MakeLTRB(290,1545,370,1575),P('5a3a28'))
    tree(c,870,1560,max(v1,1 if t>1 else 0),t+1,9);gr=seg(age,48,64)
    man(c,150,1560,.8,'buck','ok' if age<35 else 'ok' if not end else 'worry',t=t,grey=gr,R=None if age<35 else (100,-190));man(c,690,1560,.8,'penny','ok' if not end else 'happy',t=t,grey=gr,R=(100,-190) if not end else (130,-370),L=(-130,-370) if end else None)
    who(c,270,'BUCK STARTS AT 35');who(c,810,'PENNY STARTS AT 25');tx(c,money(v2),270,512,88,'ffd08a',maxw=470);tx(c,money(v1),810,512,88,'8df0b0',maxw=470);[tx(c,'IF IT GROWS 5% A YEAR',x,558,30,'ffffff',a=.8,maxw=400) for x in(262,818)]
    if age<35 and t>2.2:pill(c,'"LATER"',200,1130,50,'ffffff','2a1220',sc=back(seg(t,2.2,2.5)))
    if end:dim(c,0,330,534,H,seg(t,13.4,13.9),.3);confetti(c,RIGHT,t-13.2)
    badge(c,lab(t),540,622,1,60)
DUELS.append(dict(slug='ten-years-apart',title=['SAME $200 A MONTH','10 YEARS APART'],end=['STARTING LATE COST',money(F1-F2)],T=18.2,tend=13.2,draw=d5,
 sfx=[(.05,'pop')]+[(1.7+k*.4,'tick',.8) for k in range(28)]+[(5.4,'pop',.8),(5.4,'whoosh',.5),(9.3,'whoosh',.5),(13.15,'win')],
 vo=[(.25,'Same two hundred dollars a month. She starts at age twenty-five. He starts at age thirty-five.'),(13.05,'Ten years late cost him over a hundred and thirty-eight thousand dollars.')],
 cap="Penny put in $24,000 more than Buck. She ended up with $138,752 more. The rest is growth on top of growth.\n\nThis assumes a steady 5% a year, added monthly, until 65. Real returns go up and down and aren't guaranteed. Fees, tax and inflation aren't included. "+NOTE+"\n\n#compoundinterest #saving #money"))
assert 200*120==24000 and round(F1-F2)==138752
# ---------- 6. same bill, one was ready ----------
BC,PC=payoff(1000,.22,30);NC=len(BC)-1
def anvil(c,x,y,s=1.,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);p=skia.Path()
    for i,q in enumerate(((-150,-170),(170,-170),(170,-120),(84,-96),(58,-52),(100,-20),(100,0),(-100,0),(-100,-20),(-58,-52),(-84,-96),(-150,-126))):p.moveTo(*q) if i==0 else p.lineTo(*q)
    p.close();c.drawPath(p,P('4b5563'));c.drawPath(p,P('1f2937',1,7));tx(c,'CAR REPAIR',8,-128,34,'ffffff',maxw=250);tx(c,'$1,000',0,-66,44,'ffc933',maxw=130);c.restore()
def brolly(c,x,y,s,col='ffc933'):
    c.save();c.translate(x,y);c.scale(s,s);ln(c,[(0,0),(0,-250)],'e5e7eb',10);p=skia.Path();p.moveTo(-190,-190);p.cubicTo(-170,-340,170,-340,190,-190);p.quadTo(158,-226,126,-190);p.quadTo(95,-226,63,-190);p.quadTo(32,-226,0,-190);p.quadTo(-32,-226,-63,-190);p.quadTo(-95,-226,-126,-190);p.quadTo(-158,-226,-190,-190);p.close();c.drawPath(p,P(col));c.drawPath(p,P('b97a10',1,6));tx(c,'$1,000',0,-242,58,'0d1420');c.restore()
def d6(c,t):
    cols(c);mo=min(5,max(0,int((t-1.4)/.95)+1)) if t>=1.4 else 0;hit=7.6;end=t>12.6;lab=lambda q:'MONTH '+str(max(1,min(5,int((q-1.4)/.95)+1))) if q<6.4 else 'THEN...' if q<hit else 'THE BILL' if q<9.6 else 'AFTER'
    # Buck: parcels
    r=random.Random(2)
    for i in range(mo if t<hit else 5):
        u=back(seg(t,1.4+i*.95,1.7+i*.95));x=(90,190,430,140,470)[i];y=(1560,1560,1560,1452,1452)[i];w=104*u;kx=0 if t<hit else (x-270)*.35*ease(seg(t,hit,hit+.3))
        rr(c,x-w/2+kx,y-w,x+w/2+kx,y,8,('c98b52','b87842')[i%2]);rr(c,x-8+kx,y-w,x+8+kx,y,0,'f3d9a8',.8)
    ay=lambda st:-300+(st-0)*0
    fall=ease(seg(t,6.9,hit))**2;sq=1. if t<hit else max(.32,1-.68*seg(t,hit,hit+.08)) if t<10.2 else .32+.5*back(seg(t,10.2,10.6))
    c.save();c.translate(270,1560);c.scale(1+(1-sq)*.55,sq);man(c,0,0,1.,'buck','smug' if t<6.4 else 'shock' if t<9.8 else 'sad',R=(112,-250) if t<6.4 else (120,-420) if t<hit else None,L=(-120,-420) if 6.4<t<hit else None,t=t);c.restore()
    if 6.9<t<9.8:anvil(c,270,interp(t,[(6.9,200),(6.9001,200)])+(1560-470*sq-200)*fall if t<hit else 1560-470*sq+4*math.sin(t*50)*(t<hit+.3),1.1)
    # Penny: jar, then umbrella
    jf=mo/5 if t<hit else max(0,1-seg(t,hit,hit+.5));jar(c,980,1560,150,210,jf)
    if t<6 and mo and (t-1.4)%.95<.35:g=((t-1.4)%.95)/.35;coin(c,980,1130+190*g,26)
    if end:rays(c,770,1100,900,t,(546,330,W,1560))
    up=6.5<t<10.2;man(c,740,1560+(16*math.sin((t-hit)*26)*math.exp(-(t-hit)*6) if t>hit else 0),1.,'penny','happy' if t>hit+.6 else 'ok',R=(66,-330) if up else (130,-300) if t<6 else (130,-370) if end else None,L=(-130,-370) if end else None,t=t)
    if up:brolly(c,740+66,1560-330+8,1.12*back(seg(t,6.5,6.9)))
    if 6.9<t<9.4:
        if t<hit:anvil(c,790,200+(1560-330-330-200)*fall,1.1)
        else:u=t-hit;anvil(c,790+430*u,900-620*u+900*u*u,1.1,u*170)
    who(c,270,'BUCK BUYS STUFF' if t<9.7 else 'BUCK USES A CARD');who(c,810,'PENNY SAVES $200' if t<9.7 else 'PENNY PAYS CASH')
    if t<6.6:tx(c,'SAVED $0',270,500,70,'ff8d7a');tx(c,'SAVED '+money(200*mo),810,500,70,'8df0b0',maxw=480)
    elif t>9.7:
        tx(c,'$30 a month',270,500,66,'ff8d7a');tx(c,f'for {NC} months',270,576,66,'ff8d7a');tx(c,'22% INTEREST',270,630,38,'ffffff',a=.75);tx(c,'PAID. DONE.',810,500,70,'8df0b0',maxw=470)
    if hit<t<hit+.25:c.drawRect(skia.Rect.MakeLTRB(0,330,W,H),P('ffffff',.55*(1-(t-hit)/.25)))
    if end:dim(c,0,330,534,H,seg(t,12.8,13.3),.3);confetti(c,RIGHT,t-12.6)
    if t<9.7:badge(c,lab(t),540,612,since(None,t,lab),56)
DUELS.append(dict(slug='same-bill-one-was-ready',title=['SAME $1,000 BILL','ONE WAS READY'],end=['SHE PAID $1,000.',f'HE PAID {money(PC)}.'],T=16.2,tend=12.6,draw=d6,
 sfx=[(.05,'pop')]+[(1.4+i*.95,'coin',.8) for i in range(5)]+[(1.4+i*.95+.1,'pop',.5) for i in range(5)]+[(6.9,'whoosh',1.),(7.58,'thud',1.),(8.0,'lose',.6),(12.55,'win')],
 cap=f"Same surprise bill. Penny had five months of $200 in a jar, so it cost her $1,000. Buck put it on a card at 22% and paid $30 a month: {NC} months, {money(PC)} in total.\n\nWorked out with no fees and no new spending on the card. "+NOTE+"\n\n#emergencyfund #creditcard #money"))
for _e in DUELS:assert _e['cap'].count('General information, not financial advice.')==1 and 12<=_e['T']<=20
if __name__=='__main__':
    print('debt:',NA,money(PA),NB,money(PB),'saved',money(SAVED));print('bill:',NC,money(PC));print('cpi:',RISE)
    for e in DUELS:print(e['slug'],e['title'],e['end'],e['T'])
