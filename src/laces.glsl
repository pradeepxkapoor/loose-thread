uniform sampler2D art_mustang;
#include "linen.inc"
vec4 mustang(vec2 q,float y,float offsetTime){
 float k=mod(floor(t*60.+offsetTime+.5),40.);
 vec2 f=q*vec2(.625,1.)+.5;
 vec2 atlas=vec2(mod(k,8.),4.-floor(k/8.));
 vec2 uv=(clamp(f,.002,.998)+atlas)/vec2(8,5);
 vec4 w=textureGrad(art_mustang,uv,vec2(.625/(y*res.y*8.),0),vec2(0,1./(5.*y*res.y)));
 w.a*=step(max(abs(f.x-.5),abs(f.y-.5)),.499);
 return w;
}
vec3 herd(vec3 col,vec2 p,float depth,float id, float center,float speed){
 float y=.254-.092*depth+.013*sin(t*4.+id*6.);
 float sc=.236+.141*depth;
 float gap=sc*1.79;
 float x=p.x-center-t*speed;
 float j=floor(x/gap+.5);
 float k=h1(j+id*30.);
 vec2 z=vec2(x-gap*j,p.y-y-k*.056)/sc;
 vec4 b=mustang(z,sc,id*11.+floor(k*27.));
 vec3 sh=vec3(dot(b.rgb,vec3(.26,.61,.13)));
 vec3 c=mix(sh*rgb(0x6ac7be),b.rgb.brg*vec3(2.,.86,1.23),.18+.53*k);
 if(k<.31)c=sh*rgb(0xff9445);
 c=mix(rgb(0x092b3b),c,.31+depth*.17);
 return mix(col,c,b.a);
}
vec3 scene(vec2 p){
 vec2 q=rot(-.072+.063*sin(t*1.87))*p;
 float zoom=.84-.197*sin(t*1.61-1.1)+.29*ease(3.04,3.94,t);
 vec2 z=q/zoom;
 vec2 field=z+vec2(t*.81,0);
 vec3 c=mix(rgb(0x07132c),rgb(0x10706b),.13+.51*fb(field*vec2(1.2,4.))+.31*(1.-length(z)));
 c*=.93+.171*cos(z.y*58.+field.x*3.+fb(field*4.)*9.);
 for(int j=0;j<28;j++){
    float k=float(j);
    vec3 h=h3(k+29.);
    float mid=.84*h.x-.36;
    float yy=z.y-mid-.066*sin(field.x*2.6+mid*12.+.1*t);
    float glow=gauss(yy*641.)*(.043+.41*sat(.72*sin(field.x*3.+h.z*51.)));
    c+=vec3(.94,.56,.24)*glow;
 }
 c=herd(c,z+vec2(0.,-.139),.0,2.,.63,-.41);
 c=herd(c,z,1.,3.,.18,-.25);
 c=herd(c,z,1.48,4.,.04,.26);
 c=herd(c,z+vec2(0.,.089),2.38,7.,-.69,.22);
 float y= -.061-.05*sin(t*2.);
 vec2 u=(z-vec2(.104*sin(t*3.7)-.139+.057*t,y))/.856;
 vec4 shadow=mustang(u+vec2(.026,.049),zoom*.856,0.);
 c*=1.-.78*shadow.a;
 c*=1.-.71*gauss((z.y-y+.371)*26.)*gauss(1.77*(z.x-.06));
 vec4 h=mustang(u,zoom*.856,.0);
 c=mix(c,embroider(h.rgb,u,.928,.54),h.a);
 for(int j=0;j<4;j++){
   float i=float(j);vec2 s=(z+vec2(t*(.86+i*.42),.27+.1*t))*vec2(4.+i*3.,27.+i*6.);
   vec2 b=h22(floor(s));
   vec2 a=fract(s)-.2-.6*b;
   float k=gauss(a.x*(5.+12.*b.y))*gauss(a.y*16.);
   float f=ease(-.16,-.42,z.y+.07*sin(z.x*6.+t));
   c+=mix(vec3(.36,.8,.7),vec3(1.41,.64,.2),b.x)*k*(.087+f*b.x*1.4);
 }
 vec2 dust=z+vec2(t*.51,-.23*t);
 c+=.085*(fb(dust*vec2(27.,458.))-.5);
 return c;
}
