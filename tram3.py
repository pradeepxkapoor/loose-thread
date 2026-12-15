"""The line over the rooftops becomes a toy railway above fields of pencils."""
from mesh import *
from random import Random
def rod(m,base,top,r1,r2,n,mat,cap=True):
    a=np.array(top)-base
    ax=unit(a)
    right=unit(np.cross(ax,np.array([0.,0.,1.]) if abs(ax[2])<.85 else [0.,1.,0.]))
    up=np.cross(ax,right)
    i=np.arange(n+1)
    rings=[]
    for radius,center in [(r1,base),(r2,top)]:
        d=2*pi*i/n
        rings.append(np.atleast_2d(center)+radius*(np.cos(d[:,None])*right+np.sin(d[:,None])*up))
    r,s=rings
    def facet(p,q):
        m.tri(p,q)
    for j in range(n):
        facet([r[j],r[j+1],s[j]],[(0,0,mat),(1,0,mat),(0,1,mat)])
        facet([s[j],r[j+1],s[j+1]],[(0,1,mat),(1,0,mat),(1,1,mat)])
        if cap:
            facet([top,s[j],s[j+1]],(0,1,mat))
            facet([base,r[j+1],r[j]],(0,0,mat))
def curvepath(x):
    return 3.97*np.sin(.167*x-.6),2.3*np.cos(.157*x+1.61)
def along(x):
    a,b=curvepath(x)
    return np.array([a,b,-x])
def engine(wagon=False):
    m=Mesh()
    box=m.box
    # chassis, foot board and brass pinstripes
    box([0,.65,0],[.81,.133,1.911],3)
    box([0,.594,0],[.88,.041,1.95],2)
    box([0,.74,0],[.817,.061,1.89],4)
    box([0,.59,.331 if not wagon else 0],[.145,.127,2.18 if not wagon else 2.51],3)
    if not wagon:
        # lacquered red boiler
        rod(m,[0,1.236,-1.51],[0,1.236,.69],.628,.626,20,1)
        for z in [-1.54,-.59,.36]:
            rod(m,[0,1.236,z-.045],[0,1.236,z+.045],.665,.665,20,2)
        rod(m,[0,1.236,-1.636],[0,1.236,-1.583],.461,.483,20,3)
        rod(m,[0,1.43,-1.788],[0,1.43,-1.606],.198,.207,12,6)
        for sign in [-1,1]:
            rod(m,[.671*sign,1.32,-1.51],[.671*sign,1.32,.64],.041,.041,8,2)
        # funnels
        for z,b in [(-1.17,.67),(-.38,.23),(.142,.22)]:
            rod(m,[0,1.79,z],[0,1.79+b,z],.219,.179,12,3 if z<-1 else 2)
            if z<-1:
                rod(m,[0,2.21,z],[0,2.601,z],.174,.353,14,4)
                rod(m,[0,2.6,z],[0,2.67,z],.363,.36,14,2)
                rod(m,[0,2.67,z],[0,2.699,z],.264,.261,14,3)
            else:m.ball([0,1.79+b,z],(.19,.155,.19),2,12,7)
        for j in range(-4,5):
            rod(m,[j*.175,.57,-1.858],[j*.207,.158,-2.18],.043,.043,7,1)
    c=0 if wagon else 1.176
    r=1.801 if wagon else .631
    box([0,1.17,c],[.763,.4,r],1)
    box([0,1.455,c],[.771,.049,r+.033],2)
    box([0,1.923,c],[.709,.42,r-.064],5)
    for z in [c-r,c+r]:
        for x in [-.711,0.,.711]:
            box([x,1.932,z],[.06,.5,.064],4)
    for x in [-.751,.751]:
        for z in np.linspace(c-r,c+r,8 if wagon else 3):
            box([x,1.95,z],[.036,.42,.051],1)
        box([x,2.251,c],[.05,.052,r],2)
        box([x,1.64,c],[.051,.064,r],4)
    box([0,2.429,c],[.892,.116,r+.119],3)
    box([0,2.534,c],[.833,.06,r+.064],7)
    box([0,2.298,c],[.87,.031,r+.117],2)
    for sign in [-1,1]:
        for z in [-1.308,-.443,.422,1.288]:
            k=len(m.parts)
            rod(m,[.57*sign,.404,z],[.824*sign,.404,z],.403,.403,18,11)
            rod(m,[.82*sign,.404,z],[.861*sign,.404,z],.367,.367,18,12)
            rod(m,[.86*sign,.404,z],[.878*sign,.404,z],.297,.297,18,11)
            for j in range(6):
                a=j*pi/3
                rod(m,[.887*sign,.404,z],[.887*sign,.404+.318*cos(a),z+.318*sin(a)],.041,.03,5,13)
            m.ball([.894*sign,.404,z],(.051,.092,.092),12,8,6)
            for part in m.parts[k:]:part[:,9:12]=[.678*sign,.404,z]
    return m.render()
