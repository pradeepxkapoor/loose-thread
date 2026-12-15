#include "clockwork.inc"
in vec3 point,normal,uvMat,pivot;
uniform int layer,shadowPass;
out vec3 world,vn,texcoord;
flat out float variety;
void main(){
 float k=float(gl_InstanceID);
 vec3 h=h3(31.+k);
 float sec=T-48.;
 texcoord=uvMat;
 vec3 p=point,n=normal;
 float age=ease(-.42,1.75,sec);
 float leave=ease(1.12,2.44,sec);
 float angle=2.44+1.26*age+.197*sin(2.*sec)*ease(1.87,2.26,sec);
 float spin=sec*3.81;
 if(layer>0){
   p.y-=.269;
   float s=uvMat.y;
   if(layer==1){
     float w=ease(.054,.78,s);
     p.x+=w*(.22+.65*sin(1.91*sec+s*.61));
     p.xz*=.73+.537*s;
     p.y+=.24+.54*s;
     spin*=.811;
     p.y+=leave*(3.92+2.37*s);
     p.x+=leave*2.74*s;
   }else{
     p*=.121+.41*h.z;
     angle=h.z*19.;
     spin=h.x*39.+sec*1.76;
   }
 }
 p.xz=rot(spin)*p.xz;n.xz=rot(spin)*n.xz;
 float roll=layer==2?h.y*31.+sec:.26+.293*cos(min(sec,2.1)*2.37);
 p.yz=rot(roll)*p.yz;n.yz=rot(roll)*n.yz;
 p.xy=rot(-angle)*p.xy;n.xy=rot(-angle)*n.xy;
 if(layer==2){
    p+=vec3(6.17*h.x-3.09,4.46*h.y-2.281+.75*cos(sec*.8+3.2*k),-4.*h.x-1.21);
 }else{
    p+=mix(vec3(.181-.361*age,.084,-.14+.51*sin(sec*2.8)),vec3(drawingPoint()*(4.31-1.63*leave)/1.26,.0),ease(1.585,1.88,sec));
    p.xy+=vec2(1.1,1.42)*ease(3.521,4.032,sec);
 }
 vec3 l=normalize(vec3(.44,.79,.39));
 gl_Position=shadowPass==1?vec4(sunCoord(p,l,5.),1.):view(p,vec3(0,0,4.31-1.63*leave),vec3(0),1.26,0.);
 if(layer>0&&T>50.13)gl_Position=vec4(0,0,2,1);
 world=p;vn=n;variety=layer==2?k:0.;
}
