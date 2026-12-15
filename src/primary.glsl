vec3 ivory,red,blue,yolk,night;
vec3 panel(vec2 p,float id){
 float beat=floor(t*2.);
 float k=ease(0.,.82,fract(t*2.));
 float move=beat+k;
 float phase=t+id;
 int type=int(mod(id,9.));
 vec3 c=ivory;
 if(type==0){
  c=night;
  float v=.25+.21*sin(phase*3.14);
  c=mix(c,red,aa(length(p-vec2(-v,v))-.5));
  c=mix(c,yolk,aa(length(p-vec2(v,-v))-.5));
 }else if(type==1){
  float r=length(p+vec2(.5)-.18*sin(2.*t));
  c=mix(blue,ivory,aa(abs(fract(6.*r-move*.41)-.5)-.27));
  if(r<.27)c=night;
 }else if(type==2){
  vec2 q=rot(.5*PI*move)*p;
  c=mix(yolk,red,aa(q.x));
  c=mix(c,night,aa(length(q-vec2(0,.48))-.51));
  c=mix(c,ivory,aa(length(q+vec2(0,.48))-.51));
 }else if(type==3){
  vec2 v=rot(.25*PI*move)*p;
  c=mix(ivory,night,aa(.0-v.x-v.y));
  c=mix(c,blue,aa(length(p)-.31));
 }else if(type==4){
  c=mix(red,ivory,aa(length(p)-.49));
  vec2 u=rot(move*PI*.5)*p;
  float l=length(u);
  if(l<.49)c=mix(blue,yolk,aa(u.x));
  if(l<.245)c=mix(night,ivory,aa(-u.y));
 }else if(type==5){
  vec2 q=rot(.25*PI)*p;
  c=mix(ivory,night,aa(abs(fract(q.x*5.-t)-.5)-.25));
  c=mix(c,red,aa(length(p-vec2(.21*sin(PI*move),-.24*cos(PI*move)))-.23));
 }else if(type==6){
  c=blue;
  p.x+=floor(p.y*3.+.5)*.19*sin(t*PI);
  c=mix(c,yolk,aa(length(fract(3.*p+.5)-.5)-.398));
 }else if(type==7){
  c=red;
  vec2 z=rot(-.5*PI*move)*p;
  float l=length(p);
  c=mix(c,night,aa(l-.48));
  if(z.x<0.&&z.y<0.)c=ivory;
  if(l<.211)c=yolk;
 }else{
  c=yolk;
  vec2 q=rot(.5*PI*move)*p;
  for(int j=0;j<5;j++){
    float a=float(j);
    c=mix(c,mod(a,2.)<1.?night:ivory,aa(box(q+vec2(.5,.5),vec2(.86-.132*a))));
  }
 }
 vec2 punch=rot(.5*PI*move)*p;
 if(type==8||type==4||type==6){
   float r=length(punch);
   float w=.27+.089*sin(6.28*t+id);
   c=mix(c,red,aa(r-w));
   c=mix(c,ivory,aa(abs(r-.78*w)-.009));
   c=mix(c,night,aa(length(abs(punch)-w*.252)-w*.134));
 }
 return c;
}
vec3 scene(vec2 p){
 ivory=rgb(0xffefd2);night=rgb(0x121823);blue=rgb(0x1449bd);red=rgb(0xf1341a);yolk=rgb(0xffb30c);
 vec2 u=p*(2.88-1.37*ease(1.13,2.36,t));
 float slide=ease(-.04,.658,t)-ease(.912,1.62,t);
 u.x+=.5+slide*sign(cos(floor(u.y+.5)*3.14));
 u.y+=.5*ease(.416,1.07,t);
 vec2 loc=fract(u+.5)-.5;
 vec2 i=floor(u+.5);
 float id=mod(i.x+3.*i.y+4.,9.);
 vec3 c=panel(loc,id);
 c+=.088*(fb(u*97.)-.5);
 return c;
}
