from mesh import *
def crock(quality=1):
    m=Mesh()
    # Round body, foot, lid and knob. Rim is a separate surface.
    m.lathe([(.01,-.78),(.49,-.79),(.61,-.75),(.75,-.69),(.91,-.57),(1.043,-.41),(1.117,-.21),(1.13,.014),(1.08,.28),(.948,.507),(.73,.677),(.609,.703),(.607,.775),(.547,.772),(.518,.703)],1,36*quality,2*quality,chunk=2*quality)
    m.lathe([(.61,-.81),(.639,-.789),(.622,-.756),(.557,-.685)],2,32*quality,2)
    m.lathe([(.01,.718),(.502,.724),(.644,.736),(.686,.786),(.595,.842),(.42,.941),(.139,.993),(.021,1.021)],3,32*quality,3)
    m.lathe([(.037,.95),(.164,.995),(.082,1.071),(.155,1.134),(.171,1.209),(.123,1.263),(.002,1.274)],4,20*quality,2)
    # Hollow spout and paired rim.
    m.tube([(.762,-.29,.357),(1.18,-.123,.262),(1.343,.172,.186),(1.517,.557,.151),(1.68,.779,.148),(1.91,.887,.221)],5,20*quality,5)
    m.tube([(1.887,.878,.221),(1.919,.888,.235),(1.944,.897,.204)],6,20*quality,2)
    m.tube([(1.942,.898,.205),(1.935,.896,.171),(1.76,.805,.051),(1.54,.6,.001)],7,20*quality,2)
    m.tube([(-.908,.25,.185),(-1.22,.563,.128),(-1.524,.619,.107),(-1.792,.448,.124),(-1.775,.12,.124),(-1.624,-.174,.112),(-1.243,-.436,.099),(-.86,-.509,.157)],8,14*quality,5)
    for j in range(4):
        m.lathe([(.02,-.37),(.079,-.312),(.058,-.202),(.098,-.154),(.071,-.072),(.077,.03)],10+j,10,2)
        m.ball((.067,-.402,0),(.206,.102,.124),14+j,12,6)
    return m.render()
def layers():
    ground=Mesh()
    ground.box((0,-.05,-9),(42,.05,23),20)
    return [(1,crock(2)),(39,crock()),(1,ground.render())]
def glaze():
    from draw import Sheet,pick,U,gradient,G,rng
    rng.seed(5958)
    s=Sheet(1200,900,1.5,0xfff6e2)
    ink=0x0b2e72;blue=0x1552ae;sky=0x8cc9e4;gold=0xc28544;cream=0xfffae7
    def chrysanthemum(x,y,r,n):
        s.at(x,y,0,r/115)
        for k in range(n):
            s.at(0,0,360*k/n,14/n,1)
            h=U(90,118)
            p=[(0,-6),(-3,-26,-41,-71,-10,-h),(-18,-h-20,39,-h-25,12,-h+17),(5,-h+32,39,-76,0,-6)]
            s.fill(p,gradient((0,0),(0,-h),[ink,blue,cream]))
            s.line(p,ink,3.1,1,True)
            s.line([(0,-8),(-4,-h*.64,-10,-h*.61,2,-h)],cream,3)
            s.end()
        s.dot(0,0,38,ink)
        for j in range(45):
            a=j*2.4;r=4.92*sqrt(j)
            s.dot(r*cos(a),r*sin(a),3.6,cream if j%3 else gold)
        s.end()
    def leaf(x,y,a,k):
        s.at(x,y,a,k)
        p=[(0,0),(-87,-75,-1,-98,91,-135),(50,-44,66,9,0,0)]
        s.fill(p,gradient((0,-100),(0,0),[sky,blue,ink]))
        s.line(p,ink,3,1,True)
        s.line([(0,0),(-8,-55,52,-95,86,-128)],cream,3)
        for i in range(5):
            y=-15-i*14
            s.line([(4+i*6,y),(29+i*5,y-8)],sky,2.8)
        s.end()
    for i in [0,1]:
        s.at(1200*i,0,0,1-2*i,1)
        for n in range(6):
            x=76+n*67
            s.line([(556,675),(385,566,346,696,x,492),(x-124,312,x+88,234,x+54,286)],ink if n%2 else blue,4)
        for j in range(12):
            a=j*24+10
            leaf(422+184*cos(a*.01745),461+177*sin(a*.01745),a+43,U(.55,.92))
        for x,y,a,k in [(347,346,12,.85),(147,586,-27,.71),(287,617,16,1.21),(523,274,-56,.81),(218,355,-109,.83),(115,494,-163,.832)]:
            leaf(x,y,a,k)
        for x,y,r in [(193,404,103),(362,627,92),(468,307,57),(105,630,42),(215,260,53)]:chrysanthemum(x,y,r,11)
        s.end()
    chrysanthemum(613,457,157,16)
    for i in [0,1]:
        s.at(0,i*900,0,1,1-2*i)
        s.rect(0,0,1200,119,ink)
        for j in range(24):
            x=j*50
            s.line([(x-25,77),(x,136),(x+25,77)],gold,5)
            s.line([(x-25,61),(x,121),(x+25,61)],cream,4)
            s.dot(x,71,8,sky)
            s.at(x,129)
            for n in range(5):
                s.at(0,0,-70+35*n)
                s.oval(0,28,5,24,blue)
                s.end()
            s.end()
        for y,c,w in [(42,cream,4),(112,cream,8),(116,gold,6),(133,ink,2.1),(183,gold,3),(193,blue,5)]:
            s.rect(0,y,1200,w,c)
        s.end()
    s.save('delft')
if __name__=='__main__':
    glaze()
    for k,m in layers():print(k,m.shape)
