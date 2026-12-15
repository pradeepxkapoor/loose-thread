"""A gallop painted in braided cords. Each limb has a separate phased path."""
from draw import *
from hare import curve,blend
A=0xffedb3;B=0xffb849;C=0x07998d;D=0xff4551;E=0x621b36;F=0x123551;GOLD=0xf38721;INK=0x08142b;WHITE=0xfff8eb
W,H=1440,900
def trace(p,n=8):
    z=np.array([p[0],*p,p[-1]],float)
    a,b,c,d=z[:-3],z[1:-2],z[2:-1],z[3:]
    j=np.arange(n)[:,None,None]/n
    u=b+.5*(c-a+(2*a-5*b+4*c-d+(3*b-a-3*c+d)*j)*j)*j
    return np.vstack([u.transpose(1,0,2).reshape(-1,2),z[-1]])
def braid(s,pts,sz,c,tip=False,marks=True):
    z=trace(pts)
    v=np.gradient(z,axis=0)
    ll=np.linalg.norm(v,axis=1)
    v/=np.maximum(ll,1e-5)[:,None]
    normal=np.stack([-v[:,1],v[:,0]],axis=1)
    width=(sz*np.sin(np.linspace(0,pi,len(z)))**.66 if not tip else np.full(len(z),sz))
    dark=mixc(c,INK,.38);mid=mixc(c,WHITE,.45)
    for sc,pigment,slide in [(1.21,INK,0),(1.,dark,0),(.78,c,.035),(.19,mid,.234)]:
        r=z+slide*normal*width[:,None];m=normal*(width*sc*.5)[:,None]
        s.fill(list(map(tuple,np.vstack([r-m,(r+m)[::-1]]))),pigment)
    if marks:
        for j in range(2,len(z)-1,2):
            k=width[j]*.37
            s.line([tuple(z[j]+normal[j]*k-v[j]*k),tuple(z[j]),tuple(z[j]-normal[j]*k-v[j]*k)],WHITE,1.7,.53)
    if tip:
        s.at(*z[-1],atan2(v[-1,1],v[-1,0])*180/pi,sz/16)
        s.rect(-15,-11,38,22,INK)
        s.rect(-14,-9,35,18,gradient((0,-9),(0,8),[GOLD,WHITE,0xae5330,B]))
        s.rect(-9,-9,2,18,INK);s.rect(-5,-9,2,18,INK)
        s.end()
def hoof(s,a,b,c):
    h=atan2(b[1]-a[1],b[0]-a[0])
    s.at(*b,h*180/pi-90)
    s.fill([(-21,3),(-14,-15),(10,-19),(33,23),(-21,19)],INK)
    s.fill([(-19,0),(-12,-12),(9,-16),(28,17),(-16,14)],c)
    s.line([(-17,7),(21,10)],B,3)
    s.end()
def leg(s,a,xyz,far,front):
    joints=[a,*[tuple(xyz[i:i+2]) for i in range(0,8,2)]]
    z=trace(joints)
    w0=np.interp(np.arange(len(z)),[0,4,8,12,16,22,24,27,32],[170,139,84 if front else 109,60,46,24,36,22,32])
    if far:w0*=.82
    for col,width in [(INK,w0+7),(F if far else E,w0)]:
        s.stroke(z.tolist(),col,width)
    for j in range(4):
        pp=[(x+(j/3-.5)*w*.66,y) for (x,y),w in zip(z[::4],w0[::4])]
        braid(s,pp,8 if far else 12,[C,F,B,C][j] if far else [D,B,A,D][j],False,False)
    for p0,r in [(joints[2],22),(joints[3],14)]:
        s.dot(*p0,r,INK)
        s.dot(*p0,r-3,B)
        s.dot(*p0,r-8,E)
    hoof(s,joints[-2],joints[-1],C if far else D)
