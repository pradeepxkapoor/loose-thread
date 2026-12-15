#include "sanctuary.inc"
uniform sampler2D original;
vec3 scene(vec2 p){
 vec3 o=carriage();
 vec3 rd=ray(o,gaze(),rot(-tiltVault())*p,lensVault());
 vec4 a=texture(original,vUV);
 float power=0.;
 float len=min(a.w*74.,23.);
 float delta=len/30.;
 float jitter=n2(gl_FragCoord.xy);
 for(int j=0;j<30;j++){
   vec3 w=o+rd*delta*(float(j)+jitter);
   float l=w.z+(6.8-w.x)*lamp.z/lamp.x;
   float h=w.y+(6.8-w.x)*lamp.y/lamp.x;
   float k=abs(fract(l/6.+.5)-.5);
   power+=ease(.258,.362,k)*ease(11.,7.4,h)*ease(1.,4.,h)*delta;
 }
 vec3 c=a.rgb+vec3(.056,.045,.026)*power;
 float depth=1.;
 for(int i=0;i<3;i++){
    float k=float(i);
    vec2 u=(p+vec2(t*.041,-.081*t)/(k+1.))*vec2(13.,8.)+43.*k;
    vec2 r=h22(floor(u));
    float d=length(fract(u)-.19-.62*r);
    c+=vec3(1.,.721,.257)*r.x*gauss((22.+18.*k)*d)*sq(.5+.5*cos(3.*t+r.y*31.));
 }
 return c*vec3(.921,.95,1.02);
}
