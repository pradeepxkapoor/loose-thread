#include "button.inc"
float stars(vec2 p,float n,float inset){
 float a=atan(p.y,p.x);
 vec2 u=rot(-floor(.5+a*n/TAU)*TAU/n)*p;
 return u.x+abs(u.y)*inset;
}
vec3 scene(vec2 p){
 vec3 line=rgb(0x1a1031),yellow=rgb(0xffe317),red=rgb(0xff284e),paper=rgb(0xfff4de),cyan=rgb(0x36cefa);
 vec2 pos=vec2(-.36+t*.369,.107*sin(t*6.3));
 vec2 q=p-pos;
 float a=atan(q.y,q.x);
 float r=length(q);
 vec2 radial=p-.521*pos;
 float s=cos(16.*atan(radial.y,radial.x)+.83*t);
 float halftone=length(fract(rot(.42)*p*69.)-.5);
 vec3 c=mix(cyan,paper,S(.17,.19,s));
 c=mix(c,line,.42*ease(.32,.245,halftone));
 c=mix(c,line,aa(.62+.31*h1(floor(a*21.+17.))+.062*sin(t*13.)-r));
 float b=stars(rot(.24*t)*q,17.,3.92);
 c=mix(c,line,aa(b-.69-.062*cos(t*13.)));
 c=mix(c,red,aa(b-.636-.062*cos(t*13.)));
 c=mix(c,line,.69*ease(.276,.211,halftone)*aa(b-.632));
 float y=q.y-.042*sin(q.x*14.+t*7.)-.085*sin(t*5.+q.x*7.);
 c=mix(c,line,aa(abs(y)-.021)*aa(q.x+.03));
 c=mix(c,red,aa(abs(y)-.012)*aa(q.x+.03));
 vec2 u=rot(-t*3.+.28)*q;
 float size=.342+.067*sin(t*PI*4.);
 float d=stars(rot(.15)*u,5.,1.42);
 c=mix(c,line,aa(stars(rot(.15)*u+vec2(.016,.053),5.,1.42)-size*1.14));
 c=mix(c,line,aa(d-size*1.113));
 c=mix(c,yellow,aa(d-size));
 c=mix(c,paper,.68*aa(d-size*.84));
 c=mix(c,yellow,aa(d-size*.776));
 float radius=.191+.032*sin(t*PI*4.)+.141*ease(1.,2.3,t);
 float cd=length(q);
 c=mix(c,line,aa(cd-radius-.033));
 c=mix(c,paper,aa(cd-radius-.018));
 c=mix(c,buttonFace(u/radius,line,red,yellow,paper,1.),aa(cd-radius));
 for(int j=0;j<25;j++){
  float k=float(j);
  vec3 h=h3(k+11.);
  float l=fract(h.x+t*.73);
  vec2 pt=q-dir(h.z*TAU)*(.22+.83*l);
  float m=stars(rot(k+t*6.)*pt,5.,1.62);
  float sz=(.023+.071*h.y)*sin(PI*l);
  c=mix(c,line,aa(m-sz*1.32));
  c=mix(c,j%2==0?paper:yellow,aa(m-sz));
 }
 return c+.08*(fb(p*162.)-.5);
}
