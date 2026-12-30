"""Money in a Minute: split-screen races (format 2, from 31 Dec 2026). Two original characters, Penny and Buck, same money, different choices.
Episodes live in duels.py. usage: python3 duel.py still <slug>|all    python3 duel.py make <slug> [...]"""
import sys,os,math,random,subprocess,numpy as np,skia,cv2,soundfile as sf
from scipy.signal import butter,sosfilt
K=os.path.dirname(os.path.abspath(__file__));OUT=os.environ.get('MIM_OUT','/home/claude/mim');os.makedirs(OUT,exist_ok=True)
W,H,FPS,SR=1080,1920,30,44100
TFH=skia.Typeface.MakeFromFile(K+'/assets/head.ttf')
def C(h,a=1.):h=h.lstrip('#');return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(max(0,min(1,a))*255))
def P(c,a=1.,st=0):
    p=skia.Paint(AntiAlias=True,Color=C(c,a))
    if st:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(st);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
def mix(a,b,u):
    a,b=a.lstrip('#'),b.lstrip('#');return ''.join('%02x'%int(int(a[i:i+2],16)*(1-u)+int(b[i:i+2],16)*u) for i in(0,2,4))
def cl(u,a=0.,b=1.):return max(a,min(b,u))
def ease(u):u=cl(u);return u*u*(3-2*u)
def back(u):u=cl(u);return 1+2.7*(u-1)**3+1.7*(u-1)**2
def seg(t,a,b):return cl((t-a)/(b-a))
def interp(t,pts):
    if t<=pts[0][0]:return pts[0][1]
    for (a,x),(b,y) in zip(pts,pts[1:]):
        if t<=b:return x+(y-x)*ease((t-a)/(b-a))
    return pts[-1][1]
_F={}
def F(s):
    k=int(s*2)
    if k not in _F:_F[k]=skia.Font(TFH,s);_F[k].setSubpixel(True)
    return _F[k]
def tw(s,z):return F(z).measureText(s)
def tx(c,s,x,y,z,col='ffffff',al='c',out=None,ow=14,sc=1.,maxw=None,a=1.):
    if maxw and tw(s,z)>maxw:z*=maxw/tw(s,z)
    f=F(z);w=f.measureText(s);x0={'l':0,'c':-w/2,'r':-w}[al]
    c.save();c.translate(x,y);c.translate(0,-z*.36);c.scale(sc,sc);c.translate(0,z*.36)
    if out:c.drawString(s,x0,0,f,P(out,a,ow))
    c.drawString(s,x0,0,f,P(col,a));c.restore();return w
def rr(c,x0,y0,x1,y1,r,col,a=1.,st=0):c.drawRoundRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),r,r,P(col,a,st))
def pill(c,s,x,y,z,bg,fg='ffffff',sc=1.,px=30,maxw=None):
    if maxw and tw(s,z)+2*px>maxw:z*=(maxw-2*px)/tw(s,z)
    w=tw(s,z)/2+px;c.save();c.translate(x,y);c.scale(sc,sc);rr(c,-w,-z*.82,w,z*.62,z*.5,bg);tx(c,s,0,z*.24,z,fg);c.restore()
def ln(c,pts,col,w,a=1.):
    p=skia.Path();p.moveTo(*pts[0])
    for q in pts[1:]:p.lineTo(*q)
    c.drawPath(p,P(col,a,w))
