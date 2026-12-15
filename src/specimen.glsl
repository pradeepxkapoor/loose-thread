#include "beetle.inc"
float ticks(vec2 p,float scale,float u){
 float k=abs(fract(p.x*scale)-.5);
 return ease(.76,.99,k*2.)*ease(.0,.002,-p.y)*ease(-u,-u+.003,p.y)*ease(.0,-.004,p.y);
}
vec3 scene(vec2 p){
 vec2 noise=nx(p*399.)-.5;
 float grain=fb(p*346.);
 vec3 paper=rgb(0xffefd2)*(.876+.206*grain+.072*fb(p*21.));
 vec3 ink=rgb(0x192335),sepia=rgb(0xbb431e);
 vec2 u0=p+.0013*noise;
 vec2 frame=abs(u0)-vec2(.828,.446);
 float border=fineLine(max(frame.x,frame.y),.00129)+fineLine(.009+max(frame.x,frame.y),.000527);
 vec2 scale0=abs(u0)-vec2(.821,.445);
 border+=ticks(scale0,77.,.024)+ticks(scale0,17.,.065)*.76;
 vec2 zCorner=abs(u0)-vec2(.763,.391);
 border+=drawing(zCorner/.056,24.,.012,TAU);
 paper=mix(paper,sepia,sat(border)*.66);
 float reach=ease(.59,2.69,t);
 float apart=.93*(1.-reach);
 float zoom=.617+.267*ease(.29,2.924,t)+5.426*pow(ease(2.69,4.41,t),3.);
 vec2 z=rot(-.209+.212*ease(-.34,3.31,t))*(u0-vec2(.0,.057+.022*sin(t*.82)))/zoom;
 vec2 left=vec2(abs(z.x),z.y);
 float arc=drawing((left-vec2(.871,.222))/.23,24.,.0097,TAU*ease(-.15,.53,t));
 arc+=drawing((left-vec2(.71,-.315))/.256,27.,.008,TAU*ease(.05,.84,t));
 arc+=fineLine(length(z)-.559,.00098);
 arc+=fineLine(length(z)-.566,.00129);
 arc+=.61*fineLine(length(z)-.501,.00076);
 arc+=fineLine(abs(left.y)-.241,.00091)+fineLine(left.x-.33,.00091);
 arc+=fineLine(abs(z.x),.00082)+fineLine(abs(z.y),.00075);
 float tracing=ease(.73,.11,abs(z.x));
 paper=mix(paper,ink,sat(arc)*(.553-.22*tracing));
 float notch=abs(sin(96.*atan(z.y,z.x)));
 float r=length(z);
 paper=mix(paper,sepia,.72*ease(.151,.06,notch)*ease(.04,.031,abs(r-.557)));
 float reveal=ease(-.12,.666,t-.31*z.x+.19*z.y);
 float angle=.323+.322*ease(.03,1.6,t)+.126*reach;
 vec3 c=cicada(vec3(.985,.973,.94),1000.*z,angle,apart,.0);
 float lum=dot(c,vec3(.269,.581,.15));
 float d=fwidth(lum);
 vec2 q=rot(.236+.329*t)*z*vec2(415.,647.);
 float h=abs(sin(q.y+.35*lum+1.57*(grain-.5)));
 float h2=abs(sin(q.x*.747+.44*lum+2.*(grain-.5)));
 float hatch=.6*ease(lum+.032,lum-.068,1.-h)+.4*ease(lum+.237,lum+.08,1.-h2);
 float mask=ease(.883,.36,lum);
 vec3 base=mix(paper,ink,sat(.206*mask+.411*(1.-lum)+.51*hatch*mask+1.337*d));
 base=mix(base,sepia,.66*sat(2.*(c.r-c.g)));
 base=mix(base,rgb(0x0c6777),.572*sat(2.*(c.g-c.r)));
 float by=1.-ease(.61,.93,lum);
 vec3 result=mix(paper,base,by*reveal);
 return mix(result,c,.711*ease(3.662,4.03,t));
}
