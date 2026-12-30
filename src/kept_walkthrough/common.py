from manim import *
import numpy as np, hashlib, os, soundfile as sf
BG='#0d1117'
if os.name=='nt':Text.set_default(font='Segoe UI')
D=os.environ.get('LEC_DIR',os.path.dirname(os.path.abspath(__file__)))
_K=None
BLUEc='#58C4DD';REDc='#FF6B6B';GRNc='#83C167';GLD='#F2D16B';PUR='#B48EAD'
def tts(text,speed=0.94):
    h=hashlib.sha1((text+str(speed)+'am_liam').encode()).hexdigest()[:12]
    os.makedirs(D+'/audio',exist_ok=True);p=f'{D}/audio/{h}.wav'
    if os.environ.get('NOTTS'):
        return None,len(text.split())/3.1+0.15
    global _K
    if not os.path.exists(p):
        if _K is None:
            from kokoro_onnx import Kokoro
            _K=Kokoro(f'{D}/kokoro.onnx',f'{D}/voices.bin')
        s,sr=_K.create(text,voice='am_liam',speed=speed,lang='en-us')
        s=np.concatenate([s,np.zeros(int(sr*0.15),dtype=s.dtype)])
        sf.write(p,s,sr)
    i=sf.info(p);return p,i.frames/i.samplerate
def _slow(sc):
    return any(getattr(m,'is_code',False) for m in sc.mobjects)
class _Say:
    def __init__(s,sc,t):s.sc=sc;s.t=t
    def __enter__(s):
        import os as _o
        if _o.environ.get('SLOW','0')=='1':
            s.pad=0.9 if _slow(s.sc) else 0.5;sp=0.80 if _slow(s.sc) else 0.88
        else:s.pad=0.3;sp=0.94
        import os as _o2
        if _o2.environ.get('LOGT'):open(_o2.environ['LOGT'],'a').write(__import__('json').dumps(s.t)+'\n')
        p,d=tts(s.t,sp);s.d=d;s.t0=s.sc.renderer.time
        if p:s.sc.add_sound(p)
        _rec(s.sc,s.t0,s.t,s.d)
        return s
    def __exit__(s,*a):
        rem=s.d+s.pad-(s.sc.renderer.time-s.t0)
        if rem>0.02:s.sc.wait(rem)

def _rec(sc,t0,txt,d):
    if not hasattr(sc,'_subs'):sc._subs=[]
    sc._subs.append((t0,t0+d,txt))
