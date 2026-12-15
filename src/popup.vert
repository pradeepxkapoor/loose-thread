#include "party.inc"
in vec3 point,normal,uvMat,pivot;
uniform int shadowPass,layer;
out vec3 world,texcoord,rest;
out float reveal;
vec3 unspool(float z){
 float a=age();
 float k=ease(.67,2.106,a);
 float end=1.-ease(-2.,.3,z);
 float wave=1.-.77*k;
 float x=wave*(.534*cos(2.195*z+5.76*a)+.317*cos(1.21*z+2.45*a));
 float h=.13+(.66+.438*sin(1.48*z+4.436*a))*(1.-k);
 return vec3(x,h+abs(x)*sin(foldAngle())*.762+end*k*3.,z);
}
void main(){
 float k=float(gl_InstanceID);
 float a=age();
 vec3 p=point;
 texcoord=uvMat;rest=point;reveal=1.;
 if(layer==0){
   p=onPage(p);
 }else if(layer==1){
   float start=pivot.y;
   float g=.444+.176*h2(pivot.xz);
   float q=sat((a-start)/g);
   float r=bounce(q*q*(1.7-.7*q));
   float b=point.y;
   p.y=b*(.007+.993*r)+.018*(1.-r);
   p.z-=b*(1.-r)*(.092+.324*q);
   p.x+=.076*b*sin(q*PI)*sign(pivot.x);
   p=onPage(p);
   reveal=ease(.0,.519,q);
 }else if(layer==2){
   float id=pivot.x;
   float q=ease(2.363,2.76,a);
   float r=bounce((a-2.617-.077*id)/.576);
   if(id<-.5)r=bounce((a-2.24)/.61);
   p*=.01+.99*r;
   float spin=.329*(a-2.21)+.241*sq(max(0.,a-2.74));
   p.xy=rot(mix(spin,4.141,ease(5.91,6.27,a)))*p.xy;
   p+=spindle;
   p.y=6.86*q+(p.y-6.86)*q - .8*(1.-q);
 }else if(layer==3){
   vec3 center=unspool(p.z);
   vec3 f=normalize(unspool(p.z+.011)-center);
   vec3 u=normalize(cross(vec3(0,1,0),f)),v=cross(f,u);
   p=center+.094*(point.x*u+point.y*v);
   if(p.z< -2.66)p.y-=min(12.,(-2.66-p.z)*7.);
 }else if(layer==4){
   float s=ease(2.48+.118*pivot.x,3.43+.118*pivot.x,a);
   p.z+=.132*sin(p.x*4.1+p.z+a*6.4);
   p.y=p.y*s-.107*(1.-s);
   if(p.y>.56)p.y+=.061*sin(6.*a+point.x*2.81)*ease(.53,1.,s);
 }else if(layer==5){
   vec3 h=h3(k+12.616),v=h3(k+121.);
   float d=a-(2.33+.524*floor(h.z*4.)+.068*v.x);
   float w=max(0.,d);
   p.xy=rot(k+w*(3.+7.*h.x))*p.xy;
   p.yz=rot(k*.4+w*(6.+3.*h.z))*p.yz;
   p*=ease(.0,.253,d)*(.56+1.019*v.y);
   float s=sign(h.x-.5);
   vec3 b=vec3(s*(.04+8.34*v.z)+s*abs(h.x-.5)*9.1*w,1.141+(5.43+h.y*8.77)*w-(2.161+.849*v.z)*w*w,-6.22+v.x*9.21+(h.z-.17)*7.5*w);
   b+=vec3(.386*sin(4.*w+k),.1*sin(6.*w+k),.494*sin(w*3.7+5.*k));
   p+=b;
   texcoord.z=16.+floor(7.99*v.y);
 }else if(layer==7){
   float h=bounce((a-pivot.y)/.41);
   p.y*=h;p.x+=sin(a*3.54+pivot.x*1.34)*.097*p.y;
   p.y-=.062*(1.-h);
 }else if(layer==6){
   p.x+=a*.241;
   p.y+=.36*sin(a*1.4+pivot.x*7.);
   p.z+=.052*(p.x-pivot.x);
 }
 world=p;
 gl_Position=shadowPass==1?vec4(sunCoord(p-vec3(0,3,0),lamp,23.),1.):view(p,partyFrom(),partyTo(),optics(),roll());
}
