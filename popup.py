"""Loose Thread, bars 41 to 43. A concertina of cut and printed card.
All units are local, with the interior score seams on multiples of 2.5.
"""
from mesh import *
from random import Random
r=Random(1986)
u=r.uniform
pick=r.choice
ivory=16;scarlet=17;gold=18;teal=19;rose=20;blue=21;green=22;wine=23;coral=24;mint=25;navy=26
Q=(0,0,0)
def tri(a,b,c,tag,tcs=None):
    tex=tcs if tcs is not None else [(0,0),(1,0),(.5,1)]
    m.tri([a,b,c],[(*j,tag) for j in tex],Q=Q)
def quad(a,b,c,d,tag,tx=None):
    if tx is None:tx=[(0,0),(1,0),(1,1),(0,1)]
    tri(a,b,c,tag,tx[:3]);tri(a,c,d,tag,(tx[0],tx[2],tx[3]))
def box1(x,y,z,w,h,d,tag,side=None,top=ivory):
    left=x-.5*w;right=x+.5*w
    front=z+.5*d;back=z-.5*d
    if side is None: side=tag
    for a,b,c,e,i in [(left,front,right,front,tag),(right,front,right,back,side),(right,back,left,back,tag),(left,back,left,front,side)]:
        quad((a,y,b),(c,y,e),(c,y+h,e),(a,y+h,b),i)
    quad((left,y+h,front),(right,y+h,front),(right,y+h,back),(left,y+h,back),top)
def pointed(x,y,z,w,d,h,clr):
    v=[(x+w*dx*.5,y,z+d*dz*.5) for dx,dz in [(-1,1),(1,1),(1,-1),(-1,-1),(-1,1)]]
    for a,b in zip(v,v[1:]):
        tri(a,b,(x,y+h,z),clr)
def spire(x,y,z,w,h,c1,c2):
    n=12
    seg=[(0,.73),(.08,.74),(.23,1.),(.46,.875),(.61,.54),(.75,.255),(.95,.12),(1,0)]
    for j in range(n):
        a=j*2*pi/n;b=a+2*pi/n
        def pt(a,s):
            v,w1=s
            return x+w*w1*cos(a+v*.88),y+h*v,z+w*w1*sin(a+v*.88)
        for i,(s,t) in enumerate(zip(seg,seg[1:])):
            tag=c1 if j%2 else c2
            if i==0 or i==6: tag=gold
            quad(pt(a,s),pt(b,s),pt(b,t),pt(a,t),tag)
def flag(x,y,z,h,c):
    box1(x,y,z,.032*h,h,.033*h,navy)
    a=h*.7
    tri((x,y+h,z),(x+a,y+h*.835,z+.057),(x,y+.7*h,z),c)
def gable(x,y,z,w,d,h,c1,c2):
    for side in (-1,1):
        a=x+.547*w*side
        b=z+d*.58;e=z-d*.58
        quad((a,y,b),(a,y,e),(x,y+h,e),(x,y+h,b),c1+16)
        quad((a,y-.081,b),(a,y-.081,e),(a,y,b),(a,y,e),ivory)
        for v in (b,e):
            quad((a,y-.081,v),(x,y+h-.081,v),(x,y+h,v),(a,y,v),ivory)
    for b in (-1,1):
        j=z+d*.499*b
        tri((x-w*.5,y,j),(x+w*.5,y,j),(x,y+h,j),c2)
        disk(x,y+h*.35,j+b*.012,min(w*.113,h*.225),20,ivory)
        disk(x,y+h*.35,j+b*.023,min(w*.086,h*.177),20,navy)
        disk(x,y+h*.35,j+b*.031,min(w*.045,h*.139),20,gold)
def disk(x,y,z,w,n,c):
    for j in range(n):
        a=j*2*pi/n;b=(j+1)*2*pi/n
        tri((x,y,z),(x+w*cos(a),y+w*sin(a),z),(x+w*cos(b),y+w*sin(b),z),c)
def tree(x,y,z,h,clr):
    box1(x,y,z,.064,h*.76,.051,wine)
    w=u(.17,.266)*h
    for k in range(6):
        a=k*pi/3
        p0=(x,y+h*.31,z);p1=(x,y+h,z)
        for j in range(8):
            def p(q):
                d=w*sin(pi*q/8)
                return (x+d*cos(a),y+h*(.655-.345*cos(pi*q/8)),z+d*sin(a))
            tri((x,y+h*.655,z),p(j),p(j+1),clr if k%2 else (mint if clr==teal else gold))
