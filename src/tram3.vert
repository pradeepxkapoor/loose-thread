#include "train.inc"
in vec3 point,normal,uvMat,pivot;
uniform int shadowPass,layer;
out vec3 world,vn,texcoord;
void main(){
 vec3 p=point,n=normal;
 texcoord=uvMat;
 if(layer<2){
   float go=distanceRun();
   float idx=layer==0?0.:float(gl_InstanceID+1);
   float s=go;
   for(int j=0;j<int(idx);j++){
     float dz=length(course(s-1.43)-course(s-2.43));
     s-=4.398/dz;
   }
   if(uvMat.z>10.){
     mat2 wheel=rot(-go/.414);
     p.yz=pivot.yz+wheel*(p.yz-pivot.yz);
     n.yz=wheel*n.yz;
   }
   vec3 z=normalize(course(s-.088)-course(s+.088));
   vec3 x=normalize(cross(vec3(0.,1.,0.),z));
   vec3 y=cross(z,x);
   mat3 m=mat3(x,y,z);
   float slide=p.z;
   float slope=length(course(s+.5)-course(s-.5));
   vec3 center=.5*(course(s-1.32/slope)+course(s+1.32/slope));
   p=center+m*p;
   n=m*n;
 }
 if(layer==4){
   float k=float(gl_InstanceID);
   vec3 h=h3(k+99.);
   float age=fract(t*1.46+k/39.);
   float f=ease(.0,.19,age)*ease(1.,.68,age);
   float a=distanceRun()+1.17-age*6.53;
   vec3 loc=course(a)+vec3(.3*(h.x-.5)+1.46*age,2.641+3.37*age+.528*h.z*age,0.);
   vec3 co=course(distanceRun());vec3 ax=normalize(course(distanceRun()-.1)-course(distanceRun()+.1));
   vec3 top=co+2.655*cross(ax,normalize(cross(vec3(0,1,0),ax)))-1.17*ax;
   loc=mix(top,loc,ease(0.,.233,age));
   float r=(.116+age*.382)*(.8+.63*h.y)*f;
   p=p*r+loc;
 }
 world=p;vn=n;
 gl_Position=shadowPass==1?vec4(sunCoord(p-course(distanceRun()),trainKey,26.),1.):view(p,carriageCam(),carriageAim(),lens(),bank());
}
