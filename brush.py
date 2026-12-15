"""Miniature gouache village. The flats and the brush are built at the same scale."""
from draw import *
ink=0x103348;ochre=0xc68023;mud=0x824834;pink=0xea4852;yellow=0xffcf36;cream=0xfff3bb
green=0x3e7751;lime=0x96bf33;turq=0x46bfb1;sky=0x98e9df;water=0x008793;white=0xfff9e1
def tint(c):
    a=G(0,.126)
    return mixc(c,white if a>0 else ink,min(.5,abs(a)))
def dab(s,x,y,w,h,c,a=.0):
    s.at(x,y,a)
    s.fill([(-w,0),(-w*.7,-h,-w*.34,-h,-w*.07,-h*1.03),(w,-h*.74,w,-h*.5,w,0),(w,h,.0,h*.82,-w*.62,h*.96)],tint(c))
    s.end()
def bristles():
    s=Sheet(2200,2080)
    # Flared hair bundles, visibly separate beyond the ferrule.
    for j in range(14):
        for n in range(322):
            z=U(-1,1)
            x=1100+356*z
            f=U(.88,1.07)
            jx=1100+z*657*f+G(0,15)
            h=700+z*z*132+G(0,29)
            p=[(x,1380),(x+z*29,1161),(jx-71*z,982),(jx,h)]
            dark=pick([0x44202c,0x773023,0x743425,0x913e21])
            light=pick([0xffde88,0xffae47,0xf49c28,0xf5c456,0xb88131])
            w=U(.81,6.2)
            a=gradient((x,1280),(jx,h),[dark,tint(light),dark,light])
            s.line([p[0],(*p[1],*p[2],*p[3])],a,w)
            if R()<.47:
                m=U(.04,.47)
                dx=(x-jx)*m
                c=pick([lime,green,ink,0x18a273,yellow])
                s.line([(jx+dx,h+(1200-h)*m),(jx,h)],c,w)
    # Enamel handle, ridged steel ferrule and embossed lip
    s.fill([(754,1408),(727,1650,943,1801,899,2110),(1301,2110),(1257,1801,1473,1650,1446,1408)],gradient((758,0),(1421,0),[0x390f26,0xe82c2c,0xff612e,0xf71d0e,0x771626,0x2a1534]))
    for y,h in [(1306,336),(1300,26),(1356,26),(1561,23),(1613,36)]:
        f=gradient((724,0),(1475,0),[ink,0x36617b,0xd7f3ea,0xffffff,0x99a3b4,0x31576d,0x14193e,0xe4b78c,white,0x73431d,ink],[0,.066,.176,.196,.239,.401,.681,.743,.881,.92,1.])
        s.c.drawRoundRect(sk.Rect.MakeXYWH(728,y,744,h),9,9,paint(f))
        s.rect(730,y,740,5,white,.75)
        s.rect(730,y+h-4,740,6,ink,.74)
    for j in range(256):
        s.rect(728,U(1310,1634),744,U(.3,1.91),pick([ink,white]),U(.01,.099))
    for x in [804,1396]:
        s.dot(x,1472,31,ink);s.dot(x,1472,28,radial((x+8,1458),42,[white,0xbca274,0x572721]))
    s.save("bristle")
def tree(s,x,y,k,tall=False):
    s.at(x,y,0,k)
    s.line([(0,0),(7,-141),(0,-233)],ink,9)
    if tall:
        s.fill([(-9,-34),(-77,-141,-7,-228,-3,-384),(68,-158,37,-52,-9,-34)],0x164f44)
        for i in range(140):
            v=R()
            xx=sin(pi*v)*U(-34,39)
            yy=-31-351*v
            dab(s,xx,yy,U(3,8),U(8,21),pick([ink,0x165543,green] if xx>0 else [0x289352,green,lime]),G(-4,12))
    else:
        for i in range(14):
            a=U(0,tau);r=U(12,71)
            xx=r*cos(a);yy=-150+r*sin(a)
            s.line([(0,-39),(xx,yy)],mud,8)
            s.oval(xx,yy,55,54,green)
        for i in range(283):
            a=U(0,tau);r=U(29,120)
            xx=r*cos(a);yy=-170+r*sin(a)
            c=pick([ink,green,turq] if xx+yy>-123 else ([green,0x299963,lime] if xx+yy>-181 else [lime,0xbbd53b,yellow]))
            dab(s,xx,yy,U(5,21),U(4,14),c,G(-16,21))
            if R()<.126:s.dot(xx,yy,7,0xff5316)
    s.end()