# ---------- the two characters ----------
WHO={'penny':dict(skin='eebb93',shirt='17a68d',pants='26324f',hair='4a2a1c',name='PENNY'),'buck':dict(skin='c78a60',shirt='f0803a',pants='4a3558',hair='211a1c',name='BUCK')}
def man(c,x,y,s=1.,who='penny',mood='ok',L=None,R=None,lean=0.,t=0.,flip=1,grey=0.,walk=None):
    q=WHO[who];hair=mix(q['hair'],'cfd3da',grey);c.save();c.translate(x,y);c.rotate(lean);c.scale(s*flip,s);b=3*math.sin(t*3.1+(1.3 if who=='buck' else 0))
    for i,sx in enumerate((-29,29)):
        k=0 if walk is None else 34*math.sin(walk+i*math.pi);lf=0 if walk is None else 14*max(0,math.cos(walk+i*math.pi))
        ln(c,[(sx,-120),(sx+k*.6,-20-lf)],q['pants'],36);rr(c,sx+k*.6-24,-30-lf,sx+k*.6+34,2-lf,15,'f4f4f6')
    c.translate(0,b)
    def arm(sx,h):
        h=h or (sx*1.5,-136+b);e=((sx*1.02+h[0])/2+sx*.36,(-226+h[1])/2+16);p=skia.Path();p.moveTo(sx,-228);p.quadTo(*e,*h);c.drawPath(p,P(mix(q['shirt'],'000000',.16),1,33));c.drawCircle(h[0],h[1],20,P(q['skin']))
    front=[]
    for sx,h in((-54,L),(54,R)):
        if h and h[1]>-250 and abs(h[0])<62:front.append((sx,h))
        else:arm(sx,h)
    rr(c,-64,-268,64,-104,46,q['shirt'])
    if who=='penny':rr(c,-20,-268,20,-246,10,'ffffff',.85)
    else:rr(c,-64,-196,64,-172,0,'ffffff',.5)
    for sx,h in front:arm(sx,h)
    c.translate(0,-338)
    if who=='penny':c.drawCircle(0,-92,33,P(hair));c.drawCircle(0,-6,87,P(hair));rr(c,-86,-10,-52,66,18,hair);rr(c,52,-10,86,66,18,hair)
    c.drawCircle(-76,8,15,P(q['skin']));c.drawCircle(76,8,15,P(q['skin']));c.drawCircle(0,0,77,P(q['skin']))
    p=skia.Path()
    if who=='penny':p.moveTo(-79,-2);p.cubicTo(-78,-100,78,-100,79,-2);p.cubicTo(52,-34,16,-44,-8,-50);p.cubicTo(-30,-32,-60,-22,-79,-2)
    else:p.moveTo(-80,-8);p.cubicTo(-96,-70,-52,-104,-10,-94);p.cubicTo(18,-128,62,-112,70,-84);p.cubicTo(92,-66,86,-24,80,-8);p.cubicTo(70,-36,56,-46,30,-44);p.cubicTo(-6,-42,-50,-46,-62,-34);p.cubicTo(-72,-26,-76,-18,-80,-8)
    c.drawPath(p,P(hair))
    dk='22202c';bl=(t*.31+(.4 if who=='buck' else 0))%1>.965
    for sx in(-28,28):
        if mood=='shock':c.drawCircle(sx,0,19,P('ffffff'));c.drawCircle(sx,1,8,P(dk))
        elif mood in('happy','love') or bl:
            p=skia.Path();p.moveTo(sx-13,5);p.quadTo(sx,-13 if mood=='happy' else 8,sx+13,5);c.drawPath(p,P(dk,1,8))
        else:c.drawOval(skia.Rect.MakeLTRB(sx-9,-13,sx+9,13),P(dk));c.drawCircle(sx+3,-5,3.4,P('ffffff'))
        d={'sad':(-10,8),'worry':(-8,6),'smug':(5,-3),'shock':(-4,-6)}.get(mood,(0,0));k=1 if sx>0 else -1
        ln(c,[(sx-14*k,-31+d[0]),(sx+14*k,-31+d[1])],mix(hair,'000000',.2),7)
    p=skia.Path()
    if mood in('happy','love'):p.moveTo(-28,26);p.quadTo(0,34,28,26);p.quadTo(20,60,0,60);p.quadTo(-20,60,-28,26);c.drawPath(p,P('7c2230'));c.drawOval(skia.Rect.MakeLTRB(-13,46,13,60),P('ef7f86'))
    elif mood=='shock':c.drawOval(skia.Rect.MakeLTRB(-14,26,14,60),P('7c2230'))
    elif mood in('sad','worry'):p.moveTo(-22,48);p.quadTo(0,26 if mood=='sad' else 36,22,48);c.drawPath(p,P(dk,1,8))
    elif mood=='smug':p.moveTo(-16,38);p.quadTo(10,46,28,28);c.drawPath(p,P(dk,1,8))
    else:p.moveTo(-20,34);p.quadTo(0,48,20,34);c.drawPath(p,P(dk,1,8))
    if mood=='sad':
        for k in(0,1):u=(t*.8+k*.5)%1;c.drawOval(skia.Rect.MakeLTRB(-40+k*68,12+u*58,-28+k*68,30+u*58),P('6fc4f2',1-u*.6))
    if mood=='worry':c.drawOval(skia.Rect.MakeLTRB(60,-48,72,-28),P('6fc4f2',.9))
    c.restore()
# ---------- props ----------
def coin(c,x,y,r,a=1.):
    c.drawCircle(x,y,r,P('b97a10',a));c.drawCircle(x,y-r*.07,r*.93,P('ffc933',a));c.drawCircle(x,y-r*.07,r*.7,P('f0ac1c',a));tx(c,'$',x,y+r*.36,r*1.15,'fff3c4',a=a)