def draw(s,t):
    rng.seed(281)
    a=2*pi*t
    hip=(530+24*sin(a+.21),390-45*sin(a+.36))
    withers=(864+23*sin(a-.32),386-54*sin(a-.67))
    hx,hy=hip;cx,cy=withers
    head=(1090+37*sin(a+.4),cy-197-31*cos(a-.69))
    dx,dy=head
    # Stifle, hock, fetlock, hoof at seven points through the stride
    hind=[(631,538,489,689,427,786,471,820),
          (513,524,359,582,274,666,263,718),
          (467,460,279,424,153,489,108,534),
          (466,519,292,447,188,483,135,494),
          (591,558,448,627,355,678,347,733),
          (687,570,597,682,672,758,739,761),
          (697,575,624,696,708,792,764,826)]
    lead=[(830,527,930,540,881,653,879,702),
          (928,454,1062,428,1046,533,1031,573),
          (977,445,1130,436,1251,503,1308,502),
          (961,503,1113,534,1236,611,1293,619),
          (895,543,1002,661,1090,782,1142,811),
          (806,547,843,665,840,791,877,821),
          (771,542,757,624,684,724,665,765)]
    leg(s,hip,curve(hind,t+.062),True,False)
    leg(s,withers,curve(lead,t+.083),True,True)
    # Loose shoe laces, individually braided and tipped.
    for j in range(23):
        k=j/22
        ln=U(228,447)
        p=[]
        for l in range(10):
            f=l/9
            x=hx-96-f*ln+.08*ln*sin(f*pi*2+k*2+a)*f
            y=hy-48+77*k+(k-.68)*296*f+sin(3.53*f+a+3.06*k)*71*f+86*sin(1.78*pi*f+a-.51)*f
            p.append((x,y))
        braid(s,p,U(5,18),pick([C,C,A,D,B,D,F]),j%5==2,j%2==0)
    # Drape the long lines of the barrel from croup to breast.
    silhouette=[(hx-118,hy+48),(hx-194,hy-130,hx-15,hy-182,hx+138,hy-130),
     (hx+262,hy-96,cx-54,cy-179,cx+8,cy-143),
     (cx+39,cy-194,dx-84,dy-112,dx+28,dy-61),
     (dx+111,dy+22,dx-43,dy+73,dx-87,dy+216),
     (cx+109,cy+128,cx+41,cy+139,cx-38,cy+139),
     (cx-201,cy+138,hx+157,hy+65,hx+25,hy+103),
     (hx-46,hy+117,hx-99,hy+77,hx-118,hy+48)]
    s.fill(silhouette,INK)
    for j in range(19):
        f=j/18
        p=[(hx-106+153*f,hy+40),(hx-72+123*f,hy-119+197*f),(hx+50,hy-129+204*f),
            (hx+201,hy-99+198*f),(cx-28,cy-137+253*f),(cx+60+12*f,cy-162+276*f),(dx-37,dy-42+155*f),(dx+36,dy)]
        braid(s,p,17.5,pick([D,D,E,B,B,A,C,C,F]),False,j%2==0)
    for j in range(6):
        off=14*j
        braid(s,[(cx-60+off,cy-146),(cx-77+off,cy-60),(cx-101+off,cy+27),(cx-79+off,cy+127)],12,[A,B,D,C,B,A][j])
    for j in range(25):
        f=j/24
        ln=U(96,251)
        xx=dx-5-f*189; yy=dy-41+f*f*(cy-dy-67)
        p=[]
        for i in range(9):
            u=i/8
            p.append((xx-ln*u,yy-44*sin(u*3.7)-39*u*cos(6.7*u+a+f*3.94)+u*43*(f-.64)))
        braid(s,p,U(7,17),pick([C,D,D,B,A,C,F]),j%9==2,j%3==0)
    leg(s,withers,curve(lead,t-.066),False,True)
    leg(s,hip,curve(hind,t-.076),False,False)
    # Wishbone folds carrying the joints
    for j in range(12):
        f=j/12
        braid(s,[(hx-96+f*12,hy+78),(hx-123+f*66,hy-18),(hx-6,hy-117+119*f),(hx+120-40*f,hy-33),(hx+79,hy+68)],12.,[C,D,D,B,A,D][j%6],False,True)
    for j in range(8):
        f=j/7
        braid(s,[(cx+90,cy+52),(cx-43+63*f,cy+2),(cx+20+70*f,cy-87),(dx-64,dy+37),(dx+55,dy+55)],14.,[B,A,D,E,C,B,A,C][j])
    # Profile. Cheek, eye, reins, ears and soft muzzle.
    s.at(dx,dy,-7+11*sin(a-1.))
    for j in range(2):
        s.at(29*j,-30,-34+38*j+.7*sin(a))
        p=[(-14,15),(-17,-26,-12,-66,6,-88),(24,-59,40,-14,21,16)]
        s.fill(p,INK);s.line(p,A,3)
        s.fill([(-4,7),(-8,-41,3,-72),(18,-35,10,0)],D)
        s.end()
    z=[(-41,-28),(-18,-55,44,-56,85,-13),(114,19,117,41,152,77),(169,96,202,125,178,158),(159,180,115,166,114,141),(109,132,83,135,27,94),(-17,116,-78,81,-63,32)]
    s.fill(z,INK);s.line(z,B,6)
    for j in range(10):
        f=j/9
        braid(s,[(-40,1),(1,-37+117*f),(73,-11+102*f),(114,51+71*f),(176-40*f,131+16*f)],15.,[A,A,D,B,D,D,E,C,C,B][j])
    for i in range(3):
        s.oval(10,43,52-12*i,61-12*i,[D,B,E][i],1,8)
    s.oval(63,22,19,12,INK);s.dot(69,18,4,WHITE);s.dot(55,25,2,B)
    s.line([(29,15),(64,-9,79,6)],A,5)
    s.oval(162,119,11,8,INK);s.line([(154,110),(170,104,176,119)],A,4)
    s.line([(116,138),(147,158,170,147)],INK,5)
    s.line([(102,132),(114,87,143,69)],A,8)
    s.line([(27,-46),(4,-12,-3,48),(-23,112,-60,114)],C,11)
    s.dot(-3,46,17,B);s.dot(-3,46,8,INK);s.dot(-4,46,5,WHITE)
    s.end()
def book(n=40):
    s=Sheet(W*8,H*5)
    for j in range(n):
        s.at(j%8*W,j//8*H)
        s.c.clipRect(sk.Rect.MakeXYWH(0,0,W,H))
        draw(s,j/n);s.end()
    s.save('mustang')
if __name__=='__main__':book()
