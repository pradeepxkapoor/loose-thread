from mesh import *
from tram3 import rod
def instrument():
    m=Mesh()
    rod(m,[0,-6,0],[0,-.97,0],.363,.363,6,2,False)
    rod(m,[0,-.97,0],[0,-.309,0],.363,.107,6,3,False)
    rod(m,[0,-.309,0],[0,0,0],.107,.004,12,4,False)
    for y in [-1.24,-1.28,-1.41]:
        rod(m,[0,y,0],[0,y+.023,0],.367,.367,6,6,False)
    return m.render()
def curls():
    m=Mesh()
    u,v=grid(13,351)
    a=v*18.26
    r=(.334+u*.387)*(1.+v*.45)*(1.+.048*np.cos(13*a)+.016*np.cos(a*73.))
    y=-1.18+v*2.79-.455*u-.046*np.cos(a*13.)
    m.surface(xyz(r*np.cos(a),y,r*np.sin(a)),xyz(u,v,1))
    return m.render()
def layers():return [(1,instrument()),(1,curls()),(21,curls())]