def house(x,z,y,w,h,d,tag,style,delay,treeok=True):
    global Q
    Q=(x,delay,z)
    if y>0:box1(x,0,z,w+.092,y,d+.16,pick([1,2,3,5,7,10]),top=gold)
    c=pick([scarlet,blue,teal,coral,wine,scarlet,green])
    box1(x,y,z,w,h,d,tag,tag,ivory)
    box1(x,y+h-.069,z,w+.128,.119,d+.14,gold if tag%2==0 else ivory)
    if h>2.51:
        box1(x,y+.48*h,z,w+.093,.071,d+.12,ivory)
    top=y+h+.059
    if style==0:
        roof=u(.46,.78)*w
        gable(x,top,z,w,d,roof,c,pick([rose,scarlet,teal,gold]))
        if r.random()>.29:
            dx=x+.31*w
            box1(dx,top+.18*roof,z,.21,roof*.7,.18,ivory)
            box1(dx,top+.88*roof,z,.257,.089,.242,scarlet)
    elif style==1:
        roof=u(.5,.99)*w
        pointed(x,top,z,w+.21,d+.22,roof,c+16)
        if r.random()<.52:flag(x,top+roof-.11,z,.73,scarlet)
    elif style==2:
        roof=w*.72
        box1(x,top,z,w*.81,roof,d*.81,8 if x>0 else 12,8,ivory)
        box1(x,top+roof-.036,z,w*.93,.123,d*.96,scarlet)
        pointed(x,top+roof+.088,z,w*.96,d*.96,w*.862,teal+16)
        flag(x,top+roof+w*.92,z,.82,scarlet)
    elif style==3:
        spire(x,top,z,w*.582,w*1.14,c,gold if tag%2 else ivory)
        flag(x,top+w*1.11,z,.726,scarlet)
    else:
        box1(x,top,z,w*.72,.47,d*.69,7,4,ivory)
        pointed(x,top+.481,z,w*.84,d*.83,.51,c)
    if treeok and r.random()<.69:
        tree(x+pick([-1,1])*w*.46,y,z+d*.5+.317,u(.71,1.69),pick([teal,teal,green,coral]))
def houses():
    global Q
    for j in range(7):
        for i in range(-7,7):
            z=7.62-2.76*j+u(-.291,.291)
            x=1.25+2.5*i+u(-.119,.119)
            if abs(x)<1.65 and j<6:continue
            if j==0 and abs(x)<6.:continue
            if j==1 and abs(x)<4.4:continue
            if j==6 and abs(x)<5:continue
            y=max(0.,(j-2)*.56)
            h=u(.96,2.4)+.127*j
            w=u(1.47,2.25);d=u(1.36,1.933)
            style=pick([0,0,0,1,1,4,3] if j>=3 else [0,0,0,4,1])
            if j in (4,5,6) and abs(x)>4.:
                if (j==5 and 7.7<abs(x)<10. or j==4 and abs(x)<7. or j==6 and abs(x)>13.):
                    style=3 if i%2 else 2
                    h+=u(.926,2.12)
            if j==0:h*=.67
            delay=.73+.123*abs(x)+.212*abs(j-2)+.142*r.random()+.065*(x<0.)
            house(x,z,y,w,h,d,r.randrange(15),style,delay)
    # The windmill on the central ridge.
    Q=(0.,1.8,-3.02)
    for i in [-1,1]:
        x=i*1.74
        box1(x,0,-3.02,1.61,2.97,1.63,2 if i<0 else 3,1)
        gable(x,3.,-3.02,1.72,1.87,1.29,scarlet,gold)
        tree(i*2.12,0,-1.38,2.01,teal)
    box1(0,0,-3.02,2.55,2.7,2.29,6,4)
    box1(0,2.69,-3.02,2.741,.179,2.466,blue,blue,gold)
    box1(0,2.86,-3.02,2.12,2.03,2.08,15)
    box1(0,4.89,-3.02,2.46,.172,2.44,scarlet,scarlet,gold)
    box1(0,5.06,-3.02,1.82,2.15,1.83,8,12)
    pointed(0,7.21,-3.02,1.99,2.12,1.72,gold+16)
    for side in [-1,1]:
        for j in range(3):
            x=(1.39+.09*j)*side;z=.42+j*2.42
            Q=(x,1.68+j*.143+.32*(side<0),z)
            tree(x,0,z,1.31+j*.135,teal if j!=1 else coral)
