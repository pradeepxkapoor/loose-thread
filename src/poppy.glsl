#include "run.inc"
float petal(vec2 p,float n){
 float a=atan(p.y,p.x);
 return length(p)-.96+.056*cos(n*a)+.041*pow(abs(cos(.5*n*a)),16.);
}
vec3 paper(vec3 c,float d,vec3 pigment){
 float s=ease(.034,.0,d);
 c*=1.-.42*s;
 pigment+=.144*gauss((d+.0016)*839.);
 return mix(c,pigment,aa(d));
}
vec3 plant(vec3 c,vec2 p,float id,float scale,vec3 red,vec3 stem,float speed,float ybase){
 vec2 b=h22(vec2(id,31.));
 float gap=scale*2.91;
 float x=p.x+t*speed+7.715*id;
 float k=floor(x/gap+.5);
 vec3 rnd=h3(id+k*.14);
 float off=(rnd.y-.5)*.53;
 float y=ybase+scale*(off+1.6*(rnd.x-.5));
 float f=x-k*gap;
 float wind=.34*scale*sin(4.*t+id+k*.36);
 vec2 u=vec2(f-wind,y);
 float s=abs(f-wind-.07*sin((p.y-y)*7.)*.84)-.009*scale/.21;
 c=paper(c,max(p.y-y,s),stem);
 for(int j=0;j<2;j++){
    float d=j==0?1.:-1.;
    vec2 a=vec2(p.x-p.x+f*d,(p.y-y+scale*(1.236+float(j)*.676)))/scale;
    a=rot(.54)*(a-vec2(.536,-.393));
    float leaf=max(length(a+vec2(.0,.879))-1.146,length(a-vec2(.0,.879))-1.146);
    c=paper(c,leaf*scale,mix(stem,vec3(.419,.75,.62),step(.0,a.y)*.4));
 }
 float size=scale*(.612+.376*rnd.y);
 vec2 q=(p-vec2(p.x-u.x,u.y))/size;
 q.x*=.91+.13*sin(4.*t+k*2.);
 q=rot(7.*rnd.z+.321*t)*q;
 float a=atan(q.y,q.x);
 float d=petal(q,5.);
 vec3 main=mix(red,rgb(0xff8b52),.45*rnd.y);
 if(id<1.5)main*=.71;
 c=paper(c,size*d,main*(.879+.096*cos(5.*a)));
 vec2 v=rot(.693)*(q+vec2(.061,-.03))/.768;
 float dist=petal(v,5.);
 c=paper(c,dist*size,mix(main,rgb(0xffb61e),.254+.163*sin(5.*a)));
 float r=length(v);
 c=paper(c,(r-.444-.066*abs(sin(a*20.)))*size,rgb(0xffd636));
 c=paper(c,(r-.31)*size,rgb(0x282041));
 float seed=length(vec2(abs(fract(a*17./TAU+.5)-.5)*.082,r-.209));
 c=mix(c,rgb(0xf8923a),aa((seed-.019)*size));
 return c;
}
vec3 scene(vec2 p){
 vec2 q=rot(-.043)*p;
 vec3 c=mix(rgb(0x016783),rgb(0x73cdca),.39+.481*q.y);
 c=plant(c,q,1.,.103,rgb(0xf2d996),rgb(0x0c7972),.12,.246);
 c=plant(c,q,2.,.207,rgb(0xffb23d),rgb(0x01605c),.36,.123);
 c=plant(c,q,3.,.28,rgb(0xf62431),rgb(0x103455),.62,-.121);
 float travel=ease(-.12,2.16,t);
 vec2 pt=vec2(-.76+1.634*travel,-.206+.432*sin(PI*travel));
 vec2 uv=rot(-.31*cos(travel*PI))*(p-pt)/.498;
 vec4 bunny=pose(uv,runnerId(T));
 vec4 shadow=pose(uv+vec2(-.072,.07),runnerId(T));
 c=mix(c*(1.-shadow.a*.49),mix(rgb(0xffeab7),rgb(0xffffeb),.19+.69*bunny.g),bunny.a);
 c=mix(c,rgb(0xef5128),bunny.a*ease(.161,.462,bunny.r-bunny.g));
 c=mix(c,rgb(0x312140),bunny.a*(1.-ease(.103,.179,bunny.g)));
 c=plant(c,q,4.,.321,rgb(0xb50937),rgb(0x142444),1.21,-.529);
 c+=.123*(fb(p*122.)-.5);
 return c;
}
