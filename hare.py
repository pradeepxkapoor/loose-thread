"""Jointed hare. Forty anticipation poses and one full forty-pose run."""
from draw import *
W,H=1120,760
wine=0x59203c;dark=0x31203c;red=0xe92627;peach=0xfa855a
clay=0xda7651;gold=0xe7a745;yellow=0xffdc7a;milk=0xfff0bc;white=0xfffaee;blue=0x24526d
def deco(s,x,y,a,size,c,cc):
    s.at(x,y,a,size)
    for j in range(8):
        s.at(0,0,45*j)
        s.oval(0,12,4.6,11,c)
        s.end()
    s.dot(0,0,7,cc);s.dot(-1,-1,3,white)
    s.end()
def blend(a,b,w):
    return tuple(x+(y-x)*w for x,y in zip(a,b))
def curve(k,t):
    n=len(k)
    i=floor(t*n)
    v=t*n-i
    a,b,c,d=[np.array(k[j%n]) for j in range(i-1,i+3)]
    return tuple(b+.5*(c-a+(2*a-5*b+4*c-d+(3*b-a-3*c+d)*v)*v)*v)
def smooth(x):
    x=min(1.,max(0.,x))
    return x*x*(3-2*x)
def rotpoint(x,y,r):
    return (cos(r)*x-sin(r)*y,sin(r)*x+cos(r)*y)
def leg(s,root,knee,ankle,foot,front,far):
    inner=(milk if far else white)
    line=(clay if far else gold)
    base=clay if far else gold
    wide=84 if front else 132
    def bones(c,w,a,b,e):
        s.stroke([root,blend(root,knee,.48),knee,blend(knee,ankle,.6),ankle],c,[w*1.36,w*1.16,w*.81,a,b])
        s.dot(*ankle,b*.5,c);s.dot(*knee,w*.41,c)
        s.stroke([ankle,blend(ankle,foot,.7),foot],c,[b,e*1.16,e])
        s.dot(*foot,e*.5,c)
    inc=10
    bones(wine,wide+inc,59,44,49)
    bones(base,wide,48,34,39)
    bones(inner,wide*.89,39,26,32)
    mid=blend(ankle,foot,.56)
    s.line([(knee[0],knee[1]),blend(knee,ankle,.81)],line,3)
    for j in [.7,.82,.94]:
        x,y=blend(ankle,foot,j)
        a=atan2(foot[1]-ankle[1],foot[0]-ankle[0])
        s.at(x,y,a*180/pi);s.line([(-2,13),(3,3,0,-1)],clay,2.4);s.end()
