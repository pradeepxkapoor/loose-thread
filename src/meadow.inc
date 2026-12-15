uniform sampler2D art_bloom;
uniform sampler2D art_trim;
#include "run.inc"
#include "linen.inc"
const vec2 badge=vec2(-.186365,-.112235);
vec3 badgeColor(vec3 dye,vec2 r,float closeness){
 // At macro distances re-draw the eight petals analytically in the source coordinates of pose 0.
 vec2 u=(r-badge)*760./1.64;
 float a=atan(u.y,u.x)-.226893;
 float rr=length(u);
 vec2 v=rr*dir(mod(a+.392699,.785398)-.392699);
 vec2 p=(v-vec2(12,0))/vec2(11.,4.6);
 float dis=length(p);
 float mask=ease(1.02,.972,dis);
 float base=ease(1.19,1.032,dis)*ease(7.7,7.19,rr);
 vec3 face=mix(dye,rgb(0xffedbe),ease(1.412,1.08,dis));
 vec3 petal=mix(rgb(0xab0629),rgb(0xf72125),.6+.39*sin(p.y*4.+.4));
 petal+=vec3(.104,.158,.066)*ease(.106,.013,abs(p.y));
 float gold=ease(.048,.014,abs(dis-.821))*ease(9.,16.,v.x);
 petal=mix(petal,rgb(0xffb835),gold);
 face=mix(face,petal,mask);
 face=mix(face,rgb(0xfbbb46),ease(7.75,7.39,rr));
 face=mix(face,rgb(0x145663),ease(7.16,6.81,rr));
 face=mix(face,rgb(0xfff3cc),ease(3.27,3.,length(u-vec2(-.76,1.114))));
 return mix(dye,face,closeness*ease(26.,23.56,rr));
}
vec3 meadow(vec2 p,float sec,float closeness){
 float k=runnerId(sec);
 float g=ease(1.42,2.56,sec);
 float x=.19*sq(max(0.,sec-1.31))+.54*max(0.,sec-1.86);
 float s=1.193-.34*ease(-.67,1.99,sec);
 vec2 z=rot(.113-.049*sec)*p/s;
 z.y+=.017*sin((z.x+sec*.227)*7.2)+.007*sin(z.y*17.-2.3*sec)+.151*(1.-ease(-.62,1.46,sec));
 vec2 q=z+vec2(x,0);
 vec3 base=cloth(q);
 vec2 uv=vec2(1.-abs(fract(q.x/aspect.x*.5+.25)*2.-1.),q.y+.5);
 vec4 garden=stamp(art_bloom,uv);
 vec4 shade=stamp(art_bloom,uv+vec2(-.002,.008));
 garden.a*=1.-.47*g*(1.-ease(.145,.52,abs(z.y)));
 vec3 c=mix(base*(1.-shade.a*.32),embroider(garden.rgb,q,1.,1.),garden.a);
 vec2 u=(p-rider(sec))/sizeH(sec);
 u.y+=-.049*(1.-g)+.031*g*sin(3.72*sec);
 vec2 r=rot(.012+.076*g*sin(sec*3.3))*u;
 vec4 hare=pose(r,k);
 vec4 under=pose(r+vec2(-.017,.023)+.008*(nx(r*55.)-.5),k);
 c*=1.-under.a*.66;
 vec3 dye=hare.rgb;
 if(closeness>0.)dye=badgeColor(dye,r,closeness);
 vec3 top=embroider(dye*.916,r,1.04,1.);
 top*=1.+closeness*.071*(n2(r*7200.)-.5);
 c=cord(c,r,sec,1.);
 c=mix(c,top,hare.a);
 vec2 v=z*vec2(.95,.79)+vec2(x*1.38,.057+.024*g*cos(5.*sec+z.x*6.));
 vec2 fuv=vec2(1.-abs(fract(v.x/aspect.x*.5+.25)*2.-1.),v.y+.5);
 fuv.y=max(.003,fuv.y);
 vec4 trim=stamp(art_trim,fuv);
 c*=1.-.43*stamp(art_trim,fuv+vec2(-.008,.016)).a;
 c=mix(c,embroider(trim.rgb,v,1.,1.),trim.a);
 vec2 m=p*vec2(8.,6.)+vec2(x*.6,-.135*sec);
 vec2 h=h22(floor(m));
 float d=length(fract(m)-.14-.72*h);
 c+=vec3(1.,.65,.25)*sq(.5+.5*sin(h.x*13.+4.2*sec))*(.22*gauss(d*12.)+1.2*gauss(d*52.))*step(.46,h.y);
 return c;
}
