#include "clockwork.inc"
vec3 smallGear(vec3 c,vec2 p,float n,float spin,int plate){
 vec2 q=rot(spin)*p;
 float a=atan(q.y,q.x);float r=length(p);
 float d=gear(q,n);
 float k=cos(a*4.+p.x*.5+T*.97);
 float f=mod(a*24./PI,1.);
 vec3 brass=mix(rgb(0x8a3416),rgb(0xffde74),.5+.37*k+.28*cos(a*9.131+T));
 if(plate==1)brass=mix(rgb(0x0f2f44),rgb(0x1ebcb4),.48+.44*cos(a*7.+T));
 vec3 edge=vec3(1.,.94,.61)*exp(-abs(d)*56.);
 vec3 color=brass+edge;
 color*=.71+.31*ease(.003,.033,abs(d));
 color+=.44*fineLine(r-.872,.0051);
 color*=1.-.6*fineLine(r-.902,.0039);
 color+=.71*fineLine(r-.162,.009);
 float shadow=1.-ease(.0,.083,gear(q+vec2(.011,.027),n));
 c=mix(c*(1.-.69*shadow),color,strokeInk(d,.0));
 c=mix(c,rgb(0x180d21),strokeInk(r,.123));
 c=mix(c,rgb(0xff6311)+vec3(.76,.84,.63)*gauss(24.*length(q-vec2(-.031,.04))),strokeInk(r,.076));
 return c;
}
vec3 works(vec2 q){
 float rad=length(q);
 vec3 c=mix(rgb(0x061727),rgb(0x633817),.36+.24*sin(rad*1.77));
 float a=atan(q.y,q.x);
 c+=vec3(.77,.462,.18)*ease(74.,82.,rad)*ease(.56,.85,sin(a*48.-T*4.177));
 c+=vec3(.587,.311,.098)*gauss(.81*(rad-77.));
 c=smallGear(c,(q-vec2(4.7,-14.1))/69.8,41.,T*.491,1);
 c=smallGear(c,(q-vec2(48.,-38.))/19.9,13.,T*2.52,0);
 c=smallGear(c,(q+vec2(57.,-44.))/20.,15.,T*2.33,0);
 c=smallGear(c,(q-vec2(36,29))/47.,24.,T*1.26,0);
 c=smallGear(c,(q+vec2(16,-53))/15.,11.,-T*3.31,1);
 c=smallGear(c,(q+vec2(31,8))/36.,18.,-T*1.71,0);
 c=smallGear(c,(q+vec2(-12,43))/26.,14.,T*2.27,1);
 c=smallGear(c,(q+vec2(45,53))/19.,11.,T*2.83,0);
 c=smallGear(c,q/21.2,11.,-T*3.59,0);
 return c;
}
