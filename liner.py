from draw import *
from cicada import shine,bezel,rivet
ink=0x241a3c;shadow=0x451535;gold=0xffb632;rim=0x98613e;green=0x123f58;mint=0x69d2c6
scarlet=0xde1724;red=0xbf1231;peach=0xff804b;cloud=0xfffdda;sky=0xa5f5f7
def roundbox(s,x,y,w,h,r,c,k=6):
    rr=sk.Rect.MakeXYWH(x,y,w,h)
    s.c.drawRoundRect(rr,r,r,paint(c))
    if k:s.c.drawRoundRect(rr,r,r,paint(ink,1,k))
def glasspane(s,x,y,w,h):
    roundbox(s,x,y,w,h,9,gradient((x,y),(x+w*.6,y+h),[0xff8a2e,0xffd962,cloud,0xffb855]),6)
    for j in range(2):
        s.rect(x+8+j*(w-23),y+8,7,h-18,0xf27524)
    s.rect(x+2,y+22,w-5,7,0xae472f)
    s.rect(x+w*.69,y+1,7,h-4,0xad593d)
    s.line([(x+13,y+h-26),(x+w-11,y+24)],cloud,7,.61)
def common(s,r):
    roundbox(s,52,487,r-77,87,10,green)
    roundbox(s,12,472,r-26,37,8,ink)
    roundbox(s,12,451,r-26,33,9,red)
    s.rect(12,456,r-28,13,gold)
    for x in range(29,r-27,33):
        rivet(s,x,491,6)
def build():
    s=Sheet(1280,688)
    redCar=gradient((0,118),(0,481),[peach,scarlet,scarlet,0x901534,red,0xf94225])
    roundbox(s,86,84,398,421,21,redCar)
    roundbox(s,49,58,471,44,13,gold)
    roundbox(s,64,33,438,47,11,green)
    s.rect(74,36,416,9,mint)
    for x in [142,295]:glasspane(s,x,124,120,181)
    for x in [115,438]:
        roundbox(s,x,103,14,343,3,gold,3)
    s.rect(116,339,325,11,gold);s.rect(116,354,325,4,peach)
    for x in [171,384]:s.line([(x,373),(x+11,406,275,395)],gold,4)
    bezel(s,276,392,37,green);rivet(s,276,392,17)
    for x in [591,775]:
        s.dot(x,232,58,ink)
        s.dot(x,232,51,gold)
        roundbox(s,x-58,198,116,79,9,shine(x-52,188,x+66,206))
    stack=[(894,256),(910,149),(858,67),(1080,67),(1032,149),(1044,256)]
    s.fill(stack,gradient((865,100),(1079,100),[green,ink,0x684160,green,ink]));s.line(stack,ink,10)
    roundbox(s,846,48,237,53,13,shine(859,76,1058,71))
    roundbox(s,899,157,150,24,5,gold,3)
    roundbox(s,440,230,662,244,32,gradient((0,230),(0,474),[0xfc6321,0xff984e,0xf22a20,0xb61227,0x701739,0x422146]))
    roundbox(s,1060,246,97,214,44,green)
    for x in [477,686,881,1043]:
        roundbox(s,x,224,38,239,8,gradient((0,230),(0,462),[gold,cloud,gold,0x803230,gold]),4)
        for y in range(262,444,39):rivet(s,x+19,y,6)
    s.rect(485,368,569,9,gold)
    s.rect(485,382,569,4,peach)
    roundbox(s,1087,183,107,86,29,ink)
    roundbox(s,1167,181,33,89,14,gold,5)
    roundbox(s,1193,190,16,68,7,cloud,2)
    for i in range(6):
        x=1089+17*i
        s.line([(x,472),(x+32+10*i,641)],ink,28)
        s.line([(x,472),(x+32+10*i,641)],red,15)
    s.line([(1107,635),(1258,635)],gold,23)
    common(s,1201)
    s.save("whistle")
    s=Sheet(1016,588)
    roundbox(s,29,67,949,398,28,redCar,9)
    roundbox(s,11,29,984,68,23,green,9)
    s.rect(20,77,967,8,mint)
    roundbox(s,34,89,941,23,6,gold)
    for j in range(6):
        x=68+151*j
        glasspane(s,x,131,122,179)
        roundbox(s,x-4,343,136,84,8,red,4)
        rivet(s,x+61,387,14)
        s.line([(x+11,386),(x+38,387)],gold,4)
        s.line([(x+78,386),(x+113,387)],gold,4)
    common(s,1016)
    s.save("coach")
if __name__=='__main__':build()
