#include "button.inc"
vec3 scene(vec2 p){
 float phi=1.6*t-.67+.14*sin(T*4.);
 vec2 center=vec2(.49*sin(phi*2.27-1.76),.196*cos(phi*4.));
 vec2 u=p-center;
 float r=length(u);
 vec2 z=rot(.123+.053*sin(.72*t))*p;
 float y=8.5*(z.y+.128*sin(5.4*z.x-.51*t)+.093*sin(7.*z.x-4.*z.y+t*.46)+.115*exp(-6.*r));
 float w=.5+.28*cos(z.x*14.+6.*z.y-.55*t);
 float b=abs(fract(y)-.5)-.5*w;
 float aa0=max(fwidth(y)*.56,.0001);
 vec3 c=mix(rgb(0x191921),rgb(0xfff6df),ease(-aa0,aa0,b));
 c*=1.-.71*exp(-11.*length(p-center+vec2(.047,.087)));
 float rad=.144+.05*sin(4.*t);
 vec3 n=vec3(u/rad,sqrt(max(0.,1.-sd(u/rad))));
 vec3 m=normalize(vec3(-.42,.65,.48));
 vec3 orb=mix(rgb(0x890a1c),rgb(0xff3314),.42+.67*dot(n,m));
 orb+=.3*pow(sat(dot(n,normalize(m+vec3(0,0,1)))),22.)*vec3(1.,.62,.38);
 vec2 face=rot(-2.67*t)*u/rad;
 float lift=ease(.068,.52,t);
 vec3 cap=buttonFace(face,rgb(0x280e24),rgb(0xf41d10),rgb(0xffe887),c,.0);
 orb=mix(orb,cap,lift);
 return mix(c,orb,aa(r-rad));
}
