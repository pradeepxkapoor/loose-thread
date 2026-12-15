uniform sampler2D art_runner;
float beatTime(){
  return T>85.?T-90.:T;
}
float runnerId(float sec){
 return sec<1.65?clamp(floor(floor(sec*60.+.5)*40./99.),0.,39.):40.+mod(floor((sec-1.65)*60.+.5),40.);
}
vec4 pose(vec2 u,float k){
 vec2 uv=u*vec2(760./1120.,1.)+.5;
 vec2 atlas=vec2(mod(k,10.),7.-floor(k*.1));
 vec4 c=texture(art_runner,(uv+atlas)/vec2(10,8));
 c.a*=step(max(abs(uv.x-.5),abs(uv.y-.5)),.499);
 return c;
}
vec2 rider(float sec){
 return vec2(-.045+.052*sin((sec-2.)*3.3)*ease(1.,2.5,sec)+.112*sin(.84*sec)*ease(1.8,3.4,sec)+.38*ease(6.2,8.6,sec),
 .057+.014*sin(5.*sec)-.095*ease(.31,.99,sec)*(1.-ease(1.12,1.9,sec))+.01*ease(0.,1.56,sec));
}
float sizeH(float sec){
 return 1.415-.561*ease(-.31,2.01,sec)-.143*ease(4.02,6.28,sec)+.29*ease(6.1,8.54,sec);
}
float lineLevel(vec2 p,float sec){
 float g=ease(1.,1.91,sec);
 float x=p.x+.18;
 float f=1.-ease(-.74,.044,x);
 float angle=sec*1.86+g*(sec*4.5-6.);
 return -.11+.054*cos(9.*x+angle)+.078*g+f*(.128*sin(7.*x+angle)+.106*g*cos(x*19.+angle*1.72));
}
vec3 cord(vec3 c,vec2 p,float sec,float sc){
 float sy=lineLevel(p,sec);
 float dy=(lineLevel(p+vec2(.002,0),sec)-sy)/.002;
 float y=(p.y-sy)/sqrt(1.+dy*dy);
 float w=.013*sc;
 float r=y/w;
 float th=asin(clamp(r,-1.,1.));
 float z=p.x*361./sc+.68*th*5.+31.*sec;
 float twist=sin(z);
 vec3 red=mix(rgb(0x6b081f),rgb(0xff2234),.45+.49*cos(th-.61-.37*twist));
 red+=vec3(1.,.63,.35)*pow(sat(cos(th-.46+.55*twist)),22.)*.41*sq(.7+.3*cos(z));
 red+=.133*cos(z)+.071*sin(z*5.3+th*33.);
 float on=1.-ease(-.18,-.07,p.x);
 return mix(c*(1.-.41*on*gauss((y+.013)*45.)),red,on*aa(abs(y)-w*(.96+.061*twist)));
}