def rotor():
    global Q
    for i in range(8):
        a=i*pi/4
        Q=(i,0,0)
        def pt(x,y,z):
            return cos(a)*x-sin(a)*y,sin(a)*x+cos(a)*y,z
        def tip(u,v):
            b=abs(u)
            return pt(u*.568*sin(v*pi)**.68,.192+2.466*v, .226*(1-b)*sin(v*pi)-u*.165+v*v*.27)
        for side in [-1,1]:
            for j in range(16):
                for k,(a1,a2) in enumerate([(0,.188),(.188,.812),(.812,.919),(.919,1.)]):
                    q=j/16;s=q+.0625
                    c=scarlet if side>0 else 27
                    if k==0:c=coral if j<=13 else 27
                    if k==2:c=gold
                    if k==3:c=wine
                    if j==11 and k==1:c=gold
                    quad(tip(a1*side,q),tip(a2*side,q),tip(a2*side,s),tip(a1*side,s),c)
    Q=(-1,0,0)
    for z,w,c in [(.322,.744,wine),(.338,.702,gold),(.352,.633,navy),(.368,.531,teal),(.39,.399,gold),(.41,.296,ivory)]:
        disk(0,0,z,w,60,c)
    for i in range(16):
        a=i*2*pi/16;disk(.529*cos(a),.529*sin(a),.411,.033,12,ivory)
    for j in [-1,1]:
        for k in [-1,1]:disk(j*.094,k*.094,.416,.051,12,wine)
def garlands():
    global Q
    for j,(x0,x1,z,y,dy) in enumerate([(-18,-1.79,0.16,5.21,-.71),(1.83,16.,.1,4.57,.86),(-16.,-3.,5.13,4.46,-1.31),(3.,16.,5.12,3.06,.92),(-15.5,-6.71,9.,3.63,-1.99),(6.73,15.5,9.,1.61,2.12)]):
        def at(q):return np.array([x0+(x1-x0)*q,y+q*dy-1.13*4*q*(1-q),z+sin(q*pi)*.81])
        count=int((x1-x0)/.66)
        Q=(j,0,0)
        for i in range(count):
            a=at(i/count);b=at((i+1)/count)
            quad(a,b,b+(0,.026,0),a+(0,.026,0),scarlet)
            if i%6==3:
                box1(*[a[0],0,a[2]],.046,a[1],.047,navy)
            tri(a+.13*(b-a),b-.13*(b-a),.5*(a+b)+(0,-.43,.051),pick([scarlet,blue,teal,ivory,gold,rose]))
def banks():
    global Q
    for j in range(28):
        x=u(-35,35)
        y=u(3.,13.3);z=u(-27,-13.3)
        Q=(x,y,z)
        w=u(1.34,4.39)
        c=pick([ivory,ivory,28,29])
        for i in range(5):
            a=(i-2)*.54
            disk(x+a*w,y-.41*abs(a)*w,z+.015*i,w*(.72-.29*abs(a)),22,c)
def field():
    global Q
    for s in [-1,1]:
        for j in range(17):
            x=s*(1.315+2.38*(j%4)/4.+.6*sin(j*2.)+.26*j)
            z=5.91+j*.362-.68*cos(j*2.246)
            if x*s>6.14:continue
            h=u(.429,1.265)+.044*j
            size=h*u(.214,.314)
            c=pick([scarlet,gold,coral,blue,scarlet])
            Q=(x,2.83+.08*j+.127*s,z)
            base=np.array([x,0.,z])
            tip=base+[.146*sin(j*14.),h,.01]
            quad(base+(-.021,0,0),base+(.021,0,0),tip+(.021,0,0),tip+(-.021,0,0),teal)
            for k in [1,-1]:
                p0=base*.55+tip*.45
                tri(p0,p0+[k*.146,.22,.02],p0+[k*.318,.29,.06],teal)
                tri(p0,p0+[k*.146,.054,.092],p0+[k*.318,.29,.06],green)
            for i in range(8):
                a=i*pi/4+.132*j
                b=np.array([cos(a),sin(a),0.])*size
                l=np.array([-.25*sin(a),.25*cos(a),0.])*size
                tri(tip,tip+b*.69-l,tip+b*1.17+[0,0,.131],c)
                tri(tip,tip+b*.69+l,tip+b*1.17+[0,0,.131],c if i%2 else 27)
            disk(tip[0],h,tip[2]+.044,size*.343,12,gold if c!=gold else navy)
def layers():
    global m,Q
    r.seed(1986)
    out=[]
    def new(n=1):
        global m,Q
        if n:out.append((n,m.render()))
        Q=(0,0,0)
        m=Mesh()
    new(0)
    for j in range(-7,7):
        a=j*2.5
        quad((a,0,15),(a+2.5,0,15),(a+2.5,0,-12),(a,0,-12),30)
    new();houses();new();rotor();new()
    # Round yarn, a separate continuous sweep so it can lead the unfolding.
    a,v=grid(14,252)
    m.surface(xyz(np.cos(a*2*pi),np.sin(a*2*pi),18.-v*28.),xyz(a,v,scarlet))
    new();garlands();new()
    quad((-.054,-.113,0.),(.054,-.113,0.),(.054,.113,.0),(-.054,.113,0.),18)
    new(1380)
    banks();new();field();new()
    return out
