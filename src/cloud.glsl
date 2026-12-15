vec3 heaven(vec2 p){
 p=rot(-.11+.088*t)*p;
 vec3 sky=mix(rgb(0xfdb5b1),rgb(0x2776d2),ease(-.31,.28,p.y));
 sky=mix(sky,rgb(0x18278b),ease(.09,.58,p.y));
 sky+=vec3(.126,.18,.15)*fb(vec2(p.x*1.4+t*.34,p.y*33.));

 for(int i=0;i<4;i++){
  float l=float(i);
  float mirror=mod(l,2.)==0.?1.:-1.;
  vec2 q=p*vec2(mirror,1.)-vec2(.031*t*mirror*(l+1.),0.);
  q=(q-vec2(.62,-.062-l*.108))*(1.6+l*.29);
  float r=length(q*vec2(1.16,.85));
  float v=fb(q*2.72-.047*t);
  float n=fb(q*4.+.48*v+vec2(.04*t,3.*l));
  float d=r-.55+.38*(v-.5)+.61*(n-.45)+.082*fb(35.*q);
  d=min(d,q.y+.43+.22*l+.31*fb(q*3.3)+.12*n);
  vec3 c=mix(rgb(0xf4899a),rgb(0x564394),ease(.03,-.85,q.y));
  float light=q.y*.69+.33*n+.09*fb(q*9.);
  c=mix(c,rgb(0xffc9af),ease(.27,.28,light));
  c=mix(c,rgb(0xffefe2),ease(.41,.42,light));
  c=mix(c,rgb(0xfde0c6),ease(-.072,-.043,d));
  c=mix(c,rgb(0xfffbdf),ease(-.031,-.019,d));
  c=mix(c,c*vec3(.8,.83,.97),.17*l);
  sky=mix(sky,c,aa(d));
 }
 return sky;
}uniform sampler2D art_whistle;
uniform sampler2D art_coach;
#include "travel.inc"
vec3 wheels(vec3 c,vec2 p,float r,float a){
 float x=length(p)/r;
 float w=atan(p.y,p.x)+a;
 vec3 red=rgb(0xe72631),line=rgb(0x221e3b),brass=rgb(0xffbe56);
 vec3 col=line;
 col=mix(col,brass,ease(.974,.951,x));
 col=mix(col,line,ease(.9,.88,x));
 col=mix(col,red,ease(.85,.838,x));
 float spoke=abs(sin(w*5.))*x;
 col=mix(col,line,step(.133,spoke)*step(x,.724));
 col=mix(col,brass,step(x,.271));
 col=mix(col,line,step(x,.141));
 col+=.23*gauss(23.*(x-.911))*sin(w-a);
 return mix(c,col,ease(1.,.98,x));
}
vec3 express(vec3 c,vec2 p){
 float x=floor(t*24.)/24.;
 float a=22.*t;
 float s=.73+.18*ease(.09,1.17,t);
 float angle=.081+.41*ease(.35,2.25,t);
 vec2 q=rot(-angle)*p/s;
 q.y+=.118+.182*cos(.38+1.72*t);
 float sag=.021*q.x*q.x;
 q.y-=sag;
 float travel=1.756*t;
 vec2 f=q;
 c=laundry(c,f*341.,(q.x+travel)*341.,t);
 vec3 line=mix(rgb(0xbd0d2e),rgb(0xff4422),.51+.48*cos(413.*(q.x+travel)+313.*q.y));
 c=mix(c,rgb(0x381736),aa(abs(q.y)-.009));
 c=mix(c,line,aa(abs(q.y)-.006));
 float mid=-.531+.624*t+.072*sin(3.7*t);
 vec2 u=vec2(q.x-mid,q.y)/.626;
 c=mix(c,rgb(0x17213c),aa(box(u+vec2(1.14,-.092),vec2(1.34,.014))));
 c=over(c,stamp(art_whistle,u*vec2(1.,1280./688.)+vec2(.5,0)));
 for(int j=0;j<3;j++){
   vec2 d=u+vec2(.942+.849*float(j),0.);
   c=over(c,stamp(art_coach,d*vec2(1280./1016.,1280./588.)+vec2(.5,0)));
   for(int i=0;i<4;i++){
     c=wheels(c,d-vec2(-.279+float(i/2)*.429+float(i%2)*.129,.065),.065,a);
   }
 }
 for(int j=0;j<4;j++)c=wheels(c,u-vec2(-.318+.191*float(j),.091),.093,a);
 vec2 drive=vec2(-.318,.091)+.042*dir(-a);
 float d=seg(u-drive,vec2(0),vec2(.572,0));
 c=mix(c,rgb(0x37233b),aa(d-.012));
 c=mix(c,rgb(0xffefe1),aa(d-.006));
 for(int i=0;i<4;i++)c=mix(c,rgb(0xffbe51),aa(length(u-drive-vec2(.191*float(i),0))-.014));
 vec2 m=u-vec2(.433,.365);
 c+=vec3(1.4,.93,.34)*(gauss(length(m)*13.)+.52*gauss(m.y*81.)*gauss(m.x*2.9));
 for(int j=17;j>=0;j--){
   float v=(float(j)+fract(x*9.))/17.;
   float h=h1(floor(x*9.)-float(j));
   vec2 d=u-vec2(.257-v*1.61,.479+.51*sqrt(v)+.06*sin(v*13.-t*2.7));
   float r=(.043+.167*v)*(.71+.61*h);
   float b=length(d)-r+.026*v*fb(d*37.+t);
   vec3 cloud=mix(rgb(0xffcfa6),rgb(0xfff8e1),ease(-r*.38,-r*.31,d.y));
   c=mix(c,cloud,aa(b)*ease(1.,.68,v));
 }
 return c;
}
vec3 scene(vec2 p){
 vec3 col=heaven(p);
 col=express(col,p);
 float glint=length(p-vec2(.66,.292));
 col+=vec3(1.09,.491,.313)*(.61*gauss(4.*glint)+.266*gauss(49.*(glint-.269)));
 return col;
}
