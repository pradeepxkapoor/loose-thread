vec3 scene(vec2 p){
 float tm=t;
 vec2 q=rot(.21+.079*sin(tm*1.6))*p;
 float v=q.y+.12*tm+.037*sin(tm*2.72);
 vec3 c=mix(rgb(0xffb467),rgb(0xce5068),ease(-.67,.16,v));
 c=mix(c,rgb(0x39286c),ease(-.17,.34,v));
 c=mix(c,rgb(0x071733),ease(.16,.96,v));
 vec2 m=q*vec2(2.27,6.34)+vec2(.533*tm,.414*tm);
 float u=fb(m+.91*fb(m*2.1))+.16*fb(m*3.23);
 c+=vec3(.3,.195,.107)*ease(.56,.92,u);
 c+=vec3(.18,.24,.39)*gauss(length(p-vec2(.36,.1))*1.6)*ease(1.21,2.6,tm);
 vec2 h=(q+vec2(tm*.18,-tm*.24))*12.;
 vec2 d=h22(floor(h));
 c+=vec3(1.,.66,.32)*gauss(37.*length(fract(h)-.11-.78*d))*sq(d.x);
 return c;
}
