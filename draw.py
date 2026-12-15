"""Small vector paint shop. All coordinates are design space, y down."""
import sys,os
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
import localdeps
import skia as sk
from math import *
from random import Random
import numpy as np
rng=Random(19283)
R=rng.random
U=rng.uniform
G=rng.gauss
pick=rng.choice
def col(c,a=1):
    if type(c)==str:c=int(c.strip('#'),16)
    return (max(0,min(255,round(a*255)))<<24)|(int(c)&0xffffff)
def mixc(c,d,v):
    return sum((int(((c>>i)&255)*(1-v)+((d>>i)&255)*v)&255)<<i for i in (0,8,16))
def paint(c,a=1,w=None,aa=True):
    p=sk.Paint(AntiAlias=aa)
    if isinstance(c,sk.Shader):p.setShader(c);p.setAlphaf(a)
    else:p.setColor(col(c,a))
    if w!=None:
        p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
    return p
def path(*pts,close=True):
    z=sk.Path()
    for i,q in enumerate(pts):
        if not i:z.moveTo(*q)
        elif len(q)==2:z.lineTo(*q)
        elif len(q)==4:z.quadTo(*q)
        else:z.cubicTo(*q)
    if close:z.close()
    return z
def gradient(a,b,colors,pos=None):
    return sk.GradientShader.MakeLinear([a,b],[col(c) for c in colors],pos)
def radial(a,r,colors,pos=None):
    return sk.GradientShader.MakeRadial(a,r,[col(c) for c in colors],pos)
class Sheet:
    def __init__(self,w,h,scale=1,bg=None):
        self.s=sk.Surface(round(w*scale),round(h*scale))
        self.c=self.s.getCanvas()
        self.c.clear(0 if bg is None else col(bg))
        self.c.scale(scale,scale)
        self.w=w;self.h=h
    def line(self,pts,c,w=1,a=1,close=False):
        self.c.drawPath(path(*pts,close=close),paint(c,a,w))
    def fill(self,pts,c,a=1):
        self.c.drawPath(path(*pts),paint(c,a))
    def stroke(self,pts,c,widths,a=1):
        left=[];right=[]
        for j,(x,y) in enumerate(pts):
            p=pts[max(0,j-1)];q=pts[min(len(pts)-1,j+1)]
            v=atan2(q[1]-p[1],q[0]-p[0])
            dx=-sin(v)*widths[j]/2;dy=cos(v)*widths[j]/2
            left.append((x+dx,y+dy));right.append((x-dx,y-dy))
        self.fill(left+right[::-1],c,a)
    def oval(self,x,y,w,h,c,a=1,l=None):
        self.c.drawOval(sk.Rect.MakeLTRB(x-w,y-h,x+w,y+h),paint(c,a,l))
    def dot(self,x,y,r,c,a=1):
        self.c.drawCircle(x,y,r,paint(c,a))
    def rect(self,x,y,w,h,c,a=1):
        self.c.drawRect(sk.Rect.MakeXYWH(x,y,w,h),paint(c,a))
    def save(self,n):
        p=Path('art',n+'.png')
        p.write_bytes(bytes(self.s.makeImageSnapshot().encodeToData(sk.kPNG,100)))
        print(n,p.stat().st_size,flush=True)
    def at(self,x=0,y=0,deg=0,sx=1,sy=None):
        self.c.save()
        self.c.translate(x,y);self.c.rotate(deg);self.c.scale(sx,sx if sy==None else sy)
    def end(self):self.c.restore()
def profile(w,unit,amp,fall=.53):
    f=np.zeros(w)
    while unit>=2:
        x=np.arange(0,w+unit,unit)
        f+=np.interp(np.arange(w),x,[G(0,amp) for _ in x])
        unit//=2;amp*=fall
    return f
