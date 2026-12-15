from cicada import *
def miniature(winter):
    rng.seed(2768)
    s=Sheet(890,400,2.2)
    if not winter:bg=[0x521025,0xeb371c,0xff9024,0xffdb67,0xfeecbb,0xf3772b]
    else:bg=[0x0a1448,0x144fab,0x1ba9df,0xb6e2f0,0xfffae7,0x60b4e1]
    s.rect(0,0,890,400,gradient((0,-10),(0,344),bg))
    s.dot(553,124,47,0xffffde)
    def conifer(x,y,h,color,snow):
        s.rect(x-2,y-h,4,h,color)
        for j in range(9):
            k=(j+1)/9
            w=h*(.064+.137*k);b=y-h+h*k*.946
            pts=[(x,b-h*.3)]
            for i in range(7):
                a=(i-3)/3.
                pts.append((x+w*a,b-h*U(0,.053)-10*(a*a)))
            s.fill(pts,color)
            s.fill([(x,b-h*.29),(x+w*.671,b-13),(x+4,b-22),(x,b-15),(x-w*.67,b-9)],snow,.82)
    def drift(y0,h,col):
        pts=[(0,416)]
        for j in range(89):
            x=j*10;y=y0-34*sin(x*.018+h)+18*sin(h*2+x*.024)
            pts.append((x,y+G(0,4)))
        s.fill(pts+[(900,416)],col)
    for i in range(2):
        drift(203+i*24,i,[0x946256,0xa8341a][i] if not winter else [0x467fba,0x377095][i])
        for j in range(32):
            x=R()*896;y=226+i*18-34*sin(x*.018+i)+18*sin(i*2+x*.024)
            conifer(x,y,U(25,67),[0x994a21,0x6a1922][i] if not winter else [0x3074b3,0x1d4f82][i],0xbcdfef if winter else 0xd85815)
    drift(218,2,0xd57712 if not winter else 0xf2faff)
    for j in range(17):
        x=82+41*j+G(0,8);y=245-34*sin(x*.018+2)+18*sin(4+x*.024)
        h=U(23,51);w=U(24,41);rt=y-h-U(24,39)
        shade=0x78152b if not winter else 0x254579
        color=0xfef0ca if j%3 else 0xfaa755
        s.rect(x-w*.55,y-h,w,h+8,shade)
        s.rect(x-w*.32,y-h,w*.79,h+8,color)
        s.fill([(x-w*.6,y-h),(x,rt),(x+w*.58,y-h)],shade)
        s.fill([(x-w*.32,y-h),(x+w*.11,rt+6),(x+w*.46,y-h)],color)
        s.rect(x+w*.24,rt+5,5,22,shade)
        s.line([(x-w*.68,y-h+4),(x,rt),(x+w*.54,y-h+4)],0xfff9e8 if winter else 0x461333,5)
        for i in range(2):
            x1=x-w*.25+.37*w*i
            s.rect(x1,y-h+6,8,12,shade)
            s.rect(x1+1.2,y-h+7.6,5,8,pick([0xffb71a,0xff6615,0xfff09a]))
        s.rect(x+1,y-15,7,17,shade)
    drift(271,3,0x83202a if not winter else 0x8ab8d6)
    drift(313,2.6,0xa12e11 if not winter else 0xd5feff)
    for x,y,h in [(174,323,221),(284,298,141),(411,285,96),(729,280,161),(767,278,202),(678,279,95),(131,258,152)]:
        conifer(x,y,h,0x0f2956 if winter else 0x531b2a,0xe4f8fd if winter else 0x962125)
    # Branches stretch in from above.
    def branch(x,y,a,r,w,d):
        x1=x+r*cos(a);y1=y+r*sin(a)
        s.line([(x,y),(x+r*cos(a-.076)*.33,y+r*sin(a+.06)*.35),(x1,y1)],0x301c30 if not winter else 0x112650,w)
        if winter:s.line([(x,y-w*.38),(x1,y1-w*.49)],0xf2fbff,w*.35)
        if d>0:
            for side in [-1,1]:branch(x1,y1,a+side*U(.14,.73),r*U(.52,.824),w*.71,d-1)
        elif not winter:
            for j in range(29):
                xp=G(x1,13); yp=G(y1,11);a=R()*pi
                s.at(xp,yp,degrees(a));s.oval(0,0,U(3,8),U(1,5),pick([0xc81910,0xed3310,0xff9816,0xffbd18,0xa91219]));s.end()
    branch(244,-13,.44,59,13,5)
    branch(873,151,pi+.3,103,13,5)
    branch(651,-26,pi*.81,68,11,4)
    for j in range(1354):
        x,y=R()*890,G(295,27)
        s.oval(x,y,U(1,6),U(.2,2.6),pick([0xffb323,0xf05508,0x680b0d] if not winter else [0xcde6ff,0xffffff,0xa5bbde]))
    s.save('winter' if winter else 'fall')
def frame():
    s=Sheet(2120,1360,1.5)
    for sign in [-1,1]:
        s.at(1060,660,0,sign,1)
        for i in range(16):
            a=pi*(i+1)/31
            s.oval(0,0,530+i*7,530+i*7,gold,.61,1.63)
        for i in range(77):
            s.at(0,0,-90+i*2.368)
            s.line([(539,0),(624,0)],gold,1,.65)
            if i%3==1:
                s.oval(581,0,31,8,ink);s.oval(581,0,29,7,gold,1,2)
                s.oval(581,0,19,4,mint)
            s.end()
        for k in range(6):
            s.line([(305+18*k,-758),(639+16*k,-491,942-k*7,-425,788+k*18,34),(709+k*16,303,1028-k*8,359,1124,168)],gold,3.2-k*.37)
        fine(s,[(148,-691),(287,-466,541,-512,597,-408),(616,-367,576,-337,551,-367),(526,-395,551,-407,561,-389)],3.5)
        for i in range(34):
            p=i/33
            x=387+629*p;y=641-118*sin(pi*p*1.25)-204*p
            petal(s,x,y,53+72*cos(p*2.94),2.-.6*sin(p*1.74))
        for i in range(20):
            x=903+3.9*i;y=5-31*i
            petal(s,x,y,12+48*sin(i*.16),1.7+sin(i*.3))
            petal(s,x,y,-59,1.7)
            emerald(s,x,y,11)
        for x,y,k in [(855,-591,1.43),(647,476,1.05),(104,572,.71),(1041,213,1.42)]:
            s.at(x,y,0,k)
            for j in range(15):
                petal(s,0,0,24*j,1.52)
            for j in range(13):
                petal(s,0,0,27.69*j,1.13)
            for j in range(10):petal(s,0,0,36*j,.79)
            emerald(s,0,0,32)
            s.end()
        for j in range(42):
            x=U(62,1100);y=U(-713,751)
            rivet(s,x,y,U(1.6,5.3))
        s.end()
    s.save('gilt')
if __name__=='__main__':miniature(False);miniature(True);frame()
