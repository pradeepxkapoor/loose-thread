"""Architectural prints for the cardboard city. The atlas has 16 individually painted elevations."""
from draw import *
ink=0x192e54;sea=0x0a6a78;duck=0x41bdad;verm=0xec303b;melon=0xfc6f52
rose=0xf8a9a7;indigo=0x154480;milk=0xfff6d3;sun=0xffbe34;tile=0xb0244b; gold=0xfe8b2c
pal=[(verm,ink,milk),(milk,sea,melon),(duck,indigo,milk),(sun,verm,milk),
     (rose,verm,ink),(indigo,milk,duck),(melon,sea,milk),(milk,verm,sun),
     (sea,sun,milk),(sun,ink,rose),(milk,indigo,sea),(verm,rose,sun),
     (duck,milk,ink),(ink,duck,sun),(milk,melon,sea),(verm,milk,sun)]
def blossom(s,x,y,r,a,b):
    s.at(x,y,7,r/10)
    for i in range(8):
        s.at(0,0,45*i);s.oval(0,5,2.68,5.5,a);s.end()
    s.dot(0,0,3.6,b);s.end()
def dial(s,x,y,r):
    for k,c in [(1,ink),(.94,sun),(.91,verm),(.83,milk),(.776,sea),(.75,milk)]:s.dot(x,y,k*r,c)
    for j in range(60):
        s.at(x,y,j*6)
        if j%5==0:
            s.fill([(0,.72*r),(-.046*r,.658*r),(0,.551*r),(.046*r,.658*r)],ink)
            s.dot(0,.873*r,.02*r,milk)
        else:s.dot(0,.69*r,.012*r,tile)
        s.end()
    for a,b in [(117,.445),(224,.591)]:
        s.at(x,y,a)
        s.fill([(-3,-10),(-1,r*b*.71),(-6,r*b*.8),(0,r*b),(6,r*b*.8),(1,r*b*.71),(3,-10)],ink)
        s.end()
    s.dot(x,y,r*.083,verm);s.dot(x,y,r*.04,sun)
def surround(s,x,y,w,h,a,b):
    s.dot(x,y-h*.5,w*.5,a)
    s.rect(x-w*.5,y-h*.5,w,h,a)
    s.rect(x-w*.5+4,y-h*.5,w-8,h-4,b)
    s.dot(x,y-h*.5,w*.5-4,b)
def block(s,i):
    base,edge,trim=pal[i]
    light=mixc(base,milk,.25);shadow=mixc(base,ink,.175)
    s.rect(0,0,256,256,base)
    for j in range(260):
        x=U(2,251);y=U(3,249)
        s.rect(x,y,U(1,9),U(1,5),pick([shadow,light]),U(.13,.7))
    for x in [6,250]:
        s.rect(x-4,0,8,256,edge)
        s.rect(x-5,0,2,256,trim)
        for a in range(0,260,20):
            s.fill([(x-5,a+6),(x,a),(x+5,a+6),(x,a+12)],trim)
    s.rect(1,0,254,19,edge)
    s.rect(1,19,254,5,trim)
    for x in range(10,249,16):
        s.oval(x,14,8,9,trim)
        s.dot(x,14,4,base)
    s.rect(0,243,256,13,edge)
    s.rect(0,239,256,4,trim)
    if i==15:
        dial(s,128,130,97)
        for x in [36,220]:
            for y in [46,218]:blossom(s,x,y,13,sun,ink)
        return
    count=2+i%2
    pitch=222/count
    for j in range(count):
        x=17+pitch*(j+.5)
        for k in range(1 if i in (8,9,12) else 2):
            y=140 if i in (8,9,12) else 85+107*k
            scale=1.88 if i in (8,9,12) else 1.
            s.at(x,y,0,pitch/80,scale)
            if k==1 and j==1 and count==3:
                surround(s,0,18,49,66,trim,ink)
                s.rect(-17,-8,34,64,edge);s.rect(-2,-8,4,64,trim);s.dot(5,20,2.7,sun)
                s.end();continue
            surround(s,0,0,44,47,trim,ink)
            c=pick([sun,milk,duck,milk,melon,sun,0xffdf64])
            s.rect(-14,-21,28,39,c)
            s.dot(0,-21,14,c)
            s.rect(-1,-36,2,54,ink);s.rect(-15,-16,30,2,ink)
            s.rect(-15,4,30,2,ink);s.rect(-25,21,50,6,shadow);s.rect(-24,20,48,4,trim)
            if i%3==0:
                for sign in [-1,1]:
                    s.rect(26*sign-4,-20,8,42,edge)
                    for r in range(-18,20,6):s.rect(26*sign-3,r,6,1.6,trim)
            if (i+k)%3==1:
                s.rect(-24,15,48,11,edge)
                for a in range(-3,4):
                    s.oval(a*6,14,6,U(4,9),sea)
                    s.dot(a*6,8+U(-1,4),U(2,4),pick([milk,sun,verm,rose]))
            s.end()
    if i in (8,9,12):return
    s.rect(12,120,232,10,shadow)
    s.rect(14,119,228,4,trim)
    if i%4==2:
        for x in range(22,241,8):s.rect(x,97,2,21,edge)
        s.rect(13,96,230,4,edge)
    if i%3==0:
        for x in range(29,236,33):blossom(s,x,130,8,trim,verm)
    elif i in (1,5,7,11):
        for x in range(12,244,12):
            c=milk if (x//12)%2 else verm
            s.rect(x,133,12,11,c)
            s.oval(x+6,144,6,6,c)
if __name__=='__main__':
    s=Sheet(1024,1024,2)
    for i in range(16):
        s.at((i%4)*256,(i//4)*256)
        s.c.clipRect(sk.Rect.MakeWH(256,256));block(s,i);s.end()
    s.save('facade')
