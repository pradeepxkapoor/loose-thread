#include "sanctuary.inc"
in vec3 point,normal,uvMat,pivot;
uniform int shadowPass,layer;
out vec3 world,vn,texcoord;
flat out float unitId;
void main(){
 float k=float(gl_InstanceID);
 vec3 p=point;
 vec3 c=carriage();
 vec3 n=normal;
 if(layer==0){
    p.z+=6.-k*6.;
 }else{
    vec3 h=h3(k+39.);
    float spin=t*2.76+h.x*TAU;
    mat2 turnx=rot(spin),turnz=rot(k+t*2.);
    p.xz=turnx*p.xz;p.xy=turnz*p.xy;
    n.xz=turnx*n.xz;n.xy=turnz*n.xy;
    p*=h.z*.97+.21;
    p+=vec3(9.65*h.x-4.73+.57*cos(spin),14.*h.y+.816*sin(t*3.79+k),-71.*h.z);
 }
 vn=n;world=p;texcoord=uvMat;unitId=k;
 gl_Position=shadowPass==1?vec4(sunCoord(p-c-vec3(0.,4.,-9.),lamp,23.),1.):view(p,c,gaze(),lensVault(),tiltVault());
}
