"""Crewel embroidery garden on three planes."""
from draw import *
iv=0xffdf9a;jon=0xe7aa41;bronze=0xa96631;salmon=0xfe7553;ox=0x88213f;red=0xe52d3b
leaf1=0x199194;leaf2=0x82be94;leaf3=0x235367;leaf4=0x497785
navy=0x12253c;cream=0xfff1c2
def leaf(s,x,y,a,k,shade=None,thin=1):
    s.at(x,y,a,k*thin,k)
    left,right,middle=shade or pick([(leaf3,leaf1,0x9dc697),(0x16797d,0x80b886,iv),(0x9da75f,0xd3ba5f,iv),(0x0d5261,0x1b7e7c,0x85d799)])
    s.fill([(0,2),(-59,-61,-45,-108,32,-161),(-3,-95,-10,-66,0,2)],left)
    s.fill([(0,2),(-10,-64,-4,-95,32,-161),(63,-82,56,-60,0,2)],right)
    s.line([(0,4),(-12,-65,2,-99,31,-160)],middle,3.35)
    for i in range(7):
        v=i/7;y=-19-v*95
        x=16*v*v-5;w=sin((i+.8)*pi/8)
        s.line([(x,y),(x-23*w,y-31*w)],middle,2.5,.67)
        s.line([(x,y),(x+36*w,y-31*w)],middle,2.3,.74)
    s.end()
def rosette(s,x,y,k,n=11,a=0,palette=None):
    s.at(x,y,a,k)
    la,lb,lc,ld=palette or pick([(red,ox,salmon,iv),(iv,0xf99b52,cream,0xfff5cc),(0x277e99,0x213760,0x74b7b9,iv),(0xef8323,0xaa3437,jon,cream)])
    for j in range(n):
        s.at(0,0,j*360/n,11/n,1)
        s.fill([(-1,4),(-44,-47,-39,-89,-11,-112),(0,-124,12,-106),(50,-71,19,-28,-1,4)],lb)
        s.fill([(-1,-18),(-42,-52,-26,-96,-10,-106),(4,-112,28,-83,23,-69),(27,-45,3,-27,-1,-18)],la)
        s.line([(2,-31),(-10,-72,-8,-91)],lc,5)
        s.line([(9,-49),(12,-64,7,-81)],lc,3.5)
        s.dot(-1,-96,3.8,ld)
        s.end()
    for j in range(n):
        s.at(0,0,(j+.5)*360/n)
        s.line([(0,-29),(-2,-64,0,-96)],ld,3)
        s.dot(0,-100,6.5,ld)
        s.end()
    s.dot(0,0,36,ox);s.dot(0,0,33,jon);s.dot(0,0,23,navy)
    for j in range(12):
        s.dot(28*cos(j*pi/6),28*sin(j*pi/6),3.2,cream)
    s.dot(0,0,13,lc);s.dot(0,0,8,ld)
    s.end()
def bud(s,x,y,angle,k,red1=red):
    s.at(x,y,angle,k)
    s.fill([(0,0),(-50,-98,-19,-134,0,-167),(25,-125,58,-77,0,0)],salmon)
    s.line([(0,-13),(8,-101,0,-153)],iv,5)
    for m in [-1,1]:
        s.at(0,0,0,m,1)
        s.fill([(-12,2),(-31,-25,-38,-82,62,-120),(32,-51,93,-18,0,2)],ox)
        s.fill([(1,-8),(-8,-50,4,-77,56,-109),(37,-57,78,-31,1,-8)],red1)
        s.line([(4,-22),(24,-40,39,-80)],salmon,5)
        s.line([(11,-45),(28,-80,50,-103)],iv,3)
        s.fill([(-6,9),(40,22,68,-15,77,-46),(55,-19,7,-25,-6,9)],leaf2)
        s.line([(-2,5),(41,1,71,-37)],iv,3)
        s.end()
    s.dot(0,2,9,jon)
    s.end()
def twig(s,x,y,a,k):
    s.at(x,y,a,k)
    s.line([(0,0),(27,-38,-85,-136,-2,-266)],leaf1,8)
    for i in range(5):
        for m in [-1,1]:
            xx=-36*sin(i*.59); y=-28-i*41
            s.at(xx,y,0,m,1);leaf(s,0,0,58-i*6,.74-i*.051);s.end()
    bud(s,1,-263,29,.664,pick([red,red,jon,0x36798a]))
    s.end()
def spark(s,x,y,k,color):
    s.at(x,y,0,k)
    for j in range(4):
        s.at(0,0,j*45)
        s.oval(0,0,4 if j%2==0 else 3,26 if j%2==0 else 16,color)
        s.end()
    s.dot(0,0,4,cream)
    s.end()
def canopy():
    s=Sheet(2400,1350,1.5)
    for m in [1,-1]:
        s.at(0 if m==1 else 2400,0,0,m,1)
        # Gesture carried around the hare in an oval.
        for j in range(4):
            x=j*14
            s.line([(1213,86+x),(558,53+x,351+x,352,378+x,732),(406+x,1114,909,1317-x,1202,1273-x)],(0x472531,bronze,jon,bronze)[j], [9,3,6,3][j])
        for i in range(38):
            a=(i+.5)/38*pi
            x=1200-766*sin(a);y=681+535*cos(a)
            s.dot(x,y,5,jon)
            if i%4==1:s.dot(x,y,8,iv)
        for x,y,a,k in [(490,996,-31,1.6),(112,995,9,1.14),(988,81,132,1.16),(172,750,72,1.53),(673,176,-132,1.04),(837,1242,-64,1.34),(1120,1307,42,1.14),(612,286,-72,.97),(267,1161,68,1.18),(476,993,37,1.02),(284,347,-38,1.18)]:
            twig(s,x,y,a,k)
        for x,y,k,n,p in [(284,266,1.61,13,0),(460,532,1.01,9,1),(698,126,1.02,9,2),(132,697,1.24,15,2),(609,1054,1.13,11,3),(1020,1235,.81,8,0),(1132,132,.37,8,1),(101,1068,1.36,13,1),(412,923,.78,8,0)]:
            rosette(s,x,y,k,n,15,[(red,ox,salmon,iv),(iv,bronze,cream,0xfffacb),(0x2c81a5,0x28385c,0x92cbbd,iv),(salmon,ox,jon,cream)][p])
        for i in range(237):
            x=U(13,1190);y=U(22,1324)
            r=hypot((x-1200)/707,(y-657)/473)
            if r<.75 or (x<590 and R()<.79):continue
            if R()<.14:spark(s,x,y,U(.4,1.06),jon)
            else:s.dot(x,y,U(1.5,4.1),pick([iv,jon,bronze]))
        s.end()
    rosette(s,1200,96,.614,9,0,(red,ox,salmon,iv))
    s.save('bloom')
    s=Sheet(2400,1350,1.5)
    for m in [1,-1]:
        s.at(0 if m==1 else 2400,0,0,m,1)
        for i in range(10):
            x=i*118+61
            y=1358-.00023*(1041-x)**2
            twig(s,x,1459,U(-28,27),.69+.76*(1-i/11))
            if i%3==1:rosette(s,x,y,.83+(1-i/10)*.9,13,6)
            else:bud(s,x,y+47,U(-42,19),U(.55,.89))
        s.end()
    rosette(s,1200,1326,1.03,13,4,(iv,bronze,cream,iv))
    s.save('trim')
if __name__=='__main__':canopy()
