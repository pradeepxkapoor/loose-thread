#include "travel.inc"
uniform sampler2D art_roofs;
uniform sampler2D art_farcity;
uniform sampler2D art_veranda;
float height(float x){return 105.-28.*cos((x+t*147.)*.008)+8.*cos(t*3.21);}
float steep(float x){return atan(.224*sin((x+t*147.)*.008));}
vec3 scene(vec2 p){
 vec2 z=floor((p*270.)+vec2(240,135))+.5;
 float zoom=.784+.288*ease(.78,2.77,t)+.33*ease(3.08,4.45,t);
 vec2 u=floor((z-vec2(240,135))/zoom+vec2(240,133))+.5;
 float band=floor(z.y/7.)*7.;
 vec3 c=mix(rgb(0xffbe58),rgb(0xd94674),ease(147.,263.,band));
 c=mix(c,rgb(0x62366d),ease(217.,299.,band));
 vec2 cloud=z+vec2(t*7.1,0.);
 float r=fb(cloud*vec2(.018,.047))+.035*sin(z.y);
 if(r>.572)c=rgb(0xfb7956);
 if(r>.624)c=rgb(0xffbf72);
 if(r>.709)c=rgb(0xffffb3);
 vec2 bp=vec2(z.x+t*19.,z.y-7.*sin(t*2.14));
 c=over(c,dotMap(art_farcity,bp+vec2(89.,4.)));
 vec2 city=vec2(293.+z.x+t*86.,z.y-11.*cos(t*2.123)+32.);
 vec4 walls=dotMap(art_roofs,city);
 c=over(c,walls);
 c=mix(c,rgb(0xff9e48),.163);
 vec2 xz=u;
 float x=u.x;
 float coord=x+147.*t;
 vec2 cordPos=vec2(x,u.y-height(x));
 c=laundry(c,cordPos,coord-6.,t);
 if(abs(cordPos.y)<3.)c=rgb(0x41102c);
 if(abs(cordPos.y)<1.98)c=rgb(0xdc0d32)+.117*step(0.,cos(coord));
 float pos=126.+65.*t+.038*sq(t*6.);
 pos+=24.*sin(t*2.37);
 vec2 center=vec2(pos,height(pos)+1.);
 float d=(pos+147.*t)/15.;
 for(int j=1;j<=3;j++){
  float prev=pos-(j==1?0.:148.+130.*float(j-2));
  float next=pos-(148.+130.*float(j-1));
  vec2 lead=vec2(prev,height(prev)+1.)+rot(steep(prev))*vec2(j==1?-67.:-53.,15.);
  vec2 follow=vec2(next,height(next)+1.)+rot(steep(next))*vec2(53.,15.);
  float tie=seg(xz,lead,follow);
  if(tie<3.4)c=rgb(0x2a1733);
  if(tie<1.62)c=rgb(0xffca62);
 }
 for(int j=3;j>=0;j--){
   float a=pos-(j==0?0.:(148.+130.*float(j-1)));
   vec2 q=floor(rot(-steep(a))*(xz-vec2(a,height(a)+1.)))+.5;
   if(j==0)c=locomotive(c,q,d);else c=carriage(c,q,d);
 }
 vec2 stack=center+rot(steep(pos))*vec2(40.,78.);
 for(int j=20;j>=0;j--){
   float a=(float(j)+fract(t*11.5))/21.;
   float s=.11*t+a*2.;
   vec2 seed=h22(vec2(floor(t*11.5)-float(j),4.));
   vec2 qp=xz-stack-vec2(-a*248.+17.*a*sin(5.*s)-9.*a*seed.x,66.*sqrt(a)+23.*a*sin(s*7.)+17.*a*seed.y);
   float rr=4.+(13.+21.*seed.y)*a;
   float dst=length(qp);
   if(dst<rr+1.)c=mix(c,rgb(0xc97569),.68*ease(1.,.61,a));
   if(dst<rr)c=mix(c,rgb(0xffc88e),ease(1.,.64,a));
   if(length(qp-vec2(-.047,.33)*rr)<rr*.84)c=mix(c,rgb(0xfff5c5),ease(1.,.47,a));
 }
 vec2 deck=z+vec2(179.+t*148.,64.+17.*cos(t*2.));
 vec4 v=dotMap(art_veranda,deck);
 c=mix(c,v.rgb*vec3(.83,.745,.84),v.a);
 return c;
}
