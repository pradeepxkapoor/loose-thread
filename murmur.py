"""Winged teaspoons. Concave silver bowls, engraved stems and hinged shards of Delft china."""
from mesh import *
def spoon(detail):
    m=Mesh()
    u,v=grid(13*detail,3*detail)
    a=2*pi*u
    r=v+.00001
    x=r*np.cos(a);y=r*np.sin(a)
    m.surface(xyz(.94+.638*x,.443*y*(1.+.19*x),.224*(v**2-.77)),xyz(u,v,1))
    u,v=grid(9*detail,12*detail)
    a=u*2*pi
    b=(.063+.046*v+.074*np.exp(-((v-.89)*10)**2)+.024*np.exp(-((v-.05)*17)**2))*np.minimum(1.,np.sqrt(17.*(1.001-v)))
    m.surface(xyz(.39-2.19*v,b*np.sin(a),.024+.051*np.cos(a)+.044*np.sin(v*7.)),xyz(u,v,2))
    if detail>1:
        for j in range(3):
            m.ball((-.24-j*.157,0,.115),(.085,.085,.085),3,14,8)
        u,v=grid(66,8)
        a=u*2*pi;b=v*2*pi
        m.surface(xyz(.94+(.636+.013*np.cos(b))*np.cos(a),(.443+.013*np.cos(b))*np.sin(a)*(1.+.19*np.cos(a)),.052+.013*np.sin(b)),xyz(u,v,4))
    for k in [-1,1]:
        count=11 if detail>1 else 5
        for j in range(count):
            f=j/(count-1)
            u,v=grid(2*detail,3*detail)
            a=.03+1.14*f
            L=(1.46-.17*f+.285*sin(5.*f))*(1.-.16*f)
            x=(u-.5)*(.355-.120*f)*np.sin(pi*(v*.94+.049))**.65*(11/count)**.74
            z=L*v
            b=.088+(u-.5)**2*.111+.131*np.sin(v*pi)+.093*(1.-f)
            m.surface(xyz(-.122 +.312*(1.-f) -z*sin(a)+x*cos(a)+.19*v*v,
                          k*(.042+z*cos(a)+x*sin(a)), b+.031*np.sin(u*3.14)),xyz(u,v,10+(0 if k==1 else 12)+j))
    return m.render()
def layers():
    return [(1,spoon(4)),(344,spoon(1))]
