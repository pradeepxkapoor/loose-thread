"""Jeweller's parts bin. A long-bodied, six-legged clockwork cicada."""
from draw import *
ink=0x0e161f;sea=0x004148;verd=0x057670;mint=0x5ed1b2;gold=0xc28037
lemon=0xffeb9b;red=0xcb351c;wine=0x431923;dark=0x150e18;cream=0xfff2c1
def shine(x,y,a,b):
    return gradient((x,y),(a,b),[0x532b17,0xc5803a,0xffdf86,0xfffddc,0xffd277,0x944720,0xe4bc62,0x914019],[0,.14,.32,.39,.45,.64,.86,1.])
def jade(x,y,r):
    return radial((x,y),r,[0x37d1a4,0x108689,0x00635c,0x00424c,0x132538,ink])
def bezel(s,x,y,r,bg=ink):
    s.dot(x,y,r+2,ink)
    s.dot(x,y,r,shine(x-r,y-r,x+r*.83,y+r))
    s.dot(x,y,r*.769,bg)
def rivet(s,x,y,r=6,ang=21):
    s.at(x,y,ang)
    s.dot(0,0,r+1.3,ink);s.dot(0,0,r,shine(-r,0,r,0));s.line([(-r*.73,0),(r*.73,0)],dark,r*.225)
    s.end()
def emerald(s,x,y,r):
    bezel(s,x,y,r)
    s.dot(x,y,r*.631,radial((x+r*.16,y+r*.53),r,[0xffb928,0xff5c12,0x9d1121,wine,ink]))
    s.dot(x-r*.222,y-r*.241,r*.169,cream)
def ring(s,x,y,r,c,w=2):s.oval(x,y,r,r,c,1,w)
def fine(s,path,w=3):
    s.line(path,ink,w+3.4)
    s.line(path,gold,w)
    s.line(path,lemon,w*.36)
def band(s,path,w):
    s.line(path,ink,w+5)
    s.line(path,0x7c3e1d,w+2)
    s.line(path,0xb47632,w)
    s.line(path,lemon,w*.41)
    s.line(path,0xfffbe7,w*.16)
def petal(s,x,y,a,k):
    s.at(x,y,a,k)
    z=[(0,0),(-12,-22,-41,-47,-4,-91),(29,-51,24,-37,0,0)]
    s.fill(z,gradient((-23,0),(27,0),[ink,verd,sea,0x066d68,ink]))
    s.line(z,gold,4,1,True)
    s.line([(0,-2),(2,-36,-6,-74)],lemon,2)
    for j in range(4):
        y0=-21-j*9
        s.line([(-10,y0-11),(-1,y0),(11,y0-9)],mint,1.6)
    s.end()
def legs():
    s=Sheet(1024,884,2)
    for sign in [1,-1]:
        s.at(512,396,0,sign,1)
        for i,(a,b,c,d) in enumerate([((98,-117),(219,-192),(242,-303),(316,-362)),((89,-36),(219,-87),(318,54),(411,79)),((85,48),(236,139),(302,286),(405,367))]):
            s.line([a,b,c,d],ink,12)
            for j,(p,q) in enumerate([(a,b),(b,c),(c,d)]):
                x,y=p;u,v=q;r=hypot(u-x,v-y)
                s.at(x,y,atan2(v-y,u-x)*180/pi)
                w=(23-j*6)
                s.fill([(0,-w),(r*.61,-w*.9),(r,-w*.45),(r+1,w*.51),(.0,w)],ink)
                s.fill([(1,-w+3),(r*.61,-w*.78),(r,-w*.35),(r,w*.43),(1,w-3)],shine(0,-w,0,w))
                s.line([(2,-w*.53),(r,-w*.11)],lemon,1.6)
                for z in range(15,int(r)-7,15):
                    ww=w*(1.-.57*z/r);s.line([(z,-ww),(z+2,ww)],ink,2)
                s.end()
                bezel(s,x,y,w+3)
                rivet(s,x,y,w*.51)
            x,y=d;sgn=1 if i else -1
            for j in range(3):
                s.line([(x-7,y-5),(x+26+j*4,y+13*sgn,x+19+j*9,y+sgn*(26-7*j))],ink,5)
                s.line([(x-7,y-5),(x+26+j*4,y+13*sgn,x+19+j*9,y+sgn*(26-7*j))],gold,2)
            emerald(s,*b,12)
        # antenna, fine and segmented
        fine(s,[(49,-233),(89,-317,172,-324,188,-368)],3)
        s.oval(189,-368,4,8,gold)
        s.end()
    s.save('legs')
def tail():
    s=Sheet(452,607,3)
    s.at(226,34)
    s.fill([(0,516),(-123,452,-133,198,-146,20),(131,20),(139,229,102,460,0,516)],ink)
    for j in reversed(range(9)):
        y=37+j*50;w=146-4*j-.85*j*j
        s.at(0,y,0,w/138,1)
        part=[(-124,-30),(-173,19,-95,59,-68,76),(0,119,66,77),(96,59,168,19,124,-30)]
        s.fill(part,jade(-64,31,198));band(s,part,6)
        for sign in [1,-1]:
            s.at(0,0,0,sign,1)
            s.line([(4,88),(77,85,128,32,129,3)],gold,3)
            for n in range(7):
                x=22+n*12
                s.line([(x,72-n*6),(x+8,54-n*5,x+8,45-n*6)],mint,2)
            s.oval(87,47,5,3,lemon)
            rivet(s,107,23,7)
            s.end()
        s.oval(0,62,25,24,ink)
        emerald(s,0,63,13)
        s.end()
    s.end()
    s.save('abdomen')