def pose(s,k):
    rng.seed(12023)
    if k<40:
        u=k/40
        awake=smooth((u-.21)/.44)
        run=smooth((u-.74)/.26)
        bounce=6*sin(u*2*pi)
        ear=1-awake
        blink=1-awake+.96*exp(-((u-.66)*24)**2)
        t=0.
    else:
        t=(k-40)/40
        run=awake=1
        u=1;bounce=0;ear=blink=0
    a=t*2*pi
    body=curve([(403,421,627,368,753,251),(356,361,650,304,792,232),(315,355,655,351,797,292),(356,373,637,416,775,325),(428,404,590,404,727,282),(459,416,602,389,732,258)],t)
    hip=blend((430,476-22*awake+bounce),body[:2],run)
    chest=blend((608,480-56*awake+bounce),body[2:4],run)
    head=blend((734,477-178*awake+bounce),body[4:],run)
    hx,hy=hip;cx,cy=chest;dx,dy=head
    bend=-.12*sin(a)
    far=curve([(343,566,204,604,232,648),(288,461,155,450,82,474),(259,425,138,353,62,359),(367,478,248,543,209,602),(526,495,432,569,497,627),(522,513,466,615,585,634),(448,556,379,636,468,634)],t+.067)
    farf=curve([(600,459,663,488,649,549),(674,365,763,364,805,422),(770,383,898,373,971,399),(754,455,861,556,933,578),(643,491,693,619,771,637),(554,493,502,611,566,633),(529,453,472,548,488,612)],t+.063)
    back=curve([(402,533,305,630,380,649),(311,456,170,510,98,533),(271,426,146,423,72,456),(339,471,231,501,164,544),(467,520,356,574,416,630),(572,513,477,613,576,635),(495,513,426,644,543,644)],t-.07)
    fore=curve([(584,464,617,500,597,560),(659,397,741,413,780,488),(741,391,883,410,967,421),(757,457,886,496,972,531),(701,519,798,631,886,639),(615,517,585,639,682,640),(540,481,483,570,507,632)],t-.099)
    for j,(root,leginfo) in enumerate([(hip,far),(chest,farf)]):
        phase=[(468,550,350,628,544,626),(645,533,717,627,822,626)][j]
        b=blend(phase,leginfo,run)
        leg(s,root,b[:2],b[2:4],b[4:],j,True)
    # Scut and arching back.
    s.at(hx-125,hy-16,-14-26*run+9*sin(a),1.02)
    tail=[(39,-4),(-35,-129,-134,-87,-107,-16),(-96,22,-35,61,30,42)]
    s.fill(tail,milk);s.line(tail,clay,5,1,True)
    for j in range(10):s.line([(-88+j*3,-43-j*2),(-98+j*4,-20,-63+j*4,11)],gold,3)
    s.end()
    body=[(hx-137,hy+37),(hx-177,hy-55,hx-74,hy-159,hx+35,hy-155),
          (hx+174,hy-158,cx+14,cy-103,dx-68,dy-46),
          (dx-18,dy+32,dx-23,dy+107),
          (cx+98,cy+65,cx+53,cy+115,cx-29,cy+108),
          (cx-110,cy+111,hx+128,hy+67,hx+56,hy+104),
          (hx-35,hy+155,hx-119,hy+119,hx-137,hy+37)]
    s.fill(body,gradient((cx,cy-117),(cx,cy+98),[white,milk,0xffbf68,clay]))
    s.line(body,wine,6,1,True);s.line(body[:3],gold,5)
    # Flecks of thread flowing along the spine.
    for j in range(59):
        f=U(0,1);g=U(0,1)
        x,y=blend(hip,chest,f)
        y+=g*109-104+f*36
        s.line([(x-9,y),(x+7,y+3,x+20,y-5)],pick([clay,gold,white,white]),U(1.6,4.6),.91)
    b=blend((488,539,361,631,534,631),back,run)
    leg(s,hip,b[:2],b[2:4],b[4:],False,False)
    s.at(hx,hy,8+run*12*sin(a+.3))
    h=[(-106,61),(-154,-21,-109,-122,-11,-118),(92,-117,128,-21,104,54),(97,73,76,94,37,102)]
    s.fill(h,gradient((0,-116),(0,127),[white,milk,0xf9b955]));s.line(h,clay,4)
    s.line([(-83,43),(-133,-71,17,-148,72,-47)],gold,4)
    # Embroidered rosette on the haunch.
    deco(s,-13,-9,-21,1.64,red,0x286672)
    for j in range(3):
        s.at(-13,-9,120*j-20)
        s.line([(0,-43),(22,-61,15,-82)],blue,4)
        s.oval(6,-67,6,14,0x238887)
        s.oval(21,-59,5,12,0x2a6e73)
        s.dot(12,-83,5,red)
        s.end()
    s.end()
    b=blend((619,543,650,631,751,633),fore,run)
    leg(s,chest,b[:2],b[2:4],b[4:],True,False)
    s.at(*chest)
    shoulder=[(67,-82),(59,-19,88,26,5,51),(-71,78,-89,0,-80,-15)]
    s.fill(shoulder,milk);s.line(shoulder,clay,3)
    for j in range(4):s.line([(-76+17*j,6),(-61+18*j,39,-45+19*j,39)],gold,4)
    s.end()
    s.at(dx,dy,ear*10+run*(4+8*sin(a+.86)))
    for j in range(2):
        angle=blend((53-30*j-28*ear+9*sin(u*16.+j),),(14-15*j+8*sin(a+2.2*j),),run)[0]
        s.at(-37-28*j,-68+j*35,angle, .89+.22*run if j==0 else 1.+.19*run,1.)
        earline=[(11,-4),(-41,-39,-173,-59,-237,-9),(-288,30,-170,51,-109,44),(-74,40,-17,27,7,27)]
        s.fill(earline,white);s.line(earline,wine,5,1,True)
        s.fill([(-11,1),(-104,-32,-197,-21,-231,2),(-202,26,-132,40,-11,1)],peach)
        s.line([(-17,1),(-95,-2,-107,17,-209,6)],red,6)
        for v in range(12):s.line([(-65-12*v,8),(-75-12*v,18)],milk,2.8)
        s.end()
    face=[(-93,-19),(-71,-99,6,-115,59,-53),(85,-23,95,-19,109,6),(124,40,74,67,28,69),(-27,76,-101,49,-93,-19)]
    s.fill(face,gradient((0,-75),(0,78),[white,0xffefcb,0xffcb74]))
    s.line(face,wine,4.6,1,True)
    s.oval(63,35,39,19,white)
    s.oval(-29,13,26,14,peach,.82)
    for j in range(4):s.line([(-54+j*11,20),(-40+j*11,8)],milk,2)
    s.dot(107,11,10,wine);s.dot(105,8,5,red)
    s.line([(103,14),(96,36,79,38),(70,38,68,34)],wine,3)
    s.line([(94,25),(94,31,102,35)],wine,2)
    if blink<.78:
        s.at(22,-22,-12,1,1-blink*.83)
        s.oval(0,0,20,23,clay)
        s.oval(0,0,16,20,wine)
        s.oval(2,-1,13,17,0x11152b)
        s.dot(7,-9,5,white);s.dot(-4,11,2.4,yellow)
        s.end()
    else:
        s.line([(4,-24),(18,-7,39,-17)],wine,5)
        s.line([(10,-18),(1,-15)],wine,3)
    s.line([(-5,-49),(14,-64,33,-56)],gold,4)
    for j in range(4):
        s.line([(56+3*j,26+j*5),(67,37+j*9,113+j*15,14+25*j)],milk,2.8)
    s.end()
if __name__=='__main__':
    s=Sheet(W*10,H*8)
    for i in range(80):
        s.at(i%10*W,i//10*H)
        pose(s,i)
        s.end()
    s.save('runner')