def _srt_time(x):
    h=int(x//3600);m=int(x%3600//60);sec=x%60
    return "%02d:%02d:%06.3f"%(h,m,sec).replace('.',',') if False else "%02d:%02d:%02d,%03d"%(h,m,int(sec),int(round((sec-int(sec))*1000))%1000)
def write_srt(sc,path):
    import re as _re
    out=[];n=1
    for t0,t1,txt in sorted(getattr(sc,'_subs',[])):
        words=txt.split();ch=[];cur=[]
        for w in words:
            cur.append(w)
            if len(cur)>=12 or (w[-1] in '.?!:;' and len(cur)>=5):ch.append(cur);cur=[]
        if cur:
            if ch and len(cur)<4:ch[-1]+=cur
            else:ch.append(cur)
        tot=sum(len(c) for c in ch);dur=max(t1-t0-0.15,0.5);a=t0
        for c in ch:
            b=a+dur*len(c)/tot
            out.append("%d\n%s --> %s\n%s\n"%(n,_srt_time(a),_srt_time(b-0.02),' '.join(c)));n+=1;a=b
    open(path,'w').write("\n".join(out))
def _chunks(t):
    import re as _re
    return [p for p in _re.split(r'(?<=[.?!])\s+',t.strip()) if p]
LEAD=float(os.environ.get('VOICE_LEAD','0.35'))
CAP_ORD=2.0
CAP_CONT=5.0
def still():
    return Wait(run_time=0.05)
def cont(anim,secs=4.0):
    anim.run_time=min(secs,CAP_CONT);anim._continuous=True;return anim
def _rt(a,k):
    if 'run_time' in k:return k
    rt=max([1.0]+[getattr(x,'run_time',1.0) for x in a])
    if not any(getattr(x,'_continuous',False) for x in a):rt=min(rt,CAP_ORD)
    k['run_time']=min(rt,CAP_CONT);return k
_PC=None
def _playcounts():
    global _PC
    if _PC is None:
        import json
        try:_PC=json.load(open(D+'/playcounts.json'))
        except Exception:_PC={}
    return _PC
class _TSay:
    def __init__(s,sc,t):
        s.sc=sc;s.ch=_chunks(t);s.i=0;s.k=0;s.dyn=0;s.cur=-1;s.t0=0;s.d=0
        s.key=hashlib.sha1(t.encode()).hexdigest()[:10]
        s.N=_playcounts().get(s.key)
    def _speak(s,txt,concurrent=False):
        sc=s.sc;p,d=tts(txt,0.94);t0=sc.renderer.time
        if p:sc.add_sound(p,time_offset=LEAD)
        _rec(sc,t0+LEAD,txt,d);return t0,d+LEAD
    def _finish(s):
        if s.cur<0:return
        rem=s.d+0.8-(s.sc.renderer.time-s.t0)
        s.sc.wait(max(rem,0.4))
    def __enter__(s):
        sc=s.sc
        s.orig=sc.play
        def play(*a,**k):
            if any(isinstance(x,Wait) for x in a):return s.orig(*a,**k)
            C=len(s.ch)
            if s.dyn:
                j=min(s.k*C//s.dyn,C-1);s.k+=1
                if j!=s.cur:
                    s._finish();s.cur=j;s.t0,s.d=s._speak(s.ch[j]);s.i=j+1
                k=_rt(a,k)
                return s.orig(*a,**k)
            N=s.N or C
            lo=s.k*C//N if s.k<N else C;hi=(s.k+1)*C//N if s.k<N else C
            if s.N is None or s.N>=C:lo,hi=s.i,min(s.i+1,C)
            s.k+=1
            grp=s.ch[lo:hi];s.i=max(s.i,hi)
            k=_rt(a,k) if grp else dict(k,run_time=k.get('run_time',0.8))
            if grp:
                t0,d=s._speak(grp[0])
                s.orig(*a,**k)
                rem=d+0.8-(sc.renderer.time-t0)
                if rem>0.02:sc.wait(rem)
                for g in grp[1:]:
                    t0,d=s._speak(g);sc.wait(d+0.8)
            else:
                s.orig(*a,**k);sc.wait(0.4)
        sc.play=play
        return s
    def __exit__(s,*a):
        sc=s.sc;used=s.k
        if s.dyn:s._finish();s.cur=-1
        if 'play' in sc.__dict__:del sc.__dict__['play']
        while s.i<len(s.ch):
            txt=s.ch[s.i];s.i+=1
            t0,d=s._speak(txt);sc.wait(d+0.8)
        if os.environ.get('TRACECHECK'):print('TSAYKEY',s.key,len(s.ch),used,flush=True)
def T(s,fs=30,col=WHITE):return Tex(s,font_size=fs,color=col)
def M(s,fs=40,cmap=None,col=WHITE):
    return MathTex(s,font_size=fs,color=col,tex_to_color_map=cmap or {})
def Tx(s,fs=26,col=GREY_B):return Text(s,font_size=fs,color=col)
def card(txt,col,w=3.6,h=1.1,fs=26):
    r=RoundedRectangle(corner_radius=0.15,width=w,height=h,color=col,stroke_width=3).set_fill(col,opacity=0.12)
    t=Text(txt,font_size=fs,color=WHITE).move_to(r);return VGroup(r,t)
def prj(p,az,el,c=ORIGIN,s=1.0):
    x,y,z=p
    x1=x*np.cos(az)+z*np.sin(az);z1=-x*np.sin(az)+z*np.cos(az)
    y2=y*np.cos(el)-z1*np.sin(el);z2=y*np.sin(el)+z1*np.cos(el)
    k=1/(1-z2*0.03)
    return c+s*k*np.array([x1,y2,0.0])
def poly3(pts,col,w=4,op=1):
    m=VMobject();m.set_points_as_corners(pts);m.set_stroke(col,w,opacity=op);m.set_fill(opacity=0);return m
def arr(a,b,col,w=4,tl=0.22):
    a=np.array(a,dtype=float);b=np.array(b,dtype=float)
    if np.linalg.norm(b-a)>0.3:
        return Arrow(a,b,buff=0,color=col,stroke_width=w,tip_length=tl,max_tip_length_to_length_ratio=0.5,max_stroke_width_to_length_ratio=50)
    return Line(a,b,color=col,stroke_width=w)
def P2(x,y):return np.array([x,y,0.0])
CMAP={r"\mathbf{E}":BLUEc,r"\mathbf{B}":REDc,r"\rho":GLD,r"\mathbf{J}":GLD}
class Lec(Scene):
    def say(self,t):return _Say(self,t)
    def tsay(self,t):return _TSay(self,t)
    def nar(self,text,*steps,quiet=False):
        """V2 narration (quiet=True lowers the background music under this line; use rarely). One step per spoken sentence. Each step is one animation or a list/tuple of animations
        played together (about 1 s). Sentences beyond the steps are spoken afterwards on a static screen."""
        ts=self.tsay(text)
        if len(steps)>=len(ts.ch):ts.dyn=len(steps)
        t_start=self.renderer.time
        with ts:
            for st in steps:
                if isinstance(st,(list,tuple)):self.play(*st)
                else:self.play(st)
        if quiet:
            if not hasattr(self,'_ducks'):self._ducks=[]
            self._ducks.append((t_start+LEAD,self.renderer.time-0.6))
    def setup_lec(self):
        self.camera.background_color=BG
        self.clk=ValueTracker(0);self.add_updater(lambda dt:self.clk.increment_value(dt))
    def s(self,text,*a,rt=2):
        with self.say(text):
            if a:self.play(*a,run_time=rt)
    def beat(self,text,*a,rt=1.0,hold=0.8):
        self.s(text,*a,rt=rt)
        self.wait(hold)
    def clear(self,rt=0.8):
        self.play(FadeOut(*self.mobjects),run_time=rt)
    def head(self,txt,col=GLD):
        t=Text(txt,font_size=28,color=col).to_edge(UP,buff=0.35);return t
    def eqcol(self,items,top=2.3,gap=1.05,fs=38,left=None,width=12.4,cx=0.0):
        g=VGroup()
        for i,(t,*o) in enumerate(items):
            m=M(t,o[0] if o else fs,CMAP);m.scale_to_fit_width(min(m.width,width));m.move_to(P2(cx,top-gap*i));g.add(m)
        return g
    def run_scenes(self,pref):
        sel=os.environ.get('SCENES')
        names=sorted([n for n in dir(self) if n.startswith(pref)])
        for n in names:
            k=n[len(pref):].split('_')[0]
            if sel and k not in sel.split(','):continue
            if not hasattr(self,'_scenes'):self._scenes=[]
            self._scenes.append((k,round(self.renderer.time,2)))
            getattr(self,n)()
            self.clear()
        if os.environ.get('SRTOUT'):write_srt(self,os.environ['SRTOUT'])
        if os.environ.get('SCENEOUT'):
            import json as _j;_j.dump(getattr(self,'_scenes',[]),open(os.environ['SCENEOUT'],'w'))
        if os.environ.get('DUCKOUT'):
            import json as _j;_j.dump([[round(a,2),round(b,2)] for a,b in getattr(self,'_ducks',[]) if b>a],open(os.environ['DUCKOUT'],'w'))
def arrow_c(a,b,col,w=4,tl=0.22):
    a=np.array(a,dtype=float);b=np.array(b,dtype=float);d=b-a;L=np.linalg.norm(d)
    u=d/L if L>1e-6 else np.array([1.0,0,0]);n=np.array([-u[1],u[0],0.0])
    t=min(tl,0.5*L) if L>1e-6 else 0.01
    base=b-u*t
    tip=Polygon(b,base+n*t*0.45,base-n*t*0.45,color=col,stroke_width=0).set_fill(col,opacity=1)
    return VGroup(Line(a,base+u*0.001,color=col,stroke_width=w),tip)
def sphere_pts(n):
    out=[];ga=PI*(3-np.sqrt(5))
    for i in range(n):
        y=1-2*(i+0.5)/n;r=np.sqrt(1-y*y);th=ga*i
        out.append(np.array([r*np.cos(th),y,r*np.sin(th)]))
    return out
def trace_lines(charges,starts,inside,h=0.05,nmax=2500,box=(7.2,4.2),sinkr=0.12,pw=3):
    out=[]
    for p0,sgn in starts:
        p=np.array(p0,dtype=float);pts=[p.copy()]
        for _ in range(nmax):
            E=np.zeros(2)
            for pos,q in charges:
                d=p[:2]-pos[:2];r=np.linalg.norm(d);E+=q*d/r**pw
            n=np.linalg.norm(E)
            if n<1e-9:break
            p=p+sgn*h*np.array([E[0]/n,E[1]/n,0])
            if not inside(p) or abs(p[0])>box[0] or abs(p[1])>box[1]:break
            if any(q*sgn<0 and np.linalg.norm(p[:2]-pos[:2])<sinkr for pos,q in charges):break
            pts.append(p.copy())
        out.append(pts)
    return out
def lines_vm(trs,col=BLUEc,w=3,every=6):
    g=VGroup()
    for pts in trs:
        if len(pts)<4:continue
        m=VMobject(color=col,stroke_width=w);sel=pts[::every]
        if not np.allclose(sel[-1],pts[-1]):sel=sel+[pts[-1]]
        m.set_points_smoothly([np.array(q) for q in sel]);g.add(m)
    return g
def chg(pos,q,r=0.2):
    col=REDc if q>0 else BLUEc
    g=VGroup(Dot(pos,radius=r,color=col),Line(pos+LEFT*r*0.5,pos+RIGHT*r*0.5,color=WHITE,stroke_width=3))
    if q>0:g.add(Line(pos+DOWN*r*0.5,pos+UP*r*0.5,color=WHITE,stroke_width=3))
    return g
