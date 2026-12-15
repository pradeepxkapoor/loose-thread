"""A narrow gauge train on a washing line, with parallax streets in indexed color."""
from draw import rng
from PIL import Image,ImageDraw
from math import *
R=rng.randrange;pick=rng.choice
def sheet(w,h):
    global im,g
    im=Image.new('RGBA',(w,h))
    g=ImageDraw.Draw(im)
def rect(x,y,w,h,c):
    if w>0 and h>0:g.rectangle((x,y,x+w-1,y+h-1),'#'+c)
def poly(pts,c):g.polygon(pts,'#'+c)
def line(pts,c,w=1):g.line(pts,'#'+c,w)
def cir(x,y,r,c):g.ellipse((x-r,y-r,x+r,y+r),'#'+c)
def save(n):im.save('art/'+n+'.png')
o='321940';off='553352';dark='273757';plum='94264b';scarlet='ea353f';red='c3223c'
sun='ffab37';yel='ffe66f';gold='dd6520';milk='ffffd7';peach='ffb166';rose='f48564'
jade='0a696f';mint='68c6a9';leaf='53964e';grass='a7c752';blue='366c95'
def roof(x,y,w,h,light,mid,shade,delta=0):
    # Gable end, individual tiles, bargeboards.
    xmid=x+w//2+delta
    poly([(x,y),(xmid,y-h),(x+w,y)],mid)
    poly([(x,y),(xmid,y-h),(xmid,y)],shade)
    for i in range(0,h-3,3):
        t=i*w//(2*h)+1
        line([(x+t,y-i),(x+w-t,y-i)],shade)
        for j in range(x+t+1,x+w-t,4):
            rect(j,y-i-1,3,1,pick([light,mid,mid,mid]))
    line([(x-2,y+1),(xmid,y-h),(x+w+2,y+1)],off,3)
    line([(xmid,y-h-1),(x+w+2,y-1)],light,2)
    line([(x-1,y-1),(xmid,y-h-1)],mid)
def planter(x,y,w):
    rect(x,y,w,4,plum);rect(x,y,w,2,rose)
    for i in range(w*2):
        xx=R(x-2,x+w+1);yy=y-R(1,6)
        cir(xx,yy,R(1,3),pick([jade,leaf,leaf,grass,mint]))
        if R(2):rect(xx,yy-2,2,2,pick([milk,scarlet,red,yel]))