def hood():
    s=Sheet(506,510,3)
    s.at(253,322)
    f=[(-123,59),(-168,-14,-161,-92,-111,-149),(-74,-181,89,-184,111,-149),(169,-91,168,-17,121,59),(94,121,49,144,0,146),(-51,139,-96,119,-123,59)]
    s.fill(f,jade(-68,-72,218));band(s,f,13)
    for k in range(58):
        a=k*2*pi/58
        s.dot(119*cos(a),119*sin(a),3.1,lemon)
    bezel(s,0,0,113)
    ring(s,0,0,102,ink,4)
    ring(s,0,0,99,lemon,6)
    ring(s,0,0,91,ink,8)
    for j in range(36):
        a=j*2*pi/36
        s.at(0,0,j*10)
        s.rect(-2,100,4,9,ink)
        s.end()
    for sign in [-1,1]:
        s.at(0,0,0,sign,1)
        for j in [0,1,2]:
            petal(s,117+j*3,-65+53*j,39+j*31,.524)
        emerald(s,132,3,15)
        rivet(s,77,101,9)
        # Pronotum and ridges below the eyes
        line=[(-4,-115),(47,-87,137,-76,161,-130),(150,-181,97,-226,57,-233),(-4,-234)]
        s.fill(line,jade(84,-124,104));band(s,line,6)
        for j in range(8):
            x=19+j*16; y=-127+23*sin(pi*j/9.)
            s.line([(x,y),(x+6,-146,x-16,-184)],mint,2)
            s.dot(x,y,3,lemon)
        fine(s,[(1,-129),(64,-112,104,-87,146,-126)],2.3)
        s.end()
    head=[(-156,-166),(-141,-257,-90,-280,0,-279),(93,-280,147,-238,156,-164),(84,-150,43,-163,0,-181),(-40,-163,-81,-150,-156,-166)]
    s.fill(head,jade(18,-235,156));band(s,head,5)
    for sign in [-1,1]:
        s.at(0,0,0,sign,1)
        petal(s,22,-196,36,.756)
        s.at(121,-214,-23)
        s.oval(0,0,46,57,ink)
        s.oval(0,0,43,53,shine(-48,-38,48,38))
        s.oval(0,0,35,48,radial((9,25),69,[0xf8cf68,0xf67c1e,0xcb3418,0x76221b,ink,0x352429]))
        for i in range(-6,7):
            for j in range(-5,6):
                x=j*6.41+3.1*(i%2);y=i*6.63
                if (x/33)**2+(y/46)**2<1:s.dot(x,y,2.54,ink,.43)
        s.oval(-7,-29,12,8,cream,.84)
        s.dot(-17,-16,3,cream)
        s.end()
        rivet(s,95,-172,10)
        s.end()
    emerald(s,0,-238,13)
    emerald(s,-16,-210,12)
    emerald(s,16,-210,12)
    for j in range(8):
        w=22+j*2
        s.rect(-w,-178+j*7,w*2,5,shine(-w,0,w,0))
    emerald(s,0,124,19)
    s.end();s.save('hood')
def glass():
    s=Sheet(920,464,2.5)
    s.at(40,224)
    outer=[(0,0),(70,-83,245,-151,502,-169),(766,-183,841,-93,842,-25),(843,75,735,149,577,155),(351,160,92,94,0,0)]
    s.fill(outer,0x91cdbc,.29)
    s.c.save();s.c.clipPath(path(*outer))
    for j in range(3):
        line=[(0,-6),(128,-77+j*12,359,-85+j*29,511,-98+j*46),(624,-121+j*76,773,-53+j*84,837,-24+j*21)]
        fine(s,line,4.2-j*.7)
    for j in range(7):
        x=178+j*82;y=125+28*sin(j*pi/6)
        pts=[(117,-13),(241,6,x-56,38,x+17,51+j*8),(x+54,79+j*3,x+72,y)]
        fine(s,pts,2.7)
        a=183+j*75
        fine(s,[(a,-76-j*3),(a+21,-83-j*4,a+56,-152-13*sin(j*.7))],2.3)
    for a,b in [(104,-66),(266,-103),(547,-131),(714,-86),(823,-39)]:
        emerald(s,a,b,7)
    fine(s,[(30,-13),(214,21,361,6,518,21),(659,32,729,81,797,104)],3.7)
    for j in range(67):
        a=j*.049-1.34
        x=609+208*cos(a);y=-10+147*sin(a)
        s.dot(x,y,2.9,lemon,.94)
    s.c.restore()
    band(s,outer,10)
    fine(s,[(11,0),(127,-108,328,-138,519,-152),(718,-160,789,-90,826,-35)],3.5)
    fine(s,[(11,8),(194,133,450,131,605,130),(767,127,826,35,826,-35)],3.)
    for j in range(11):rivet(s,547+26*j,-168+1.13*j*j,4.1)
    for j in range(5):
        petal(s,3,0,64+j*12,1.23-j*.078)
    emerald(s,11,0,29)
    s.end();s.save('fore')
if __name__=='__main__':
    legs();tail();hood();glass()