def slab(c,x,y,w,h):  # coin seen from the side
    rr(c,x-w/2,y-h,x+w/2,y,h*.45,'b97a10');rr(c,x-w/2,y-h,x+w/2,y-h*.22,h*.4,'ffc933')
    for i in range(1,6):c.drawLine(x-w/2+w*i/6,y-h*.8,x-w/2+w*i/6,y-h*.3,P('d9951a',1,3))
def bill(c,x,y,w,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);h=w*.46;rr(c,-w/2,-h/2,w/2,h/2,7,'2f8f52');rr(c,-w/2+6,-h/2+6,w/2-6,h/2-6,4,'8fd6a2',1,3);c.drawCircle(0,0,h*.27,P('8fd6a2'));tx(c,'$',0,h*.17,h*.44,'2f8f52');c.restore()
def cup(c,x,y,s=1.,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);p=skia.Path();p.moveTo(-36,-96);p.lineTo(36,-96);p.lineTo(27,0);p.lineTo(-27,0);p.close();c.drawPath(p,P('fbf6ee'));c.drawPath(p,P('c9bba6',1,3))
    p=skia.Path();p.moveTo(-34,-72);p.lineTo(34,-72);p.lineTo(30,-30);p.lineTo(-30,-30);p.close();c.drawPath(p,P('a4683a'));c.drawCircle(0,-51,12,P('fbf6ee',.85));rr(c,-41,-108,41,-93,6,'4b3a33');rr(c,-32,-118,32,-104,6,'4b3a33');c.restore()
def jar(c,x,y,w,h,f,lab=None):
    c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-w/2,y-h,x+w/2,y),26,26),True);c.drawRect(skia.Rect.MakeLTRB(x-w/2,y-h,x+w/2,y),P('ffffff',.16));top=y-h*.9*cl(f)
    if f>.004:
        r=w/9;j=0;yy=y-r*.7
        while yy>top-r:
            for i in range(-1,6):
                if yy>top+r*.2:coin(c,x-w/2+r*(1+i*2)+(r if j%2 else 0),yy,r*1.04)
            yy-=r*1.45;j+=1
    c.restore();rr(c,x-w/2,y-h,x+w/2,y,26,'ffffff',.85,7);rr(c,x-w/2+8,y-h-24,x+w/2-8,y-h+6,9,'9fb4c4');c.drawLine(x-w/2+22,y-h+40,x-w/2+22,y-40,P('ffffff',.55,8))
    if lab:rr(c,x-w*.36,y-h*.62,x+w*.36,y-h*.36,8,'fff7e0');tx(c,lab,x,y-h*.44,h*.15,'26324f',maxw=w*.64)
def rays(c,x,y,r,t,box,col='ffe27a',a=.2):
    c.save();c.clipRect(skia.Rect.MakeLTRB(*box))
    for i in range(12):
        g=i*math.pi/6+t*.35;p=skia.Path();p.moveTo(x,y);p.lineTo(x+r*math.cos(g),y+r*math.sin(g));p.lineTo(x+r*math.cos(g+.24),y+r*math.sin(g+.24));p.close();c.drawPath(p,P(col,a))
    c.restore()
def confetti(c,box,t,seed=3):
    r=random.Random(seed);x0,y0,x1,y1=box
    c.save();c.clipRect(skia.Rect.MakeLTRB(*box))
    for i in range(46):
        x=r.uniform(x0,x1);v=r.uniform(330,620);d=r.uniform(0,.9);y=y0-40+v*(t-d)
        if t>d and y<y1:c.save();c.translate(x+22*math.sin(t*3+i),y);c.rotate(t*200*r.uniform(.5,1.5)+i*30);c.drawRect(skia.Rect.MakeXYWH(-9,-6,18,12),P(r.choice(['ffc933','17a68d','f0803a','ff6b81','ffffff'])));c.restore()
    c.restore()
def panel(c,x0,y0,x1,y1,a,b,floor=None,fc=None):
    s=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[C(a),C(b)]);c.drawRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),skia.Paint(Shader=s))
    if floor:c.drawRect(skia.Rect.MakeLTRB(x0,floor,x1,y1),P(fc));c.drawRect(skia.Rect.MakeLTRB(x0,floor,x1,floor+8),P('ffffff',.16))
