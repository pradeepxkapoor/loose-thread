"""Cedar spirals, fluted vaults and an inlaid floor. One bay instanced down the nave."""
from mesh import *
from tram3 import rod
def spiral(m,base,axis,a,b,size,height,turns,tag,angle=0,fan=1.):
    u,v=grid(7,int(86*turns))
    t=angle+v*turns*2*pi
    scallops=1.+.034*np.cos(t*13.)-.018*np.abs(np.sin(t*26.))
    radius=size*(.316+u*.748)*scallops*(1.-.055*np.sin(t*1.877))
    lift=height*v+size*(.56*(1.-u)+.046*np.sin(t*13.))
    radius*=fan
    p=base+radius[...,None]*(np.cos(t)[...,None]*a+np.sin(t)[...,None]*b)+lift[...,None]*axis
    m.surface(p,xyz(u,v,tag))
def strip(m,route,w,tag,rip,elevation=0.,sections=72,rad=1):
    u,v=grid(7,sections)
    x,y,z=route(v)
    center=xyz(x,y,z)
    direction=unit(np.gradient(center,axis=0))
    n=np.array([0,0,1]) if rad else np.array([1,0,0])
    across=unit(np.cross(direction,n));normal=np.cross(direction,across)
    a=(u-.5)*w*(1.+.043*np.cos(2*pi*v*rip))
    b=w*(.093*np.sin(v*rip*2*pi)+.59*(u-.5)**2+.32*np.cos(v*pi*2+elevation))
    m.surface(center+a[...,None]*normal+b[...,None]*across,xyz(u,v,tag))
def bay():
    m=Mesh()
    for side in [-1,1]:
        x=6.61*side
        for d in [0,1]:
            if d==0:cx,z,r=x,0,.85
            else:cx,z,r=10.42*side,-3.4,.556
            top=11.1+2.21*d
            rod(m,[cx,0,z],[cx,top,z],r,r,6,31+d)
            rod(m,[cx,top,z],[cx,top+2.18,z],r,r*.27,6,17)
            rod(m,[cx,top+2.18,z],[cx,top+3.19,z],r*.27,.01,6,32)
            for y,s,l in [(0,1.42,.32),(.32,1.21,.36),(.68,1.1,.18),(top-.29,1.03,.153),(top-.119,1.04,.08)]:
                rod(m,[cx,y,z],[cx,y+l,z],s*r,s*r,12,23)
            spiral(m,[cx,.71,z],[0,1,0],[1,0,0],[0,0,1],r*2.39,top-.269,3.41,1+d,1.3+side)
        # Curling corbels that carry the two halves of the vault
        spiral(m,[4.69*side,9.,-.961],[0,0,1],[side,0,0],[0,1,0],2.02,1.48,1.26,5,1.23)
        for n in [-1,1]:
            def pier(v):
                return side*(6.59-6.61*v**1.64),7.41+10.63*(1.-(1.-v)**1.42),n*3.07*v
            strip(m,pier,1.93,10+n,11,n*.61,102)
        def bishop(v):
            return side*(6.49-6.6*v**1.76),8.61+9.54*(1.-(1.-v)**1.37),.0*v
        strip(m,bishop,2.16,3,16,1.9,141)
        for d in [-1,1]:
            def cross(v):
                return x+side*.47*np.cos(v*pi),7.34+4.317*np.sin(v*pi/2),d*3.042*v*v
            strip(m,cross,1.12,8,9,.26,80,0)
        for i in range(9):
            def fan(v):
                a=i/8
                return side*(8.32-8.78*v**1.4),10.749+8.614*np.sin(v*1.48),5.9*(a-.5)+.46*np.sin(v*pi*2.+a*2.)
            strip(m,fan,1.11,7+i%3,11,.54*i,59)
        # Short stanchions outlining the side aisles
        rod(m,[side*6.1,.22,-3.],[side*6.1,.22,3.],.12,.12,8,23)
        for z in [-2.66,-2.,-1.345,1.34,2.,2.66]:
            rod(m,[side*6.141,.0,z],[side*6.141,1.8,z],.109,.109,6,31)
            rod(m,[side*6.141,1.8,z],[side*6.141,2.1,z],.109,.008,6,17)
        for i in range(2):
            sideX=side*(3.91+i*.51)
            rod(m,[sideX,0.,-3.],[sideX,.0,3.],.051,.051,8,23)
    m.box([0,-.253,0],[14.,.25,3.005],40)
    return m.render()
def scatter():
    m=Mesh()
    spiral(m,[0,-.28,0],[0,1,0],[1,0,0],[0,0,1],.327,.56,1.23,14)
    return m.render()
def layers():
    return [(16,bay()),(188,scatter())]
