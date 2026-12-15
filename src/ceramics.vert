#include "tea.inc"
in vec3 point,normal,uvMat,pivot;
uniform int shadowPass,layer;
out vec3 world,vn,coord,local;
flat out float obj,material,partSeed;
void main(){
 float id=float(gl_InstanceID+layer);
 obj=id;
 material=uvMat.z;coord=uvMat;
 local=point;
 float phase=TAU*((T-burstTime(id))*1.5+h1(id)*.81);
 float jump=abs(sin(phase));
 float explodeT=burstTime(id);
 vec3 p=point,n=normal;
 int mat=int(material);
 partSeed=.0;
 if(layer!=2){
   if(mat==3||mat==4){
     p.y+=.29*pow(jump,4.)+.17*ease(16.,16.64,T);
     p.xy=rot(.117*sin(phase*2.)*jump)*p.xy;
   }
   if(mat>=10){
     float leg=mod(material-10.,4.);
     float signX=mod(leg,2.)==0.?1.:-1.;
     float signZ=leg>1.5?1.:-1.;
     float f=signX*signZ;
     float a=.97*sin(phase-.54)*f;
     p.xy=rot(a)*p.xy;
     n.xy=rot(a)*n.xy;
     p+=vec3(.419*signX,-.77,.39*signZ);
     p.x+=.081*sin(phase+.56)*f;
   }
   float side=.126*cos(phase);
   float spin=.188*sin((T-explodeT)*2.36+h1(id)*62.);
   p.xy=rot(side)*p.xy;n.xy=rot(side)*n.xy;
   p.xz=rot(spin)*p.xz;n.xz=rot(spin)*n.xz;
   float scale=id==0.?1.:.68+.326*h1(id+.996);
   if(explodeT>.0){
     vec3 h=h3(dot(pivot,vec3(.439,.762,.111))+id);
     partSeed=h.x;
     vec3 center=pivot;center.xy=rot(side)*center.xy;center.xz=rot(spin)*center.xz;
     if(mat>=10)center=vec3(0,-1,0);
     vec3 v=normalize(center+(.77*h-.386))*vec3(2.91,1.7,4.2);
     v.y+=2.8+2.47*h.y;v.z+=1.54*h.x;
     p-=center;
     mat2 a=rot(explodeT*(h.y*22.-9.)),b=rot(explodeT*(h.z*21.-13.));
     p.xy=a*p.xy;p.yz=b*p.yz;
     n.xy=a*n.xy;n.yz=b*n.yz;
     p+=center+v*explodeT;
     p.y-=.978*explodeT*explodeT;
     p.x+=explodeT*explodeT*.641;
   }
   p.y+=1.285+.321*jump+.057*sin(phase);
   p=potLoc(id)+scale*p;
 }
 world=p;vn=n;
 gl_Position=shadowPass==1?vec4(sunCoord(p,key,12.),1.):view(p,potCam(),potAim(),teaLens,tiltCam());
}