TEAL=('0f6f6b','0a4a50','083a40');PLUM=('6a3b63','452a4f','36203f')
def cols(c):panel(c,0,330,540,H,PLUM[0],PLUM[1],1560,PLUM[2]);panel(c,540,330,W,H,TEAL[0],TEAL[1],1560,TEAL[2]);c.drawRect(skia.Rect.MakeLTRB(534,330,546,H),P('0d1420'))
def rows(c,f1=905,f2=1535,top=PLUM,bot=TEAL):
    panel(c,0,330,W,960,top[0],top[1],f1,top[2]);panel(c,0,960,W,1590,bot[0],bot[1],f2,bot[2]);c.drawRect(skia.Rect.MakeLTRB(0,954,W,966),P('0d1420'));c.drawRect(skia.Rect.MakeLTRB(0,1590,W,H),P('0d1420'));tx(c,'MONEY IN A MINUTE',540,1668,44,'ffffff',a=.35)
def head(c,ep,t):
    c.drawRect(skia.Rect.MakeLTRB(0,-90,W,330),P('0d1420'));e=ep['tend'];L=ep['title'] if t<e else ep['end'];s=1 if t<e else .6+.4*back((t-e)/.4)
    tx(c,L[0],540,158,112,'ffffff',sc=s,maxw=990);tx(c,L[1],540,278,112,'ffc933',sc=s,maxw=990)
def badge(c,s,x,y,since,z=72,bg='ffffff',fg='0d1420'):pill(c,s,x,y,z,bg,fg,sc=1+.28*(1-ease(since/.35)) if since<.35 else 1)
def money(v):return '$'+format(int(round(v)),',')
# ---------- sound: everything is synthesised here ----------
def _env(n,a,d):u=np.arange(n)/SR;return np.minimum(1,u/a)*np.exp(-u/d)
def fx(kind,seed=0):
    r=np.random.default_rng(seed)
    if kind=='coin':n=int(.32*SR);u=np.arange(n)/SR;k=1+.03*r.integers(-2,3);return .32*(np.sin(2*np.pi*1568*k*u)*_env(n,.002,.05)+np.sin(2*np.pi*2093*k*np.maximum(0,u-.05))*(u>.05)*_env(n,.002,.11))
    if kind=='pop':n=int(.14*SR);u=np.arange(n)/SR;return .5*np.sin(2*np.pi*(300*u+900*u*u))*_env(n,.002,.04)
    if kind=='tick':n=int(.05*SR);return .22*r.normal(size=n)*_env(n,.001,.008)
    if kind=='whoosh':n=int(.42*SR);u=np.arange(n)/SR;return .5*sosfilt(butter(2,[500,3200],'band',fs=SR,output='sos'),r.normal(size=n))*np.sin(np.pi*u/u[-1])**2
    if kind=='thud':n=int(.6*SR);u=np.arange(n)/SR;return .95*np.sin(2*np.pi*(95*u-38*u*u))*_env(n,.002,.16)+.35*sosfilt(butter(2,900,'low',fs=SR,output='sos'),r.normal(size=n))*_env(n,.001,.07)
    if kind=='win':
        n=int(1.6*SR);o=np.zeros(n)
        for i,m in enumerate((72,76,79,84)):k=int(i*.085*SR);u=np.arange(n-k)/SR;f=440*2**((m-69)/12);o[k:]+=.24*(np.sin(2*np.pi*f*u)+.35*np.sin(4*np.pi*f*u))*np.exp(-u/.42)*np.minimum(1,u/.004)
        return o
    if kind=='lose':
        n=int(1.2*SR);o=np.zeros(n)
        for i,m in enumerate((58,57,56,53)):k=int(i*.2*SR);u=np.arange(n-k)/SR;f=440*2**((m-69)/12)*(1+.004*np.sin(2*np.pi*6*u));o[k:]+=.26*np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-u/.2)*np.minimum(1,u/.01)
        return sosfilt(butter(2,1400,'low',fs=SR,output='sos'),o)
    raise KeyError(kind)