def facade(x,y,w,h):
    palette=pick([('fee491','ffae57','ce6045'),('fef5b5','f9b67f','d56764'),('72d9c9','32a7a7','366088'),('ff926a','dd5b51','b4495a'),('ffdfb0','ed9280','c35c60'),('ffd95a','f3942f','ad5035')])
    lit,main,deep=palette
    top=pick([(rose,red,plum),(sun,'cc4933','872640'),(mint,jade,dark)])
    dx=w//3
    rect(x-1,y,w+2,h,off)
    rect(x,y,w,h,main);rect(x,y,dx,h,deep)
    rect(x+dx,y,3,h,lit);rect(x+w-2,y,2,h,lit)
    for j in range(h*w//126):
        rect(x+R(2,w-5),y+R(h),R(2,6),1,pick([deep,lit,main]))
    r=R(w//5,w//2)
    if R(3):
        xc=x+R(3,w-11)
        rect(xc,y-r-12,9,r+15,off);rect(xc+1,y-r-11,6,r+11,deep)
        rect(xc+5,y-r-11,2,r+11,lit)
        rect(xc-1,y-r-12,11,3,plum);rect(xc,y-r-13,11,1,yel)
    if R(4)==1:
        rect(x-2,y-5,w+5,7,top[2])
        rect(x-1,y-5,w+4,3,top[0])
        for l in range(1,w,3):
            rect(x+l,y-19,1,14,off)
        rect(x,y-18,w,2,deep)
        planter(x+w//3,y-9,w//3)
    else:
        roof(x-3,y,w+5,r,*top)
    rect(x,y+2,w,3,deep);rect(x-3,y,w+6,2,off)
    for i in range(x+3,x+w,7):
        rect(i,y+2,2,5,off)
    z=R(29,37)
    for j in range(y+11,280,z):
        for xp in range(x+6,x+w-11,18):
            rect(xp-1,j-1,12,17,lit)
            rect(xp,j,10,16,off)
            rect(xp+2,j+2,6,14,pick([sun,milk,mint,blue,yel,rose,plum,off]))
            rect(xp+1,j+6,8,1,off);rect(xp+5,j+1,1,14,off)
            rect(xp-3,j+15,16,2,deep)
            if R(3)==2:planter(xp-4,j+15,17)
        if R(3)==0:
            rect(x-1,j+19,w+3,2,off);rect(x,j+21,w,2,deep)
            for l in range(x+1,x+w-1,3):
                rect(l,j+10,1,10,dark)
            rect(x,j+9,w,1,o)
def town():
    sheet(1800,270)
    x=-3
    while x<1800:
        w=R(31,74); y=round(148+44*sin(x*.014))+R(-26,26)
        facade(x,y,w,271-y)
        x+=w
    save("roofs")
    sheet(1060,270)
    for j in range(2):
        x=0
        while x<1060:
            y=int(107+24*cos(x*.024+2.2)+31*j)+R(-21,21)
            w=R(11,36)
            if R(9)==1:y-=39;w=17
            shade,lit=(('c56a70','ffbc84'),('8e4d75','ef946f'))[j]
            rect(x,y,w,150,lit);rect(x,y,w//2,150,shade)
            poly([(x-2,y),(x+w//2,y-R(6,18)),(x+w+2,y)],shade)
            for z in range(x+1,x+w-1,4):
                for u in range(y+2,y+129,7):
                    rect(z,u,2,4,pick([shade,lit,shade,yel]))
            x+=w
    save("farcity")
    sheet(1330,270)
    for x,y,w in [(52,176,114),(637,189,128),(1211,126,148),(408,255,89),(837,242,138)]:
        facade(x,y,w,276-y)
    save("veranda")
def train():
    sheet(160,86)
    # Cab
    rect(12,13,51,56,o)
    rect(14,13,47,49,plum);rect(17,13,42,46,scarlet)
    rect(7,9,59,7,o);rect(10,7,53,4,jade)
    rect(9,6,55,2,mint);rect(9,12,56,2,sun)
    for x in [21,41]:
        rect(x,19,15,22,o);rect(x+1,20,13,20,dark)
        rect(x+2,21,12,15,blue);rect(x+3,22,10,12,mint)
        line([(x+2,31),(x+10,22),(x+13,22),(x+2,34)],milk)
        rect(x+6,19,2,20,off)
    rect(12,43,50,2,sun);rect(12,46,50,1,yel);rect(15,54,45,5,red)
    for j in [18,56]:
        rect(j,16,2,44,sun)
    cir(36,53,6,plum);cir(36,52,5,sun);cir(36,52,3,scarlet)
    # Steam domes, stack, boiler
    for x,y in [(74,30),(97,28)]:
        cir(x,y,7,o);cir(x,y,5,sun)
        rect(x-6,y,12,10,red);rect(x-5,y,8,9,sun);rect(x,y,3,10,yel)
    poly([(114,34),(112,23),(105,11),(106,5),(135,5),(136,11),(128,23),(126,35)],o)
    poly([(116,34),(115,22),(108,10),(133,10),(125,22),(124,34)],plum)
    rect(113,13,15,3,scarlet);rect(117,17,4,12,scarlet)
    rect(104,5,33,4,sun);rect(106,5,29,1,yel)
    rect(111,20,18,3,gold);rect(112,20,16,1,milk)
    rect(60,30,77,36,o)
    rect(62,32,73,30,plum);rect(62,33,72,21,scarlet);rect(62,35,72,6,'ff7252');rect(62,35,72,2,peach)
    for x in [64,84,105,129]:
        rect(x,29,6,32,o);rect(x+1,30,4,31,sun);rect(x+2,31,2,10,yel)
        rect(x+1,52,4,8,gold)
    rect(60,50,76,2,gold);rect(60,50,76,1,yel)
    rect(137,36,6,23,dark);rect(141,40,4,17,o)
    rect(138,36,2,14,blue)
    rect(135,25,11,10,o);rect(139,26,8,8,sun);rect(144,26,4,8,milk)
    poly([(127,65),(137,61),(156,81),(126,81)],o)
    for i in range(4):line([(130+i*3,65),(131+i*6,79)],scarlet,2)
    rect(1,59,148,7,o);rect(3,60,144,2,yel);rect(0,64,149,2,red)
    rect(11,66,124,6,dark)
    save("engine")
    sheet(126,73)
    rect(4,8,117,49,o);rect(6,10,113,44,plum)
    rect(9,10,107,41,'c42345');rect(9,10,108,31,'f63944')
    rect(9,39,108,3,sun);rect(9,45,108,1,peach)
    for x in range(12,112,18):
        rect(x,11,16,24,sun);rect(x+1,12,14,21,o);rect(x+2,14,11,18,'ff9a42')
        rect(x+3,15,10,12,'ffe67c');rect(x+3,16,9,7,milk)
        rect(x+10,14,2,18,rose)
    rect(0,5,125,6,dark);rect(4,2,117,5,jade);rect(9,0,107,3,mint)
    rect(1,53,124,5,dark);rect(6,54,114,1,sun);rect(0,59,126,4,o)
    save("car")
if __name__=='__main__':town();train()
