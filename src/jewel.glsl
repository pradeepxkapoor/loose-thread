#include "beetle.inc"
uniform sampler2D art_gilt;
vec3 scene(vec2 p){
 vec2 q=p/(1.16-.15*ease(-.1,1.49,t)+.117*ease(2.33,4.,t));
 q*=1.04;
 vec2 uv=vec2(q.x/1.91+.5,q.y/1.216+.5);
 vec3 c=mix(rgb(0x031118),rgb(0x09504c),.27+.47*fb(5.*q)+.37*gauss(length(q)*2.2));
 c+=vec3(.196,.116,.053)*ease(.97,1.,cos(atan(q.y,q.x)*117.))*ease(.71,.1,length(q));
 vec4 art=stamp(art_gilt,uv);
 c=over(c,art);
 float op=ease(.42,2.42,t);
 float s=1.186-.39*op+.021*sin(3.*t);
 vec2 pos=(p-vec2(.018*sin(t*3.184),.057+.023*cos(t*3.52)))/s;
 pos=rot(.021*sin(3.14*t))*pos;
 c=cicada(c,pos*1000.,op,.0,ease(.55,1.64,t));
 c*=.977+.072*fb(pos*211.);
 vec2 z=(p+vec2(.025,.045)*T)*16.;
 vec2 a=h22(floor(z));
 c+=vec3(1.31,.85,.357)*gauss(31.*length(fract(z)-.131-.738*a))*a.x*sq(.5+.5*cos(a.y*23.+T*3.6));
 return c;
}
