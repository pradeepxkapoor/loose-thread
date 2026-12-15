"""LOOSE THREAD. A 45-bar miniature in D with a lift to E, at 120 bpm."""
from instruments import *
start=perf_counter()
D=Desk()
note=D.note
beat=D.beat
write=D.write
# Each voicing is bass, low strings, mids, upper colors.
bank={
 'D':(38,[45,50,57,62,64,66,69]),
 'G':(31,[43,50,54,57,59,62,66]),
 'F':(30,[42,50,57,62,64,66,69]),
 'E':(40,[47,52,55,59,62,66,67]),
 'A':(33,[45,52,57,59,61,64,69]),
 'As':(33,[45,52,55,57,59,62,64]),
 'B':(35,[47,50,54,57,61,62,66]),
 'C':(37,[45,52,57,59,61,64,69]),
 'up':(35,[47,54,59,61,63,66,71]),
 'I':(40,[47,52,56,59,64,66,68]),
 'IV':(33,[45,52,56,59,61,64,68]),
}
bars='D D G F E As B G F E As C B G D A G As D G B A G F B As G F E B G F E A G D B A G A up I IV I IV'.split()
assert len(bars)==45
def chord(t):return bank[bars[int(t//2)]]
def strum(t,voice,seq,dur,vol,spread=.67,step=.011,wet=.32):
    for j,n in enumerate(seq):
        pa=spread*(-1.+2.*(j%2))*(.84-.38*(j%3)/3)
        note(t+j*step,voice,n,dur,vol*(.77+.23*np.cos(1.7*j)),pa,wet)
def tune(t,voice,events,v,transpose=0,pan=0.,wet=.28,echo=.12,late=0):
    for event in events:
        off,n,d=event[:3]
        power=event[3] if len(event)>3 else 1
        note(t+off+late,voice,n+transpose,d,v*power,pan,wet,echo)
def swell(t,voice,seq,v,d=1.94):
    strum(t-.081,voice,seq,d,v,step=.009,wet=.34)
def low(t,n,v,d=1.94):
    note(t,'sub',n,d,v,0.,.0,.0,'sub')
# Motif. Short pickup, rising fourth and two suspended seconds.
head=[(.0,69,.32),(.38,74,.46),(.88,76,.16,.71),(1.12,78,.64),(1.855,76,.18,.81),(2.12,74,.65),(2.87,71,.32,.82),(3.25,69,.54)]
lift=[(.0,66,.29),(.375,69,.44),(.88,74,.18,.81),(1.125,76,.655),(2.,78,.37),(2.5,81,.51),(3.13,78,.22,.81),(3.5,76,.37)]
reply=[(0,71,.54),(.625,69,.23),(.93,66,.44),(1.5,64,.39),(2.,62,.79),(2.875,64,.18,.76),(3.125,66,.34),(3.59,69,.2)]
top=[(0.,81,.64),(.756,78,.36), (1.24,76,.22,.84),(1.5,74,.58),(2.25,71,.29),(2.625,74,.34),(3.,76,.81)]
def opening():
    strum(0,'felt',[38,50,57,64,66],2.41,.126,.52,.035,.52)
    swell(.09,'halo',[50,57,62,66,76],.074,3.43)
    low(.17,38,.085,3.46)
    tune(.08,'bell',head[:6],.111,0,.12,.52,.27)
    for i,n in enumerate([57,62,64,66,69,76,78,81,86,90]):
        note(2.5+i*.142,'glass',n,.411,.064+(.005*i),(-1)**i*.55,.51,.16)
    for t in range(4,14,2):
        b,ch=chord(t)
        low(t,b,.121)
        strum(t,'felt',[b]+ch[:3],1.47,.151,.52,.021,.34)
        swell(t,'strings',ch[:4],.104,1.868)
        for j,k in enumerate([1,3,5,3,4,2,1,3]):
            if t<8 and j%2==1:continue
            note(t+.25*j,'lute',ch[k],.44,.129-.043*(j%2),-.42,.28,.16)
        if t>=8:
            beat(t,'tom',.42,-.11,.35)
            beat(t+.76,'rim',.138,.27,.35)
            beat(t+1.,'tom',.23,.16,.29,4)
            beat(t+1.623,'rim',.11,-.36,.31,1)
        if t==12:
            for j in range(7):beat(t+1.+j*.125,'tom',.12+j*.043,(-1)**j*.34,.276,4-j%4)
    tune(4.,'reed',[(0,78,.88),(1,76,.261),(1.42,74,.58),(2.18,69,1.23)],.124,0,.14,.49,.16)
    tune(4.,'lute',[(.011,78,.78),(1.43,74,.71),(2.174,69,.81),(3.37,71,.37),(3.71,74,.19)],.21,0,.31,.31,.17)
    tune(8,'bell',reply,.113,12,.31,.47,.12)
    tune(8,'felt',reply,.194,0,.14,.32,.18)
    tune(12,'reed',[(0,74,.36),(.42,76,.18),(.75,78,1.11)],.117,0,.21,.51,.12)
    for t in range(14,24,2):
        b,ch=chord(t)
        low(t,b,.149)
        swell(t,'choir',ch[1:4],.11)
        swell(t,'halo',ch[3:6],.086)
        note(t,'felt',b+12,.99,.154,-.22,.5)
        if t>=18:
            for j,k in enumerate([1,4,5,3,4,1,5,6]):
                note(t+j*.25,'glass',ch[k]+12,.53,.061+.035*(j%3==0),.52*sin(t+j*2.),.51,.25)
            beat(t,'kick',.249,0,.176)
            beat(t+1.,'kick',.19,0,.176)
    tune(14,'glass',[(.025,74,1.11),(.91,81,.76),(2.199,78,.62),(3.07,76,.49),(3.5,74,.55)],.141,0,.0,.51,.32)
    tune(18.,'bell',lift,.111,0,.1,.41,.28)
    tune(20,'strings',[(0.,69,.88),(1.,71,.64),(2.,73,.73),(3.,76,.98)],.145,0,-.28,.37,.09)
    for i in range(15):
        beat(22.+i*.125,'snare',.032+i*.011,(-1)**i*.28,.187,1)
def groove(t,level=1,kind=0):
    for j in range(4):
        beat(t+j*.5,'kick',level*(.754-.044*(j%2)),0.,.031)
        beat(t+j*.5+.252,'open',level*.102,.47*(-1)**j,.129)
        if j%2:
            beat(t+j*.5+.005,'snare',level*.47,.017,.169)
            beat(t+j*.5+.021,'clap',level*.258,-.094,.23,2)
    for j in range(16):
        if j%4==2:continue
        beat(t+j*.125+(.012 if j%2 and kind==0 else 0),'shake' if j%2 else 'shut',level*(.058+.051*(j%2==0)),.39*sin(j*.63),.078,j%3)
    if kind==1:
        beat(t+1.74,'snare',.191*level,-.24,.122,2)
        beat(t+1.878,'snare',.128*level,.21,.127,4)
def bass(t,v,style=0):
    b,ch=chord(t)
    opt={0:[(0,.312,0),(.379,.22,12),(.751,.23,0),(1.,.346,0),(1.4,.144,7),(1.619,.247,12)],
         1:[(.0,.384,0),(.496,.453,0),(1.,.42,0),(1.507,.393,0)],
         2:[(i*.25,.209,12*(i%2)) for i in range(8)]}
    for u,d,add in opt[style]:
        note(t+u,'bass' if style!=2 else 'pulse',b+add,d,v*(1-.14*(add>0)),0,.031,0,'sub')
def dance():
    for t in range(24,36,2):
        b,ch=chord(t)
        bass(t,.36)
        groove(t,.83,t==34)
        for j in (0,.75,1.25,1.747):
            strum(t+j,'juno' if t<28 else 'key',ch[2:6],.193,.121 if j==0 else .091,step=.002,wet=.19)
        if t<28:swell(t,'strings',ch[1:4],.091)
        if t>=28:
            for j,k in enumerate([4,1,3,2,5,1,3,5]):
                note(t+j*.25+.011*(j%2),'marimba',ch[k]+12,.141,.122 if j%2 else .085,-.37,.16,.073)
    tune(24.,'lead',head,.177,0,-.121,.26,.164)
    tune(24.,'key',head,.153,12,.22,.21,.147)
    tune(28.,'pluck',reply,.227,12,.17,.26,.167)
    tune(28.,'key',reply,.194,0,-.12,.19,.054)
    tune(32.,'bell',lift,.139,12,.11,.21,.118)
    tune(32.,'lead',lift,.179,0,-.08,.16,.18)
    for t in (36,38):
        b,ch=chord(t)
        for j,k in enumerate([1,3,4,5,6,5,4,3,2,3,5,6,6,5,3,4]):
            note(t+j*.125,'chip',ch[k]+12,.071,.059*(-.21*(j%2)+1.),.49*(-1)**j,.075,.037)
        for j in range(8):
            note(t+j*.25,'tri',b+12*(j%2),.204,.321,.0,.0,0,'sub')
            beat(t+j*.25,'shut',.142,-.25*(-1)**j,.01)
        beat(t,'kick',.6);beat(t+.5,'snare',.42);beat(t+.877,'kick',.33);beat(t+1.,'kick',.54);beat(t+1.5,'snare',.45)
    tune(36,'chip',[(0,78,.18),(.25,81,.18),(.5,86,.32),(.88,81,.31),(1.25,83,.19),(1.5,81,.18),(1.75,78,.16),(2.,79,.32),(2.44,78,.21),(2.75,74,.22),(3.,71,.29),(3.5,69,.127),(3.75,74,.11)],.102,0,.01,.115,.099)
    for t in (40,42):
        b,ch=chord(t)
        low(t,b,.236)
        swell(t,'strings',ch[1:5],.171)
        for j in [0,.38,.749,1.,1.38,1.75]:
            strum(t+j,'bow',ch[:3],.167,.135,.51,.004)
            beat(t+j,'tom',.54 if int(j)==j else .31,.24*(-1)**int(4*j),.288,3 if j%1 else 1)
        strum(t,'felt',ch[1:6],1.3,.151)
    tune(40,'reed',top,.14,0,.24,.399,.122)
    tune(40,'felt',top,.164,0,-.23,.33,.182)
    for t in (44,46,48,50):
        b,ch=chord(t)
        bass(t,.374,2)
        groove(t,.91,1)
        strum(t,'dawn',ch[1:6],1.857,.119)
        for j,k in enumerate([1,2,4,6,5,4,6,3,2,5,3,4,5,6,4,2]):
            note(t+.125*j,'pluck',ch[k]+12,.14,.088,(-1)**j*.476,.178,.23)
    tune(44,'lead',head,.202,0,-.046,.29,.187)
    tune(48,'lead',lift,.192,0,-.046,.29,.179)
    tune(48,'chip',lift,.057,12,.192,.18,.126)
    for j in range(7):beat(51+j/8.,'tom',.14+j*.041,(-1)**j*.39,.14,6-j)
def middle():
    for t in range(52,68,2):
        b,ch=chord(t)
        low(t,b,.147)
        swell(t,'halo' if t<56 else 'strings',ch[1:5],.119)
        if t<60:
            swell(t,'choir',ch[2:6],.103)
        if t in (56,58):
            swell(t,'organ',ch[0:4],.104)
        strum(t,'felt',[b]+ch[:3],1.49,.148,.64,.043,.426)
        if t>=56:
            for j,k in enumerate([1,3,4,5,6,4,3,5]):
                note(t+j*.25,'felt' if t<64 else 'lute',ch[k]+12,.529,.097*(1.-.27*(j%2)),.41*sin(t+j*2.),.38,.218)
        if t>=60:
            beat(t,'kick',.29,0,.122);beat(t+.99,'tom',.28,.12,.33)
            for j in range(8):beat(t+j*.25,'shake',.053+.019*(j%2),-.33,.121,j%2)
        if t>=64:
            strum(t,'bow',ch[1:5],1.167,.096)
            for j in range(4):
                beat(t+.5*j,'snare',.084+.04*(t-64)+.029*j,.18,.218)
    tune(52.07,'felt',[(0,74,.99),(.763,78,1.),(1.5,81,1.34),(2.63,78,.81),(3.21,76,.39),(3.58,74,.38)],.144,0,.07,.61,.216)
    tune(56.03,'bell',reply,.106,12,.24,.37,.16)
    tune(56.,'strings',reply,.131,0,-.249,.38,.14)
    tune(60.,'lute',head,.171,0,.311,.27,.16)
    tune(60.,'felt',head,.156,0,-.24,.31,.17)
    tune(64.,'reed',lift,.133,0,-.172,.39,.114)
    tune(64.,'bell',lift,.115,12,.29,.37,.17)
    for j in range(14):
        beat(66+j*.125,'tom' if j%2==0 else 'snare',.117+j*.017,(-1)**j*.27,.21,j%4)
def finale():
    for t in range(68,86,2):
        b,ch=chord(t)
        bass(t,.39,1 if t<76 or t>=82 else 2)
        groove(t,1.,int(t%4==2))
        if t>=76:swell(t,'strings',ch[1:5],.097)
        for j in [0,.375,.75,1.25,1.5]:
            strum(t+j,'bright',ch[1:5],.267 if j!=1.5 else .411,.132 if j!=.375 else .091,.71,.002,.196)
        for j,k in enumerate([3,2,4,5,6,3,4,5,2,3,4,6,4,3,2,1]):
            note(t+j*.125,'pluck',ch[k]+12,.136,.075*(1.+.22*(j%2)),.49*sin(j*2.),.218,.166)
        if t>=80:
            strum(t,'choir',ch[2:6],1.81,.084)
    rise=[(0,76,.35),(.4,78,.176),(.633,80,.177),(.875,81,.245),(1.25,83,.41),(1.75,85,.23)]
    for t,notes,key in [(68,head,0),(72,top,0),(76,lift,0),(80,rise,0),(82,head,2)]:
        tune(t,'lead',notes,.237,key,-.042,.23,.16)
        tune(t,'bell',notes,.107,key+12,.18,.25,.112)
        tune(t,'key',notes,.127,key-12,-.24,.29,.087)
    for j in range(8):beat(81.+j*.125,'snare',.138+j*.039,(-1)**j*.33,.243,j%5)
    # Countermelody and elevated last cadence
    tune(76.,'bow',[(0,71,.71),(.8,74,.68),(1.51,78,.43),(2,76,.71),(2.77,73,.7),(3.5,76,.44)],.146,0,.61,.39,.09)
    tune(82.,'strings',[(0,80,.62),(.73,83,.78),(1.5,80,.36),(2,76,1.22),(3.38,73,.51)],.161,0,-.44,.36,.13)
    tune(82.,'chip',head,.051,14,.52,.316,.16)
    for j in range(40):
        beat(76.+j*.25,'open' if j%4==3 else 'shake',.092 if j%2 else .052,.73*(-1)**j,.18,j%3)
    strum(85.5,'felt',[40,52,59,64,68,71],2.4,.153,.67,.012,.53)
    swell(86.,'halo',[47,52,59,64,68],2.4*.049,1.8)
    swell(88.,'strings',[45,52,59,61,64],.065,1.34)
    tune(86.011,'felt',[(0,76,.81),(.764,73,.51),(1.26,71,.524),(1.94,69,.711),(2.75,64,.616)],.175,0,-.13,.52,.16)
    tune(86.078,'bell',[(0,76,.785),(1.27,71,.63),(1.92,69,.913)],.098,12,.29,.59,.198)
def compose():
    for fn in [opening,dance,middle,finale]:
        fn();print(fn.__name__,round(perf_counter()-start,2),flush=True)
if __name__=='__main__':
    compose()
    if '--dry' not in sys.argv:
        from effects import foley
        foley(D)
    D.finish()
