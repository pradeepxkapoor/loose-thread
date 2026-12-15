uniform sampler2D art_legs;
uniform sampler2D art_hood;
uniform sampler2D art_abdomen;
uniform sampler2D art_fore;
uniform sampler2D art_fall;
uniform sampler2D art_winter;
#include "escapement.inc"
vec3 landscape(vec2 w,float side){
 vec2 v=(w+vec2(36,194))/vec2(880.,408.);
 v.x+=.027*sin(T*1.98);
 vec3 field=side<0.?texture(art_fall,v).rgb:texture(art_winter,v).rgb;
 for(int j=0;j<3;j++){
    float k=float(j);
    vec2 p=(w+vec2(42.*T+12.*sin(k+T*4.+w.y*.017),T*(78.+k*28.)))*(.026-.006*k);
    vec2 b=h22(floor(p));vec2 uv=fract(p)-.21-.58*b;
    uv=rot(k+4.*T+8.*b.x)*uv;
    float d=length(uv*vec2(1.,side<0.?2.5:1.));
    vec3 tint=side<0.?mix(rgb(0xd20d05),rgb(0xffca27),b.x):vec3(1.);
    field=mix(field,tint,ease(.13,.024,d)*step(.416,b.x));
 }
 return field;
}
vec3 lay(vec3 c,vec4 a,vec4 sh){
 return over(c*(1.-.64*sh.a),a);
}
vec3 cicada(vec3 c,vec2 p,float open,float apart,float windows){
 vec2 d=p;
 vec2 pLeg=vec2(abs(p.x)-136.*apart,p.y);
 vec2 u=pLeg/vec2(1024,884)+vec2(.5,.552);
 c=lay(c,stamp(art_legs,u),stamp(art_legs,u+vec2(-.013,.019)));
 vec2 tail=vec2(p.x,p.y+52.+183.*apart);
 tail.x+=4.*sin(T*3.1)*ease(-20.,-451.,p.y);
 u=tail/vec2(452,607)+vec2(.5,.94398);
 c=lay(c,stamp(art_abdomen,u),stamp(art_abdomen,u+vec2(-.032,.037)));
 float side=p.x>0.?1.:-1.;
 for(int j=0;j<2;j++){
    vec2 root=vec2(108.+224.*apart,39.+53.*float(j));
    vec2 w=vec2(abs(p.x),p.y)-root;
    float flex=.033*sin(T*4.33+.23*side)*(.2+.8*open);
    float a=mix(-1.315+.108*float(j),j==0?-.531:.036,open)+flex;
    w=rot(-a)*w;
    if(j==0)w/=vec2(.698,.706);
    w.y/=1.-.31*sq(sin(open*3.1415));
    w*=1.+w.x*.000041;
    u=(w+vec2(40.,240.))/vec2(920.,464.);
    vec4 wing=stamp(art_fore,u);
    vec4 shadow=stamp(art_fore,u+vec2(-.015*side,.06));
    float mask=ease(.029,.246,wing.a);
    float veins=ease(.32,.97,wing.a);
    vec3 panel=mix(c*.51+rgb(0x034244),landscape(w,side),windows*(j==0?.42:1.));
    panel+=(T<58.?.18:1.)*vec3(.37,.51,.47)*gauss((w.x-1200.*fract(.33*T+.4*side)+w.y*.76)*.013);
    vec3 val=mix(panel,wing.rgb,veins);
    c=mix(c*(1.-.613*shadow.a),val,mask);
 }
 u=vec2(.5,.36862745)+(p-vec2(0,103.*apart))/vec2(506,510);
 vec4 body=stamp(art_hood,u);
 c=lay(c,body,stamp(art_hood,u+vec2(-.032,.043)));
 vec2 center=p-vec2(0.,103.*apart);
 if(length(center)<89.7)c=mix(c,works(center),ease(90.,84.,length(center)));
 return c;
}