def track():
    m=Mesh()
    u,v=grid(7,367)
    s=v*133.-29.
    x,y=curvepath(s)
    for side in [-1,1]:
        a=u*2*pi
        m.surface(xyz(x+(.683*side+.125*np.sin(a))/np.sqrt(1+(.663*np.cos(.167*s-.6))**2),y-.115+.125*np.cos(a),-s+(.683*side+.125*np.sin(a))*.663*np.cos(.167*s-.6)/np.sqrt(1+(.663*np.cos(.167*s-.6))**2)),xyz(u,v,17))
    for j in range(-24,144):
        d=j*.724
        x,y=curvepath(d)
        p=len(m.parts)
        center=along(d)-[0,.279,0]
        m.box([0,0,0],[1.11,.085,.14],2 if j%9==0 else 18)
        k=unit(along(d-.2)-along(d+.2))
        r=unit(np.cross([0,1,0],k))
        m0=np.array([r,np.cross(k,r),k])
        for part in m.parts[p:]:
            part[:,:3]=part[:,:3]@m0+center
            part[:,3:6]=part[:,3:6]@m0
        if j%24==0:
            m.box([x,y-11.36,-d],[.334,11.,.36],4)
    return m.render()
def pencils():
    m=Mesh()
    rng=Random(115)
    U=rng.uniform;I=rng.randrange
    for i in range(515):
        z=U(-11,105)
        x,y=curvepath(z)
        side=1 if i%2==0 else -1
        w=U(.35,1.38)
        dist=U(5.31,36.)
        if i%4==0 or i%4==3:dist=U(5.21,10.91)
        if side>0 and z<19:dist+=8.76
        if z<12:dist+=2.
        dist=max(dist,6.2+2.72*max(0.,1.-abs(z-24.)/17.))
        if i%11==0 and z>20:dist+=4.
        x+=side*dist
        y=U(-4.5,8.4)+dist*.088
        if i%13==0:y+=4.26
        dx=U(-.28,.28);dz=U(-.197,.197)
        tip=np.array([x,y,-z])
        d=unit(np.array([dx,1,dz]))
        c=30+I(10)
        rod(m,tip-25*d,tip-3.77*w*d,w,w,6,c,False)
        rod(m,tip-3.77*w*d,tip-1.08*w*d,w,.286*w,6,43,False)
        rod(m,tip-1.08*w*d,tip,.286*w,.016*w,6,c,False)
        rod(m,tip-(3.81*w+.151)*d,tip-3.81*w*d,w*1.011,w*1.011,6,2,False)
    return m.render()
def puff():
    m=Mesh()
    m.ball((0,0,0),(1.,1.,1.),24,9,5)
    return m.render()
def layers():
    return [(1,engine()),(4,engine(True)),(1,track()),(1,pencils()),(39,puff())]
