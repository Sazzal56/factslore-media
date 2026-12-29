"""Money in a Minute: paper-ledger reels. One episode = one dict (see episodes.py).
usage: python3 engine.py still <slug>|all    python3 engine.py make <slug> [...]"""
import sys,os,math,random,subprocess,json,numpy as np,skia,cv2,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly
K=os.path.dirname(os.path.abspath(__file__));A=K+'/assets/';OUT=os.environ.get('MIM_OUT','/home/claude/mim');os.makedirs(OUT,exist_ok=True)
W,H,FPS,SR=1080,1920,30,44100
TF={k:skia.Typeface.MakeFromFile(A+k+'.ttf') for k in('title','label','value')}
EM=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf')
def C(h,a=1.):h=h.lstrip('#');return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:],16),int(a*255))
def P(c,a=1.,st=0,bl=0):
    p=skia.Paint(AntiAlias=True,Color=C(c,a))
    if st:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(st);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if bl:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl))
    return p
INK,RED='1d2b45','cf1f2b'
SKIN={'ledger':('f6efdb','9fb9cf','d98a86'),'legal':('fbeb9f','8fb0c9','d9807c'),'graph':('f3f5f2','a9c7c9',None),'kraft':('dcc3a0','b99c77',None)}
def F(k,s):f=skia.Font(TF[k],s);f.setSubpixel(True);return f
def paper(skin,seed):
    bg,ln,mg=SKIN[skin];s=skia.Surface(W,H);c=s.getCanvas();c.clear(C(bg))
    if skin=='graph':
        for i in range(0,W,54):c.drawLine(i,0,i,H,P(ln,.38,2))
        for i in range(0,H,54):c.drawLine(0,i,W,i,P(ln,.38,2))
    elif skin!='kraft':
        for y in range(96,H,96):c.drawLine(0,y,W,y,P(ln,.55,2.5))
        for x in(76,86):c.drawLine(x,0,x,H,P(mg,.65,2.5))
    a=s.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype('f4');r=np.random.default_rng(seed)
    n=cv2.resize(r.normal(size=(H//9,W//9)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)*2.2+r.normal(size=(H,W)).astype('f4')*(4.5 if skin=='kraft' else 2.6)+cv2.resize(r.normal(size=(9,5)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)*4
    y,x=np.mgrid[0:H,0:W].astype('f4');v=1.02-.16*(((x-420)/900)**2+((y-760)/1350)**2)
    return np.clip((a+n[...,None])*np.clip(v,.7,1.03)[...,None],0,255).astype('u1')
def img(a):
    if a.shape[2]==3:a=np.dstack([a,np.full(a.shape[:2],255,'u1')])
    return skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kRGBA_8888_ColorType,copy=True)
_h=cv2.cvtColor(cv2.imread(A+'hand.png',-1),cv2.COLOR_BGRA2RGBA);HS=.86;TIP=(227,336)
HAND=img(_h);_s=np.zeros_like(_h);_s[...,3]=(cv2.GaussianBlur(cv2.resize(_h[...,3],None,fx=.125,fy=.125),(0,0),4)*.42).astype('u1') if 0 else cv2.resize(cv2.GaussianBlur(cv2.resize(_h[...,3],None,fx=.125,fy=.125),(0,0),3.2),(_h.shape[1],_h.shape[0]))*.4
SHAD=img(_s)
# ---------- elements ----------
class El:
    """text: x is left / centre / right depending on al"""
    def __init__(s,t,x,y,size,font='label',col=INK,al='l',maxw=None):
        s.f=F(font,size);w=s.f.measureText(t)
        if maxw and w>maxw:size*=maxw/w;s.f=F(font,size);w=s.f.measureText(t)
        s.t,s.size,s.col,s.w=t,size,col,w;s.x={'l':x,'c':x-w/2,'r':x-w}[al];s.y=y
        s.box=(s.x,y-size*.74,s.x+w,y+size*.12)
    def draw(s,c,p=1):
        if p<=0:return
        if p<1:c.save();c.clipRect(skia.Rect.MakeLTRB(s.x-20,s.y-s.size*1.2,s.x+s.w*p+2,s.y+s.size*.6))
        c.drawString(s.t,s.x,s.y,s.f,P(s.col))
        if p<1:c.restore()
    def tip(s,p):
        n=max(2,len(s.t));return(s.x+s.w*p,s.y-s.size*(.3+.3*math.sin(p*n*math.pi*1.7)))
class Path:
    def __init__(s,pts,st=9,col=RED,a=.92,hard=False):
        s.p=skia.Path();s.p.moveTo(*pts[0])
        for i in range(1,len(pts)-1):
            if hard:s.p.lineTo(*pts[i]);continue
            m=((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2);s.p.quadTo(*pts[i],*m)
        s.p.lineTo(*pts[-1]);s.m=skia.PathMeasure(s.p,False);s.L=s.m.getLength();s.st,s.col,s.a=st,col,a
    def draw(s,c,p=1):
        if p<=0:return
        q=s.p
        if p<1:q=skia.Path();s.m.getSegment(0,s.L*p,q,True)
        c.drawPath(q,P(s.col,s.a,s.st))
    def tip(s,p):r=s.m.getPosTan(s.L*min(p,.999));r=r[0] if isinstance(r,(tuple,list)) else r;return(r.x(),r.y())
def circle(b,r,pad=26):
    x0,y0,x1,y1=b;cx,cy=(x0+x1)/2,(y0+y1)/2;rx,ry=(x1-x0)/2+pad*1.5,(y1-y0)/2+pad;o=[]
    for i in range(40):
        t=-2.3+i/39*(2*math.pi+.55);k=1+.05*math.sin(t*2+r)+i*.0012;o.append((cx+rx*k*math.cos(t),cy+ry*k*math.sin(t)))
    return Path(o)
def under(b,r,dy=16,st=9):
    x0,_,x1,y1=b;return Path([(x0-8+(x1-x0+16)*i/8,y1+dy+3.5*math.sin(i*1.3+r)-i*.6) for i in range(9)],st)
def cross(x,y,s=34):return Path([(x-s,y-s),(x,y),(x+s,y+s),(x+s*1.05,y+s*.6),(x+s,y-s),(x,y),(x-s,y+s)],11)
def tick(x,y,s=36):return Path([(x-s,y-s*.1),(x-s*.4,y+s*.6),(x-s*.25,y+s*.7),(x+s,y-s)],12)
def strike(b,r):x0,y0,x1,y1=b;return Path([(x0-14,(y0+y1)/2+8),((x0+x1)/2,(y0+y1)/2-3),(x1+14,(y0+y1)/2-9)],10)
def barp(x,y,w,h):
    n=max(3,int(h/15));return Path([(x-w/2+(w if i%2 else 0),y-h*i/n) for i in range(n+1)],15,a=.85,hard=True)
# ---------- layouts: return (static draw list, dict of drawable things by name) ----------
def emoji(c,e,x,y,s):
    e=e.replace('\ufe0f','')
    f=skia.Font(EM,s);w=f.measureText(e);c.drawString(e,x-w/2,y+s*.35,f,skia.Paint(AntiAlias=True))
def layout(ep,rnd):
    st=[];N={};L=130 if ep['skin'] in('ledger','legal') else 96;Rr=960
    y=330;T=[]
    for ln in ep['title']:
        e=El(ln,L,y,118,'title',maxw=Rr-L-(150 if ep.get('icon') and ln==ep['title'][0] else 0));T.append(e);st.append(e);y+=122
    if ep.get('icon'):st.append(lambda c:emoji(c,ep['icon'],890,290,128))
    b=T[-1].box;N['title']=under(b,rnd.random()*6,18,11)
    if ep.get('sub'):e=El(ep['sub'],L,y-18,58,'label','53617a',maxw=Rr-L);st.append(e);N['sub']=under(e.box,1,12,7);y+=76
    top=y+20;bot=1430
    if ep['kind']=='table':
        n=len(ep['rows']);h=min(170,(bot-top-(150 if ep.get('end') else 0))/n);
        for i,(l,v) in enumerate(ep['rows']):
            yy=top+h*(i+.72);e=El(l,L,yy,78,'label',maxw=520);st.append(e);w=El(v,Rr,yy,86,'value',RED,'r',maxw=400);N[f'v{i}']=w;N[f'c{i}']=circle(w.box,i);N[f'u{i}']=under(e.box,i);N[f'x{i}']=strike(e.box,i);N[f's{i}']=under(w.box,i,12)
            st.append((lambda yl:lambda c:c.drawLine(L,yl,Rr,yl,P(INK,.16,2.5)))(yy+h*.27))
        ye=top+h*n+105
    elif ep['kind']=='bars':
        n=len(ep['bars']);cw=(Rr-L)/n;base=1300;mx=max(b[2] for b in ep['bars']);hh=base-top-150
        st.append(lambda c:c.drawLine(L-10,base+8,Rr+10,base+8,P(INK,.8,6)))
        for i,(l,v,q) in enumerate(ep['bars']):
            cx=L+cw*(i+.5);e=El(l,cx,base+80,58,'label',al='c',maxw=cw-14);st.append(e);bh=hh*q/mx;N[f'b{i}']=barp(cx,base,cw*.6,bh);w=El(v,cx,base-bh-34,74,'value',RED,'c',maxw=cw+6);N[f'v{i}']=w;N[f'c{i}']=circle(w.box,i,20)
        ye=base+215
    elif ep['kind']=='choice':
        n=len(ep['opts']);g=24;h=min(ep.get('optmax',230),(bot-top-(120 if ep.get('end') else 0)-g*(n-1))/n)
        for i,(e0,l,d,v) in enumerate(ep['opts']):
            y0=top+i*(h+g);r=skia.Rect.MakeLTRB(L-14,y0,Rr+10,y0+h)
            st.append((lambda r:lambda c:(c.drawRoundRect(r,22,22,P('ffffff',.45)),c.drawRoundRect(r,22,22,P(INK,.75,4.5))))(r))
            st.append((lambda e0,yy:lambda c:emoji(c,e0,L+62,yy,88))(e0,y0+h/2))
            mw=330;a=El(l,L+128,y0+h*.47,70,'label',maxw=mw);st.append(a);st.append(El(d,L+128,y0+h*.8,48,'label','53617a',maxw=mw))
            w=El(v,Rr-24,y0+h*.62,80,'value',RED,'r',maxw=330);N[f'v{i}']=w;N[f'c{i}']=circle(w.box,i,20);N[f'u{i}']=under(a.box,i,10,8);N[f'x{i}']=strike(a.box,i)
            N[f't{i}']=tick(L+62,y0+h/2);N[f'n{i}']=cross(L+62,y0+h/2)
        ye=top+n*(h+g)+80
    elif ep['kind']=='grid':  # 100 one-dollar squares; the pen crosses off the first ep['lost'], one path per row: g0, g1, ...
        bw=(Rr-L)/10;bh=min(72,(1345-top)/10)
        def cells(c):
            for i in range(100):
                x0,y0=L+bw*(i%10),top+bh*(i//10);c.drawRoundRect(skia.Rect.MakeLTRB(x0+4,y0+4,x0+bw-4,y0+bh-4),9,9,P('ffffff',.5));c.drawRoundRect(skia.Rect.MakeLTRB(x0+4,y0+4,x0+bw-4,y0+bh-4),9,9,P(INK,.6,3))
                w=F('label',42).measureText('$1');c.drawString('$1',x0+bw/2-w/2,y0+bh/2+14,F('label',42),P(INK,.72))
        st.append(cells)
        for r in range((ep['lost']+9)//10):
            k=min(10,ep['lost']-10*r);y0=top+bh*r;m=k*5;N[f'g{r}']=Path([(L+8+(bw*k-16)*i/m,y0+(10 if i%2 else bh-10)) for i in range(m+1)],8,a=.88,hard=True)
        ye=top+bh*10+112
    if ep.get('end'):e=El(ep['end'],(L+Rr)/2,min(ye,1490),84,'value',RED,'c',maxw=Rr-L);N['end']=e;N['endu']=under(e.box,2,14);N['endc']=circle(e.box,1,18)
    return st,N
# ---------- voice ----------
_k=None
def tts(t,f):
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        d=os.environ.get('MIM_VOICE','/home/claude/v/');_k=Kokoro(d+'kokoro-v1.0.onnx',d+'voices-v1.0.bin')
    v=_k.get_voice_style;y,s=_k.create(t,voice=v('am_onyx')*.6+v('bm_george')*.2+v('af_nicole')*.2,speed=.97)
    e=np.abs(y)>.012*np.abs(y).max();i=np.where(e)[0];y=y[max(0,i[0]-300):i[-1]+1500]
    y=resample_poly(y,147,80);y=sosfiltfilt(butter(2,65,'high',fs=SR,output='sos'),y);y=y+.55*sosfiltfilt(butter(1,1800,'high',fs=SR,output='sos'),y)
    n=int(.03*SR);y[-n:]*=np.linspace(1,0,n);a=np.abs(y)>.05*np.abs(y).max();sf.write(f,y/np.sqrt((y[a]**2).mean())*.12,SR);return len(y)/SR
def plan(ep,voice=True):
    rnd=random.Random(ep['slug']);st,N=layout(ep,rnd);t=.12;ev=[];vo=[]
    for i,(say,acts,*o) in enumerate(ep['steps']):
        f=f"{OUT}/{ep['slug']}_{i}.wav"
        d=tts(say,f) if voice else len(say)/15.5
        vo.append((t,f));lead=o[0] if o else .0;ta=t+(.75 if i==0 else lead*d);n=len(acts);av=max(.5,d-(.75 if i==0 else lead*d)+.12)
        for j,a in enumerate(acts):
            q=N[a];want=(.22+.075*len(q.t)) if isinstance(q,El) else min(1.05,.32+q.L/2100);dur=min(want,av/n*.86);ev.append((ta+av/n*j,dur,a))
        t+=d+(.34 if i<len(ep['steps'])-1 else 0)
    return st,N,ev,vo,t+1.9
def ease(u):u=min(1,max(0,u));return u*u*(3-2*u)
def pen(t,ev,N,T):
    off=(1330,1500)
    for i,(s,d,a) in enumerate(ev):
        if s<=t<s+d:return N[a].tip((t-s)/d),0
        if t<s:
            p0=N[ev[i-1][2]].tip(1) if i else (800,1120);t0=ev[i-1][0]+ev[i-1][1] if i else 0;g=s-t0;p1=N[a].tip(0)
            if g>1.3 and i:  # drift away so the page can be read
                r=(p0[0]+150,p0[1]+190)
                if t<t0+.5:u=ease((t-t0)/.5);return(p0[0]+(r[0]-p0[0])*u,p0[1]+(r[1]-p0[1])*u),u
                if t<s-.45:return r,1
                u=ease((t-s+.45)/.45);return(r[0]+(p1[0]-r[0])*u,r[1]+(p1[1]-r[1])*u),1-u
            u=ease((t-t0)/max(g,.01));return(p0[0]+(p1[0]-p0[0])*u,p0[1]+(p1[1]-p0[1])*u-40*math.sin(math.pi*u)),math.sin(math.pi*u)
    s,d,a=ev[-1];p0=N[a].tip(1);u=ease((t-s-d-.12)/.7);return(p0[0]+(off[0]-p0[0])*u,p0[1]+(off[1]-p0[1])*u),u
def frame(S,base,ev,N,t,T):
    c=S.getCanvas();z=1.012+.018*ease(t/T);c.resetMatrix();c.translate(W/2,H*.42);c.scale(z,z);c.translate(-W/2,-H*.42);c.drawImage(base,0,0,skia.SamplingOptions(skia.FilterMode.kLinear))
    for s,d,a in ev:N[a].draw(c,(t-s)/d if t<s+d else 1)
    (x,y),up=pen(t,ev,N,T);ro=(x-520)*.006+1.2*math.sin(t*2.1);q=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
    for im,dx,dy in((SHAD,16+40*up,26+52*up),(HAND,0,0)):c.save();c.translate(x+dx,y+dy);c.rotate(ro);c.scale(HS*(1+.02*up),HS*(1+.02*up));c.translate(-TIP[0],-TIP[1]);c.drawImage(im,0,0,q);c.restore()
    return np.ascontiguousarray(S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3])
def base(ep,st):
    s=skia.Surface(W,H);c=s.getCanvas();c.drawImage(img(paper(ep['skin'],len(ep['slug']))),0,0)
    for e in st:e.draw(c) if isinstance(e,El) else e(c)
    return s.makeImageSnapshot()
# ---------- sound ----------
def music(T,seed):
    n=int(SR*T);o=np.zeros((2,n));r=np.random.default_rng(seed);hz=lambda m:440*2**((m-69)/12);tr=[0,2,-3,-1][seed%4];b=[.62,.68,.56][seed%3]
    ch=[[(48,55,64,67),(45,52,60,67),(41,53,60,69),(43,55,62,67)],[(45,52,60,64),(41,53,60,65),(48,55,60,64),(43,50,59,67)],[(41,53,57,64),(43,55,59,62),(40,52,59,67),(45,52,60,64)]][seed%3];pat=[[0,1,2,3,2,1,2,1],[0,2,1,3,1,2,3,2],[0,1,3,1,2,1,3,2]][(seed//3)%3]
    def note(m,t,v,d):
        k=int(min(d,T-t)*SR)
        if k<200:return
        x=np.arange(k)/SR;f=hz(m+tr);y=sum(a*np.sin(2*np.pi*f*h*x)*np.exp(-x*(1.1+.7*h)) for h,a in((1,1),(2,.35),(3,.12),(4,.05)))*np.minimum(1,x/.006)*np.minimum(1,(k/SR-x)/.05);p=.5+(m-60)*.012;i=int(t*SR);o[0,i:i+k]+=y*v*(1-p);o[1,i:i+k]+=y*v*p
    i=0
    while i*b/1<T:
        q=ch[(i//8)%4];note(q[pat[i%8]]+(12 if pat[i%8] else 0),i*b*.5 if 0 else i*b,.3+.06*(i%4==0)+r.uniform(-.03,.03),3.2)
        if i%8==0:note(q[0]-12,i*b,.4,4.5)
        i+=1
    o=sosfilt(butter(2,3600,'low',fs=SR,output='sos'),o);return (o/np.abs(o).max()).T
def sound(ep,ev,N,vo,T,out):
    n=int(T*SR);sd=sum(map(ord,ep['slug']));v=np.zeros(n);g=np.ones(n);x=np.zeros(n);r=np.random.default_rng(sd)
    for t,f in vo:y,_=sf.read(f);k=int(t*SR);y=y[:n-k];v[k:k+len(y)]+=y;g[max(0,k-4000):k+len(y)]=.6
    for s,d,a in ev:
        k=int(s*SR);m=min(int(d*SR),n-k);u=np.arange(m)/SR;e=(.45+.55*np.abs(np.sin(u*2*np.pi*(4.2 if isinstance(N[a],El) else 1.6))))*np.minimum(1,u/.02)*np.minimum(1,(m/SR-u)/.03);x[k:k+m]+=sosfilt(butter(2,[1500,5200],'band',fs=SR,output='sos'),r.normal(size=m))*e*.028
    q=int(.3*SR);w=np.hanning(q);g=np.convolve(np.pad(g,q,mode='edge'),w/w.sum(),'same')[q:-q];fo=np.clip((T-np.arange(n)/SR)/.9,0,1)
    o=v[:,None]+x[:,None]+music(T,sd)[:n]*(g*fo*.085)[:,None];sf.write(out,o/max(1,np.abs(o).max()/.95),SR)
def make(ep):
    st,N,ev,vo,T=plan(ep);b=base(ep,st);S=skia.Surface(W,H);wav=f"{OUT}/{ep['slug']}.wav";sound(ep,ev,N,vo,T,wav);o=f"{OUT}/{ep['slug']}.mp4"
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','1','-af','loudnorm=I=-14:TP=-1.5','-ar','44100','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',o+'.tmp.mp4'],stdin=subprocess.PIPE)
    for f in range(int(T*FPS)):p.stdin.write(frame(S,b,ev,N,f/FPS,T).tobytes())
    p.stdin.close()
    if p.wait():raise SystemExit('ffmpeg failed '+ep['slug'])
    os.replace(o+'.tmp.mp4',o);print(ep['slug'],round(T,1),'s',flush=True)
def still(ep):
    st,N,ev,vo,T=plan(ep,False);b=base(ep,st);S=skia.Surface(W,H);r=[cv2.resize(frame(S,b,ev,N,t,T),(360,640),interpolation=cv2.INTER_AREA) for t in(0,T*.45,T-.3)];return np.hstack(r)[...,::-1]
if __name__=='__main__':
    from episodes import EPS
    want=sys.argv[2:];E=[e for e in EPS if want==['all'] or e['slug'] in want]
    if sys.argv[1]=='still':
        ims=[still(e) for e in E]
        while len(ims)%2:ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(OUT+'/stills.jpg',np.vstack([np.hstack(ims[i:i+2]) for i in range(0,len(ims),2)]))
    else:
        for e in E:make(e)
