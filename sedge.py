"""Ink, reeds, dry-brush and splatter."""
from draw import *
def inkline(s,p,ww,c,n=90):
    s.stroke(p,c,ww,.41)
    for j in range(n):
        oc=G(0,.27)
        offsets=np.linspace(U(-.35,.35),oc,len(p))
        pts=[(x+G(0,1.3),y+w*(oc*.41+v*.57)+G(0,1.5)) for (x,y),w,v in zip(p,ww,offsets)]
        s.stroke(pts,c,[U(.1,w*.14+.746) for w in ww],U(.29,1.))
def create():
    ink=0x171622
    s=Sheet(4000,1440)
    for j in range(67):
        x=U(0,4150);y=U(1180,1400);h=U(290,1790);l=U(-335,230)
        col=pick([ink,ink,0x494a4c,0x181819])
        def blade(u):return (x+u*l+143*u*u,y-h*u)
        b=[blade(k*.05) for k in range(21)]
        s.stroke(b,col,[U(1.3,8.3)*((21-m)/21)**.35 for m in range(21)],U(.61,1))
        for i in range(9):
            t=U(0,.91)
            a,c=blade(t)
            off=U(-.8,.7);reach=U(55,264);d=U(-54,95);w=U(9,35)
            def point(f):return(a+reach*(off*f+f*f*.49),c-reach*f+d*f*f)
            s.stroke([point(i/12) for i in range(13)],col,[.32+w*sin(i/12*pi)**1.74 for i in range(13)],U(.64,1))
        a,c=b[-1]
        s.at(a,c,(l+245)/h*48)
        for j in range(150):
            xx=abs(G(0,13));yy=U(-144,25)
            co=pick([ink,0x524645])
            s.oval(xx*pick([1,-1]),yy,U(.4,3.2),U(2,12),co,U(.31,.8))
        s.end()
    s.save('rush')
    s=Sheet(3800,880)
    for j in range(14):
        y=U(225,718);a=U(129,261);b=U(.012,.49);w=U(7,156)
        p=[(x,y-.081*x+144*sin(x*.002+b)+G(0,2.8)) for x in range(-20,3950,38)]
        inkline(s,p,[w*(.61+.32*sin(i*.183+j)) for i in range(len(p))],pick([ink,ink,0x12192a,0x373131]),34)
    for j in range(13000):
        x=U(0,3800);y=G(374-112*sin(x*.002),112);c=pick([ink,ink,0x1a2528,0xd21e14])
        r=exp(G(.47,1.07))
        s.oval(x,y,1.69*r,min(r,10),c,U(.21,.97))
    s.save('sumi')
if __name__=='__main__':create()