def villa(s,x,y,k,n,wall):
    s.at(x,y,0,k)
    shade=mixc(wall,0x0b3562,.41)
    s.fill([(-95,0),(-95,-122),(11,-138),(77,-118),(77,4)],shade)
    s.fill([(-88,6),(-88,-109),(-22,-178),(29,-110),(29,1)],wall)
    s.rect(-22,-191,80,27,mud)
    s.fill([(-100,-103),(-29,-192),(45,-118),(24,-107),(-27,-163),(-87,-101)],0xde5828)
    s.fill([(-29,-192),(50,-192),(95,-112),(33,-110)],0xc33d28)
    for i in range(12):
        v=i/12
        for j in range(7):dab(s,-18+11*j+55*v,-187+v*73,5,2.61,pick([0xff8326,0xdc4328,0xf2713b]),-12)
    s.line([(-103,-104),(-23,-192),(58,-191)],0xff8c2c,7)
    s.rect(52,-212,21,71,shade);s.rect(53,-212,10,63,wall)
    s.rect(49,-218,28,9,0xdf4626)
    s.rect(-41,-68,33,72,ink);s.rect(-35,-61,19,61,turq)
    s.dot(-19,-34,3,yellow)
    for j in range(2):
        for i in range(3):
            if i==1 and j==1:continue
            xx=-68+i*42;yy=-104+j*55
            s.rect(xx-2,yy,22,37,ink)
            s.rect(xx+2,yy+4,15,26,pick([0x527982,0x248f92,0xffbd39]))
            s.rect(xx+8,yy+4,2,30,cream)
            s.rect(xx-6,yy+35,30,6,mud)
            for z in range(15):
                s.dot(U(xx-6,xx+24),G(yy+32,4),U(1.,4.6),pick([green,lime,pink,0xff4723]))
    for i in range(55):
        dab(s,U(32,72),U(-102,-6),U(1,5),U(1,3),shade)
    s.rect(45,-98,22,41,ink);s.rect(48,-94,7,33,0xff9037)
    s.end()
def village():
    s=Sheet(2200,2080)
    for layer in range(3):
        yy=719+layer*81
        def ground(x):
            return yy-214*cos((x-1104)*.0031)**2-61*sin(.009*x+layer*1.7)+.05*(x-1100)
        xx=list(range(448+layer*9,1760-layer*9,7))
        p=[(x,ground(x)+G(0,4)) for x in xx]
        s.fill(p+[(1770,872),(422,861)],gradient((900,468),(800,881),[0x0d8b68,0xc9d632,green]))
        for j in range(33):
            x=U(482,1722)
            tree(s,x,ground(x)+22,U(.212,.728) if layer!=2 else U(.41,.93),R()<.57)
        for j in range(8):
            x=531+158*j+G(0,52)
            y=ground(x)+62
            villa(s,x,y,U(.45,.91)+layer*.131,2,pick([cream,0xffed9c,0xffc539,white,0xff8862]))
        for j in range(1533):
            x=U(438,1740);y=ground(x)+U(32,156)
            if y<889:
                dab(s,x,y,U(1,17),U(2,7),pick([lime,0x9eb71d,green,yellow,0x5ca843]),U(-33,1))
    # Pine, fruit trees and a garden of dabs.
    for x,y,k,b in [(1446,825,1.54,True),(656,756,1.21,True),(714,888,.93,True),(1324,809,.74,False),(762,865,.66,False),(1535,861,.72,False)]:
        tree(s,x,y,k,b)
    for j in range(1700):
        x=U(415,1774);y=G(863,29)
        dab(s,x,y,U(2,11),U(4,18),pick([0x16424c,lime,green,0x33b26c,0x2e997c]),U(-19,23))
        if R()<.49:
            color=pick([0xffdf24,0xff3826,0xff8826,0xffedcc,0xef4577])
            s.dot(x,y-11,U(1.6,8.2),color);s.dot(x-1,y-14,2,white)
    s.save("grove")
if __name__=='__main__':bristles();village()
