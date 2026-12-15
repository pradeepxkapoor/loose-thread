#include "run.inc"
float fineTick(vec2 q){return aa(abs(length(q)-.021)-.0018)+aa(box(q,vec2(.034,.0013)))+aa(box(q,vec2(.0013,.034)));}
vec3 scene(vec2 p){
 vec3 pink=rgb(0xff1864),blue=rgb(0x1321b7),yellow=rgb(0xffcf0a),dark=rgb(0x231341),ivory=rgb(0xffeed2);
 vec2 q=rot(-.17+.113*t)*p;
 float drag=.557*(ease(-.092,.64,t)+ease(.865,1.677,t));
 float sc=.716+.23*sin(t*3.5)+.253*ease(1.22,2.25,t);
 vec2 x=q/sc;
 float id=runnerId(T);
 float jitter=1.72*floor(12.*t);
 vec2 shake=h22(vec2(jitter,3.))-.5;
 vec2 delta=vec2(.098*cos(PI*t*2.),.036)+shake*.035;
 vec2 plaid=rot(.68)*x;
 float slant=sin(36.*(rot(.68)*q).x+4.*t);
 vec3 c=mix(yellow,ivory,ease(-.09,.11,slant));
 float frame=abs(fract(q.x*1.61+drag)-.5);
 c=mix(c,pink,ease(.21,.22,frame));
 c=mix(c,blue,ease(.11,.09,frame));
 c=mix(c,ivory,step(.463,frame));
 float grain=fb(p*141.+jitter);
 c*=.937+.117*grain;
 float dot1=length(fract(plaid*78.)-.5);
 for(int i=0;i<5;i++){
   float j=float(i);
   float fx=j<2.?-1.:1.;
   vec2 a=x;
   if(i<4){
     a=(x-vec2((mod(j,2.)-.5)*1.61,fx*.489))/.47;
     a.x+=.218*sin(j+t*6.15);
   }
   a+=vec2(.103-.201*t+.168*sin(5.51*t),.043*cos(4.*t));
   vec4 m=pose(a,id);
   vec4 under=pose(a+delta,id);
   vec4 above=pose(a-.718*delta,id);
   c=mix(c,mix(blue,pink,.32),under.a);
   c=mix(c,mix(pink,yellow,.16),above.a);
   vec3 body=mix(blue,ivory,ease(.45,.62,m.g));
   body=mix(body,pink,ease(.24,.31,m.r-m.b));
   body=mix(body,dark,ease(.27,.248,dot1)*.29);
   c=mix(c,body,m.a*.918);
   c=mix(c,dark,above.a*under.a*(1.-m.a)*.8);
 }
 float halftone=ease(.256,.23,length(fract(rot(-.2)*p*156.)-.5));
 c=mix(c,blue,.14*halftone);
 float stripe=.0;
 for(float i=-1.;i<2.;i+=2.){
   vec2 b=vec2(abs(p.x),p.y*i)-vec2(.842,.454);
   stripe+=fineTick(b);
 }
 c=mix(c,dark,sat(stripe));
 return c+.23*(grain-.5);
}
