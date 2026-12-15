#include "run.inc"
uniform sampler2D art_rush;
uniform sampler2D art_sumi;
vec4 tile(sampler2D art,vec2 q){
 q.x=1.-abs(fract(q.x*.5)*2.-1.);
 return stamp(art,q);
}
vec3 scene(vec2 p){
 float sec=beatTime();
 vec2 z=rot(.04+.076*sin(t*1.75))*p;
 vec2 w=z+vec2(t*.24,0);
 float f=.48*fb(w*3.)+.29*fb(w*27.)+.13*fb(w*124.)+.16*n2(w*1004.);
 vec3 moon=vec3(1.,.944,.836);
 vec3 col=moon*(.805+.32*f);
 for(int i=0;i<3;i++){
   float j=float(i);vec2 k=z*vec2(.55,1.)/(.66+j*.27);
   vec4 a=tile(art_rush,k+vec2(.75-t*(-.047-j*.106),.81-j*.145));
   float cut=1.-ease(.98,.62- .2*j,f+.31*(1.-length(z)));
   col=mix(col,a.rgb,(.074+.235*sq(j*.51))*a.a*(.51+.64*cut));
 }
 float speed=t*1.09;
 vec2 g=z+vec2(speed,0);
 float h=-.19+.041*sin(g.x*3.)+.031*(f-.5);
 vec4 brush=tile(art_sumi,vec2(g.x*.302+.34,(g.y-h)*1.19+.62));
 col=mix(col,brush.rgb,brush.a*ease(h+.186,h-.04,g.y));
 col+=.31*(f-.46)*sat(1.-g.y);
 vec2 u=(p-rider(sec))/sizeH(sec);
 u.y+=.031*sin(3.72*sec);
 vec2 r=rot(.012+.076*sin(sec*3.3))*u;
 r+=.007*(nx(r*68.)-.5)+.006*(nx(r*243.)-.5)+.012*(nx(r*18.)-.5);
 float k=runnerId(sec);
 vec4 hare=pose(r,k);

 float lum=dot(hare.rgb,vec3(.23,.56,.21));
 vec3 ink=mix(rgb(0xf9dec0),rgb(0x0e1218),ease(.34,.94,lum+.19*(f-.5)));
 ink*=.58+.85*f;
 float sp=fb(r*vec2(13.,88.)+4.31);
 ink=mix(ink,moon,.31*ease(.53,.79,sp)+.25*ease(.536,.19,sp));
 for(int i=1;i<4;i++){
   float j=float(i);
   vec4 b=pose(r+vec2(.104*j*sp,.001),k);
   col=mix(col,rgb(0x1a131c),ease(.41,.764,sp)*b.a*.51);
 }
 col=cord(col,r,sec,1.36);
 ink=mix(ink,vec3(.08,.036,.057),ease(.181,.098,lum));
 col=mix(col,ink, hare.a);
 col=mix(col,rgb(0xbf2012),ease(.17,.54,hare.r-hare.g)*hare.a);
 for(int j=0;j<3;j++){
   float i=float(j);
   vec2 b=(z+vec2(t*(.47+.284*i),.48-.23*i+.07*sin(z.x*6.3+t*1.7)))*vec2(11.+8.*i,19.+6.*i);
   vec2 m=h22(floor(b));
   vec2 d=fract(b)-.3-.4*m;
   float a=length(d*vec2(.56,1.));
   float r=(.031+.141*sq(m.x))*ease(.13,-.4,p.y-.08*cos(4.*p.x+t));
   col=mix(col,m.y<.45?rgb(0xc21c08):rgb(0x11151c),.863*ease(.018,-.017,a-r));
 }
 vec4 reed=tile(art_rush,z*vec2(.32,.705)+vec2(.222+speed*.52,-.056+.059*sin(speed*3.)));
 col=mix(col,reed.rgb,reed.a*.876);
 return col;
}
