#include "meadow.inc"
vec3 scene(vec2 p){
 float sec=beatTime();
 vec2 center=rider(sec)+sizeH(sec)*(rot(-.012)*badge+vec2(0.,.049));
 float s=ease(-3.88,-1.18,sec);
 float mag=exp(2.317*(1.-s));
 float weight=ease(1.,3.,mag);
 float pan=ease(-2.96,-1.38,sec);
 vec2 u=rot(-.095*sin(s*PI)+.156*ease(-3.61,-3.96,sec))*p/mag;
 u+=center*(1.-pan);
 vec3 c=meadow(u,sec,weight);
 float r=length(p);
 c+=vec3(1.,.534,.091)*.191*weight*gauss(7.*(r-.861+1.61*s));
 return c;
}
