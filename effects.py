"""Foley and transitions synthesized directly against the picture edit."""
from instruments import *
def foley(d):
    def emit(at,y,v,pan=0,wet=.2):
        d.write(at,y.astype('f4'),v,pan,wet,0,'fx')
    def wind(at,l,v,lo,hi,pan=0,rise=.67,wet=.14):
        t=sec(l)
        env=ramp(t,0,rise*l)*ramp(t,l,rise*l)
        y=air(t,[lo,hi])
        z=air(t,[hi*.87,min(hi*2.5,17800)])
        a=drift(t,17)
        emit(at,env*(y+env*.28*z)*(.86+.15*a),v,pan,wet)
    def swoosh(at,vol,length=.92,pitch=1.,side=1.):
        wind(at-length*.76,length,vol,191*pitch,1672*pitch,-.69*side,.79)
        wind(at-length*.68,length*.97,vol*.79,586*pitch,3739*pitch,.75*side,.68)
        t=sec(length*1.14)
        u=t/length
        freq0=1395*pitch
        y=sin(tau*freq0*(t*.37-.024*length*sin(4.7*u)))
        emit(at-length*.76,y*np.exp(-65*sq(u-.74)),vol*.92,-.2,.34)
    def sq(x):return x*x
    def slide(at,l,lo,hi,v,pan=0):
        t=sec(l)
        x=np.cumsum((lo+(hi-lo)*ramp(t,.0,l))/F)*tau
        env=sin(t*pi/l)**2
        emit(at,sin(x)*env,v,pan,.42)

    def clink(at,f,level,pan=0,decay=1.):
        # Resonant rim struck with a softer, inharmonic attack
        t=sec(.53*decay)
        y=0
        for ratio,amp,dr in [(1.,1.,9.),(1.482,.36,29.),(2.71,.28,34.),(4.05,.17,63.),(4.49,.141,98.)]:
            if ratio*f<15000:
                y+=sin(tau*f*ratio*t)*amp*exp(-t*dr/decay)
        y+=.31*air(t,[2217,8991])*exp(-t*263.)
        emit(at,y*ramp(t,.0,.00068)*ramp(t,t[-1],t[-1]-.018),level,pan,.27)
    def paper(at,l,level,pan=0,pitch=1.):
        t=sec(l)
        bed=air(t,[364*pitch,2312*pitch])*.56+air(t,[1719*pitch,8143*pitch])*.476
        env=ramp(t,.0,.033*l)*ramp(t,l,.08*l)
        emit(at,bed*(.376+.137*drift(t,164))*env,level,pan,.124)
    def puff(at,f,level,pan):
        for j in [0,1,2]:
            dur=[.395,.227,.501][j]
            t=sec(dur)
            f0=f*np.array([1.,1.25,1.5])[j]
            a=(.915+.087*ramp(t,.0,.12)-.041*ramp(t,dur-.092,dur))*(1+.004*sin(t*33.))
            x=tau*np.cumsum(a*f0/F)
            y=(sin(x)+.15*sin(2*x)+.14*air(t,[1101,3569]))*sin(t*pi/dur)**1.42
            emit(at+.052*j,y,level/(1+.39*j),pan,.38)
    def chimes(at,notes,v,step):
        for j,n in enumerate(notes):
            y=synth('bell',n,.153)
            emit(at+j*step,y,v/(1.+.054*j),np.cos(.87*j)*.72,.51)
    def soft_crack(at,l,vol,pan):
        t=sec(l)
        y=air(t,[790,8341])
        env=(np.abs(drift(t,57))**3)*.21*exp(-3.81*t/l)*ramp(t,l,l*.93)
        emit(at,y*np.minimum(env,2)*ramp(t,.0,.005),vol,pan,.26)
    def whistle(at,f,pan):
        for j in range(3):
            t=sec(.193)
            v=f*(1-.11*j)
            y=sin(tau*(v*t+.018*f*sin(19*t)))
            emit(at+.21*j,y*sin(pi*t/.193)**2,.01,pan,.44)
    print('sound design',flush=True)
    # Sleep, stretch, sprint
    wind(.01,3.94,.014,1280,6317,-.33,.78)
    wind(.06,4.65,.032,76,415,.46,.79)
    for t in (.22,1.48,2.77):
        swoosh(t,.012,.49,1.32,(-1)**round(t))
    chimes(.94,[86,90,93,97,98],.023,.079)
    d.beat(3.937,'boom',.54,0,.461)
    swoosh(3.893,.046,1.21,.71)
    soft_crack(4.14,.9,.008,-.53)
    whistle(5.46,2466,-.61)
    whistle(6.41,2110,.54)
    wind(4.01,3.97,.013,228,1473,-.33,.39)
    swoosh(7.96,.042,.69,1.41,-1.)
    # Lace tips and heel taps accelerating into the run
    for j in range(16):
        a=7.972+j*.242
        pan=.61*sin(j*1.952)
        paper(a-.016,.086,.041,pan,.78)
        d.beat(a,'rim',.077 if j%4 else .112,pan,.184,j%3)
        clink(a+.062,freq([78,83,81,78][j%4]),.023,pan,.269)
    # Hand-painted vessels, three steps per second
    wind(10.95,3.7,.024,82,1420,-.63,.36)
    wind(11.85,2.98,.023,98,1991,.66,.46)
    d.beat(13.93,'boom',.621,.03,.39)
    wind(13.88,3.16,.013,58,614,-.32,.46)
    for j in range(16):
        at=16.62-j/3.
        pan=.64*sin(j*1.49)
        note=[78,81,86,81,83,81,83,79,83,78,74,78,83,78,83,86][j]
        clink(at,freq(note),.096,pan,.814)
        clink(at+.048,freq(note+12),.054,pan*.84,.34)
        paper(at-.006,.087,.051,pan,.47)
        d.beat(at,'tom',.101,pan,.215,4)
    # A single sharp break fans out into ever smaller glints
    paper(16.614,.169,.212,.01,1.31)
    d.beat(16.609,'crash',.128,.1,.27)
    for j in range(66):
        x=rng.random()**2
        f=rng.choice([78,81,86,88,90,93,98,102])+rng.uniform(-.043,.048)
        clink(16.62+1.67*x,freq(f),rng.uniform(.016,.059)*(1.-.51*x),rng.uniform(-.86,.86),.32+.54*x)
    swoosh(17.962,.039,1.13,1.116)
    for j in range(14):
        pan=.8*sin(j*1.266)
        wind(18.03+j*.261,.236,.022,620,3441,pan,.45)
        paper(18.132+j*.261,.143,.035,pan,1.3)
    for at in (18.,19.97,21.95):
        chimes(at,[86,93,98],.051,.088)
    # Breathing film and four tiny storms
    slide(22.,1.82,66,554,.044)
    swoosh(23.923,.071,1.22,1.64)
    d.beat(23.99,'crash',.167,-.31,.29)
    d.beat(24,'boom',.351,.15,.34)
    for j,(a,pan) in enumerate([(24.495,-.326),(25.685,.249),(26.506,-.426),(27.744,.357)]):
        paper(a+.012,.119,.043,pan,.86)
        d.beat(a+.041,'boom',.371,pan,.24,j)
        wind(a+.083,.672,.026,49,293,-pan,.23)
    chimes(25.685,[78,81,83,86,90,93,98],.052,.047)
    swoosh(27.976,.057,.51,1.18,-1.)
    # Paper, rubber, picked up by the grid
    for at in (28.21,28.73,29.42,29.99,30.49,30.99,31.48):
        soft_crack(at,.29,.024,rng.uniform(-.41,.41))
        wind(at-.057,.163,.041,551,4040,-.33,.31)
    for i in range(4):
        slide(31.921+i*.5,.267,148.,619.-i*52,.123,(-1)**i*.397)
        d.beat(32+i*.5,'rim',.183,.24,.18,i)
    d.beat(34.,'boom',.48,0,.28)
    for i in range(2):
        t=sec(.31)
        emit(34.24+i*.89,air(t,[1038,7065])*exp(-t*15.)*ramp(t,.0,.0028),.079,(-1)**i*.56)
    for j,n in enumerate([62,66,69,74,78,81,86,90]):
        d.note(35.47+j*.0625,'chip',n,.048,.086,.56*sin(.87*j),.14,.1)
    for j in range(31):
        when=36+j*.25
        pan=.416*sin(j*.428)
        d.beat(when,'rim',.078 if j%4 else .128,pan,.12,j%2)
        paper(when+.055,.089,.058,-pan,.53)
    puff(36.41,freq(62),.047,-.31)
    puff(40.26,freq(67),.053,.266)
    chimes(37.98,[74,78,81,86,90],.059,.054)
    swoosh(39.938,.064,.831,1.18)
    d.beat(40.,'crash',.154,.19,.26)
    wind(39.93,4.15,.017,112,1034,-.33,.53)
    for i in (41.,42.41,43.89):swoosh(i,.036,.441,.66,(-1)**round(i))
    d.beat(43.97,'boom',.47,.0,.25)
    d.beat(44.,'crash',.162,-.24,.18)
    for j in range(8):
        slide(44.125+j*.5,.31,285,44,.082,.7*(-1)**j)
    soft_crack(47.91,.54,.061,-.22)
    for j in range(17):
        d.note(47.819+j*.03125,'chip',rng.choice([62,69,78,83,88]),.021,.038,.41*sin(j),.084,.129)
    swoosh(49.98,.052,.77,.73)
    for j in range(8):
        paper(50.+j*.238,.216,.073,sin(j*1.71)*.473,1.1+.42*sin(j*.74))
    wind(50.074,2.08,.019,277,5504,.169,.84)
    for j in range(26):
        clink(52.16+j*.281,freq(93 if j%2 else 81),.029+.014*(j%2),.315*(-1)**j,.22)
        paper(52.167+j*.281,.049,.049,.315*(-1)**j,1.22)

    # Reverb bloom as rhythm drops away into shadow
    d.beat(51.973,'boom',.79,0.,.681)
    wind(51.91,3.42,.021,53,351,-.34,.38,.33)
    chimes(55.81,[81,83,86,90,93,95,98],.045,.075)
    d.beat(56.,'crash',.126,.24,.63)
    chimes(57.927,[98,95,90,86,83],.037,.163)
    swoosh(59.94,.046,1.36,1.645,-1.)
    for i in range(5):
        wind(60.37+i*.731,.32,.012,483,4691,.55*(-1)**i,.42)
    whistle(64.44,2984,-.51)
    wind(63.499,1.35,.026,553,3149,.11,.32)
    wind(65.9,2.14,.034,551,6565,-.29,.87)
    # Last movement
    for j,at in enumerate((68,70,72,74,76,78,80,82)):
        swoosh(at-.061,.042 if j%2==0 else .026,.44+.13*(j%3),1.+.15*j,(-1)**j)
        if j%2==0 or j==7:
            d.beat(at,'boom',.34,0,.34)
            d.beat(at,'crash',.18,.19*(-1)**(j//2),.24)
    for j in range(8):
        paper(69.993+j*.251,.162,.105,(-1)**j*.431,.65)
    for j in range(11):
        paper(73.92+j*.191,.103,.052,(-1)**j*.57,1.31)
    puff(76.133,freq(67),.047,-.19)
    puff(76.673,freq(69),.04,.287)
    chimes(76.24,[86,90,93,98],.049,.083)
    wind(80.35,1.672,.047,320,7352,.36,.79)
    chimes(81.46,[71,75,78,83,87,90,95,99],.06,.066)
    for j in range(18):
        a=80.495+j*.163
        pan=.691*sin(j*3.966)
        paper(a,.182,.097,pan,.84)
        paper(a+.049,.101,.068,pan,.62)
        d.beat(a+.034,'rim',.081,pan,.112,j%4)
    for j in range(8):
        a=82.642+j*.077
        clink(a,freq([76,80,83,85,88,92,95,100][j]),.057,.61*sin(j*pi/4),.486)
    for j in range(24):
        pan=.71*sin(3.71*j)
        paper(82.24+j*.128,.288,.041,pan,1.36)
        if j%4==0:d.beat(82.343+j*.128,'boom',.233,pan*.6,.29,j%3)
    wind(85.466,.76,.028,102,1331,-.21,.644)
    for j in range(8):
        s=86.17+j*.072
        paper(s,.103,.043,.341*sin(j*.785),1.26)
    wind(86.39,2.61,.009,379,2670,-.46,.44)
    chimes(88.86,[81,86,90],.032,.117)
    wind(88.75,1.183,.014,104,1184,-.313,.64)