PROG=[[(57,60,64),(53,57,60),(48,55,64),(55,59,62)],[(50,57,65),(46,53,62),(53,57,60),(48,55,64)],[(52,59,67),(48,55,64),(55,59,62),(50,57,66)]]
def beat(T,tend,seed):
    n=int(T*SR);o=np.zeros(n+SR*2);r=np.random.default_rng(seed);bpm=(104,112,108)[seed%3];b=60/bpm;pr=PROG[seed%3];hz=lambda m:440*2**((m-69)/12)
    def add(t,y,v):k=int(t*SR);m=min(len(y),len(o)-k);o[k:k+m]+=y[:m]*v
    kn=int(.24*SR);u=np.arange(kn)/SR;kick=np.sin(2*np.pi*(48*u+9*(1-np.exp(-u*32))))*np.exp(-u/.085)
    hn=int(.05*SR);hat=sosfilt(butter(2,7000,'high',fs=SR,output='sos'),r.normal(size=hn))*np.exp(-np.arange(hn)/SR/.012)
    cn=int(.16*SR);clap=sosfilt(butter(2,[900,3800],'band',fs=SR,output='sos'),r.normal(size=cn))*np.exp(-np.arange(cn)/SR/.05)
    def pluck(m,d,br):k=int(d*SR);u=np.arange(k)/SR;f=hz(m);return sum(np.sin(2*np.pi*f*h*u)*a*np.exp(-u*(3.2+h*br)) for h,a in((1,1),(2,.5),(3,.28),(4,.14)))*np.minimum(1,u/.004)
    i=0
    while i*b/2<T:
        t=i*b/2;bar=int(i//8);ch=pr[bar%4];lv=cl(t/tend)
        add(t,pluck(ch[[0,2,1,2,0,2,1,2][i%8]]+12,.5,2.2),.13+.05*lv)
        if i%2==0:add(t,pluck(ch[0]-12,.42,1.2),.3)
        if t>b*2 and i%2==0:add(t,kick,.55)
        if t>b*2 and i%4==2:add(t,clap,.28)
        if t>b*4:add(t,hat,.12+.1*lv)
        i+=1
    o=o[:n];return o/np.abs(o).max()
def sound(ep,T,out):
    n=int(T*SR);sd=sum(map(ord,ep['slug']));m=beat(T,ep['tend'],sd);x=np.zeros(n+SR*3);v=np.zeros(n+SR*8);g=np.ones(n)
    for i,(t,k,*vol) in enumerate(ep['sfx']):y=fx(k,i);j=int(t*SR);x[j:j+len(y)]+=y*(vol[0] if vol else 1)
    if ep.get('vo'):
        from engine import tts
        for i,(t,say) in enumerate(ep['vo']):
            f=f"{OUT}/{ep['slug']}_{i}.wav";tts(say,f);y,_=sf.read(f);j=int(t*SR);v[j:j+len(y)]+=y;g[max(0,j-3000):j+len(y)]=.42
            assert t+len(y)/SR<T-.4,f"{ep['slug']}: line {i} runs past the end, make T longer"
            assert i==0 or t>=end,f"{ep['slug']}: line {i} starts before the last one ends"
            end=t+len(y)/SR+.1
            print(f'  line {i}: {t:.2f} to {t+len(y)/SR:.2f}  {say}')
        q=int(.2*SR);w=np.hanning(q);g=np.convolve(np.pad(g,q,mode='edge'),w/w.sum(),'same')[q:-q]
    fo=np.clip((T-np.arange(n)/SR)/.35,0,1);o=m*.2*g*fo+x[:n]*.42*(.55+.45*g)+v[:n]*1.25;sf.write(out,np.stack([o,o],1)/max(1,np.abs(o).max()/.95),SR)
def frame(S,ep,t):
    c=S.getCanvas();c.resetMatrix();c.clear(C('0d1420'));c.translate(0,84);c.save();ep['draw'](c,t);c.restore();head(c,ep,t);return np.ascontiguousarray(S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3])
def make(ep):
    T=ep['T'];S=skia.Surface(W,H);wav=f"{OUT}/{ep['slug']}.wav";sound(ep,T,wav);o=f"{OUT}/{ep['slug']}.mp4"
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','1','-af','loudnorm=I=-14:TP=-1.5','-ar','44100','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',o+'.tmp.mp4'],stdin=subprocess.PIPE)
    for f in range(int(T*FPS)):p.stdin.write(frame(S,ep,f/FPS).tobytes())
    p.stdin.close()
    if p.wait():raise SystemExit('ffmpeg failed '+ep['slug'])
    os.replace(o+'.tmp.mp4',o);print(ep['slug'],round(T,1),'s',flush=True)
def strip(ep,n=8,h=560):
    S=skia.Surface(W,H);return np.hstack([cv2.resize(frame(S,ep,ep['T']*(i/(n-1))*.995),(h*W//H,h),interpolation=cv2.INTER_AREA) for i in range(n)])[...,::-1]
if __name__=='__main__':
    from duels import DUELS
    want=sys.argv[2:];E=[e for e in DUELS if want==['all'] or e['slug'] in want]
    if sys.argv[1]=='still':cv2.imwrite(OUT+'/duels.jpg',np.vstack([strip(e) for e in E]),[cv2.IMWRITE_JPEG_QUALITY,88])
    else:
        for e in E:make(e)
