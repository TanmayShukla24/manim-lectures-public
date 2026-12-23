"""DSA series library (Steps 3 to 5). Import with: from dsalib import *"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from kit.layout import LayoutMixin
if os.name != "nt":
    Text.set_default(font="DejaVu Sans")
MONO="Consolas" if __import__("os").name=="nt" else "DejaVu Sans Mono"
KW={"for","while","if","else","return","break","continue","do","const","auto","struct","new","delete","true","false","using","namespace","class","public","private","void"}
TY={"int","long","bool","char","double","float","vector","string","map","unordered_map","set","unordered_set","pair","size_t","stack","queue","priority_queue","sort","reverse","swap","max","min","abs","INT_MAX","INT_MIN","LLONG_MAX"}
def esc(s):return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def hl_code(line):
    out=[]
    for tok in re.findall(r"\s+|\w+|.",line):
        e=esc(tok)
        if tok in KW:out.append(f'<span foreground="{PUR}">{e}</span>')
        elif tok in TY:out.append(f'<span foreground="{BLUEc}">{e}</span>')
        elif tok.isdigit():out.append(f'<span foreground="{GLD}">{e}</span>')
        else:out.append(e)
    return "".join(out)
class CP:
    def __init__(s,lines,x,y,fs=20,lh=0.4,w=6.0,title=None):
        s.fs=fs;s.lh=lh;s.w=w;s.x=x
        probe=Text("aaaaaaaaaa",font=MONO,font_size=fs);cw=probe.width/10
        s.cw=cw;s.L=[]
        n=len(lines);s.top=y
        for k,l in enumerate(lines):
            ind=len(l)-len(l.lstrip(" "))
            if not l.strip():
                t=Dot(P2(x+0.25,y-k*lh),radius=0.001).set_opacity(0)
            else:
                t=MarkupText(hl_code(l.strip()),font=MONO,font_size=fs,color=WHITE)
                t.move_to(P2(x+0.25+ind*cw,y-k*lh),aligned_edge=LEFT)
                t.set_y(y-k*lh)
            s.L.append(t)
        widest=max(t.get_right()[0] for t in s.L)-(x+0.25)
        if widest>w-0.4:
            f=(w-0.4)/widest
            for t in s.L:t.scale(f,about_point=P2(x+0.25,t.get_y()))
        s.h=n*lh+0.3
        s.bg=RoundedRectangle(corner_radius=0.12,width=w,height=s.h,stroke_color=GREY_D,stroke_width=2).set_fill("#111821",1).move_to(P2(x+w/2,y-(n-1)*lh/2))
        s.hl=Rectangle(width=w-0.1,height=lh,stroke_width=0).set_fill(GLD,0.20).move_to(P2(x+w/2,y))
        s.hl.set_opacity(0)
        s.g=VGroup(s.bg,s.hl,*s.L);s.g.is_code=True
    def at(s,k):return P2(s.x+s.w/2,s.top-k*s.lh)
    def show(s,k):return s.hl.animate.set_fill(GLD,0.22).move_to(s.at(k))
    def jump(s,k):
        s.hl.move_to(s.at(k));s.hl.set_fill(GLD,0.22)
    def off(s):return s.hl.animate.set_fill(GLD,0.0)
class AV:
    def __init__(s,vals,cx=0.0,y=0.0,w=0.85,fs=30,idx=True,start=0,col=BLUEc,gap=0.0,names=None):
        n=len(vals);s.n=n;s.w=w;s.y=y;s.cx=cx;s.fs=fs;s.col=col
        step=w+gap
        x0=cx-(n-1)*step/2
        s.c=[P2(x0+i*step,y) for i in range(n)]
        s.r=[Square(side_length=w*0.94,color=GREY_B,stroke_width=3).set_fill(BG,1).move_to(s.c[i]) for i in range(n)]
        s.t=[Text(str(v),font_size=fs,color=WHITE).move_to(s.c[i]) for i,v in enumerate(vals)]
        s.ix=[Text(str(i+start),font_size=max(20,int(fs*0.55)),color=GREY_C).move_to(s.c[i]+DOWN*(w*0.72)) for i in range(n)] if idx else []
        s.g=VGroup(*s.r,*s.t,*s.ix)
    def fill(s,i,col,op=0.5):return s.r[i].animate.set_fill(col,op)
    def clr(s,i):return s.r[i].animate.set_fill(BG,1)
    def edge(s,i,col):return s.r[i].animate.set_stroke(col,5)
    def setv(s,i,v):
        new=Text(str(v),font_size=s.fs,color=WHITE).move_to(s.c[i]);return Transform(s.t[i],new)
    def txtcol(s,i,col):return s.t[i].animate.set_color(col)
    def swap(s,i,j):
        a=s.t[i].animate.move_to(s.c[j]);b=s.t[j].animate.move_to(s.c[i])
        s.t[i],s.t[j]=s.t[j],s.t[i];return [a,b]
    def lift(s,i,dy=1.0):return s.t[i].animate.shift(UP*dy)
    def pt(s,i,dy=0):return s.c[i]+UP*dy
class Ptr:
    def __init__(s,A,name,i,col,up=False,lvl=0):
        s.A=A;s.up=up;s.lvl=lvl;s.col=col
        s.lab=Text(name,font_size=24,color=col)
        if up:
            s.ar=arrow_c(P2(0,0.55),P2(0,0.05),col,4,0.2);s.lab.next_to(s.ar,UP,buff=0.05)
        else:
            s.ar=arrow_c(P2(0,-0.55),P2(0,-0.05),col,4,0.2);s.lab.next_to(s.ar,DOWN,buff=0.05)
        s.ar.rotate(PI) if False else None
        s.g=VGroup(s.ar,s.lab);s.i=i;s.g.move_to(s.target(i))
    def target(s,i):
        A=s.A
        if s.up:return A.c[i]+UP*(A.w*0.5+0.55+s.lvl*0.75)
        return A.c[i]+DOWN*(A.w*1.35+0.55+s.lvl*0.75)
    def to(s,i):
        s.i=i;return s.g.animate.move_to(s.target(i))
    def jumpto(s,i):
        s.i=i;s.g.move_to(s.target(i))
def badge(txt,col,fs=22,w=None):
    t=Text(txt,font_size=fs,color=WHITE)
    r=RoundedRectangle(corner_radius=0.12,width=(w or t.width+0.5),height=t.height+0.3,color=col,stroke_width=2.5).set_fill(col,0.16)
    t.move_to(r);return VGroup(r,t)
def note(txt,col=GRNc,fs=24):return Text(txt,font_size=fs,color=col)
class DS(LayoutMixin, Lec):
    """one video. Scenes are methods scKK_name; helper methods must NOT start with 'sc'."""
    def construct(self):
        self.setup_lec();self.run_scenes('sc')
    def title_bar(self,txt,sub=None):
        h=Text(txt,font_size=30,color=GLD).to_edge(UP,buff=0.3).to_edge(LEFT,buff=0.5)
        g=VGroup(h)
        if sub:
            b=badge(sub,PUR,fs=20).to_edge(UP,buff=0.3).to_edge(RIGHT,buff=0.5);g.add(b)
        return g
    def approach(self,n,name,col):
        return badge(f"{n}: {name}",col,fs=24)
    def title_card(self,num,title,course="Data structures and algorithms in C++"):
        a=Text(num,font_size=30,color=GLD).shift(UP*0.9)
        b=Text(title,font_size=46,color=WHITE).next_to(a,DOWN,buff=0.35).fit(12.0)
        c=Text(course,font_size=24,color=GREY_B).next_to(b,DOWN,buff=0.4)
        self.play(FadeIn(a),run_time=1);self.play(Write(b),run_time=1.5);self.play(FadeIn(c),run_time=1);self.wait(1.5)
    def end_card(self,num,title,course="Data structures and algorithms in C++"):
        n=Text("Next",font_size=26,color=GREY_B).shift(UP*1.4)
        a=Text(num,font_size=30,color=GLD).next_to(n,DOWN,buff=0.3)
        b=Text(title,font_size=44,color=WHITE).next_to(a,DOWN,buff=0.3).fit(12.0)
        c=Text(course,font_size=22,color=GREY_B).next_to(b,DOWN,buff=0.45)
        self.play(FadeIn(n),run_time=1);self.play(FadeIn(a),run_time=1);self.play(Write(b),run_time=1.5);self.play(FadeIn(c),run_time=1);self.wait(4.5)
class Var:
    def __init__(s,name,val,pos,col=GLD,fs=26):
        s.name=name;s.pos=pos;s.col=col;s.fs=fs
        s.t=Text(f"{name} = {val}",font_size=fs,color=col).move_to(pos,aligned_edge=LEFT)
    def set(s,val):
        n=Text(f"{s.name} = {val}",font_size=s.fs,color=s.col).move_to(s.pos,aligned_edge=LEFT);return Transform(s.t,n)

def _fit(self,w=6.3):
    if self.width>w:self.scale_to_fit_width(w)
    return self
Mobject.fit=_fit

def cost(label,tex,col,pos=ORIGIN,fs=34):
    """complexity tag: 'time' O(n) built with real LaTeX"""
    t=Text(label,font_size=22,color=GREY_B);m=MathTex(tex,font_size=fs,color=col)
    g=VGroup(t,m).arrange(RIGHT,buff=0.25).move_to(pos);return g

def growth(pos=ORIGIN,w=4.6,h=2.6,show=("n2","nlogn","n","logn")):
    """operation-count curves; returns VGroup(axes, {name: VGroup(curve,label)})"""
    ax=Axes(x_range=[1,16,5],y_range=[0,64,16],x_length=w,y_length=h,axis_config={"color":GREY_B,"include_ticks":False,"include_tip":False}).move_to(pos)
    F={"n2":(lambda x:x*x,REDc,r"n^2",8),"nlogn":(lambda x:x*np.log2(x),GLD,r"n\log n",16),"n":(lambda x:x,BLUEc,"n",16),"logn":(lambda x:np.log2(x),GRNc,r"\log n",16)}
    out={}
    for k in show:
        f,col,lab,end=F[k]
        c=ax.plot(f,x_range=[1,end],color=col,stroke_width=4)
        out[k]=VGroup(c,MathTex(lab,font_size=30,color=col).next_to(c.get_end(),RIGHT,buff=0.12))
    return ax,out
