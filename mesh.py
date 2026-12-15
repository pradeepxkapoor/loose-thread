"""Mesh utilities. Triangles carry positions, smooth normals, uv + material, per-shard pivots."""
import localdeps
import numpy as np
from math import *
def unit(a):
    return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-12)
def sample_cubic(ctrl,res):
    z=np.array([ctrl[0],*ctrl,ctrl[-1]],float)
    a,b,c,d=z[:-3],z[1:-2],z[2:-1],z[3:]
    j=np.arange(res)[:,None,None]/res
    u=b+.5*(c-a+(2*a-5*b+4*c-d+(3*b-a-3*c+d)*j)*j)*j
    return np.vstack([u.transpose(1,0,2).reshape(-1,z.shape[1]),z[-1]])
def grid(u,v):
    return np.meshgrid(np.linspace(0,1,u+1),np.linspace(0,1,v+1))
def xyz(x,y,z):
    return np.stack(np.broadcast_arrays(x,y,z),axis=-1)
class Mesh:
    def __init__(self):self.parts=[]
    def render(self):
        return np.concatenate(self.parts,axis=0).astype('f4').reshape(-1,12)
    def tri(self,X,M,N=None,Q=None):
        x=np.array(X,float).reshape(-1,3,3)
        if N is None:N=unit(np.cross(x[:,1]-x[:,0],x[:,2]-x[:,0]))[:,None,:]
        if Q is None: Q=x.mean(axis=1,keepdims=True)
        self.parts.append(np.concatenate(np.broadcast_arrays(x,N,M,Q),axis=-1).reshape(-1,12))
    def surface(self,P,M,norm=None,chunk=1):
        a,b=P.shape[:2]
        if norm is None:norm=unit(np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1)))
        cells=np.arange(a*b).reshape(a,b)[:-1,:-1]
        indices=cells[...,None]+np.array([0,b,1,b,b+1,1])
        ids=indices.reshape(-1,3,1)
        pos=P.reshape(-1,3)[ids[...,0]]
        if chunk>1:
            uv=np.indices((a-1,b-1)).transpose(1,2,0)
            index=np.minimum((uv//chunk*chunk+chunk//2),np.array([a-1,b-1]))
            piv=np.repeat(P[index[:,:,0],index[:,:,1]].reshape(-1,1,3),2,axis=0)
        else:piv=None
        m=np.broadcast_to(M,P.shape).reshape(-1,3)[ids[...,0]]
        self.tri(pos,m,norm.reshape(-1,3)[ids[...,0]],piv)
    def lathe(self,points,mat,seg=48,sub=3,at=(0,0,0),squash=(1,1,1),chunk=3):
        coords=sample_cubic(points,sub)
        R,Y=coords[:,0:1],coords[:,1:2]
        u,v=grid(seg,len(coords)-1);a=u*2*pi
        X=xyz(R*np.cos(a),Y,-R*np.sin(a))
        nx=np.gradient(Y,axis=0);ny=-np.gradient(R,axis=0)
        n=unit(xyz(nx*np.cos(a),ny,-nx*np.sin(a))/squash)
        self.surface(X*squash+at,xyz(u,v,mat),n,chunk)
    def tube(self,points,mat,seg=20,sub=4,chunk=3,at=(0,0,0)):
        coords=sample_cubic(points,sub)
        x,y,r=[v[:,None] for v in coords.T]
        u,v=grid(seg,len(x)-1);a=u*2*pi
        tang=unit(np.gradient(coords[:,:2],axis=0))
        dx,dy=[v[:,None] for v in tang.T]
        n=xyz(dy*np.cos(a),-dx*np.cos(a),np.sin(a))
        p=xyz(x,y,0)+r[...,None]*n
        self.surface(p+at,xyz(u,v,mat),n,chunk)
    def ball(self,c,r,tag,l=18,m=10):
        u,v=grid(l,m);a=u*pi*2;b=v*pi
        n=xyz(np.sin(b)*np.cos(a),np.cos(b),np.sin(a)*np.sin(b))
        self.surface(n*r+c,xyz(u,v,tag),unit(n/r),3)
    def box(self,c,r,tag):
        x,y=grid(1,1)
        for i in range(3):
            for j in [-1,1]:
                P=np.roll(xyz(x*2-1,y*2-1,j),i,axis=-1)
                self.surface(P*r+c,xyz(x,y,tag),np.roll(xyz(x*0,y*0,j),i,axis=-1))
