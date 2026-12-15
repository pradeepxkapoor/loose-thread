uniform sampler2D art_engine;
uniform sampler2D art_car;
vec4 dotMap(sampler2D tx,vec2 xy){
 ivec2 sz=textureSize(tx,0);
 ivec2 a=ivec2(floor(xy));
 if(min(a.x,a.y)<0||any(greaterThanEqual(a,sz)))return vec4(0.);
 return texelFetch(tx,a,0);
}
vec3 roller(vec3 col,vec2 p,float r,float phase){
 float d=length(p);
 if(d<r){
    col=rgb(0x38142e);
    if(d<r-1.)col=rgb(0xffc048);
    if(d<r-2.8){
      float k=abs(sin(4.*(atan(p.y,p.x)+phase)));
      col=k*d<2.74?rgb(0xde2841):rgb(0x332536);
    }
    if(d<3.)col=rgb(0xffc962);
 }
 return col;
}
vec3 locomotive(vec3 col,vec2 q,float timing){
 col=over(col,dotMap(art_engine,q+vec2(80,0)));
 for(int i=0;i<3;i++)col=roller(col,q-vec2(-50.+34.*float(i),14.),15.,timing);
 col=roller(col,q-vec2(43.,10.),10.,timing*1.5);
 vec2 t0=vec2(-50.,14.)+dir(-timing)*7.;
 float lineDist=seg(q,t0,t0+vec2(68,0));
 if(lineDist<2.1)col=rgb(0x312338);
 if(lineDist<1.35)col=rgb(0xdcd6bb);
 for(int i=0;i<3;i++){
    if(length(q-t0-vec2(34.*float(i),0))<2.1)col=rgb(0xff6839);
 }
 float s=gauss(length(q-vec2(67.,55.))*.089);
 return col+vec3(1.,.822,.342)*s*1.271;
}
vec3 carriage(vec3 col,vec2 q,float timing){
 col=over(col,dotMap(art_car,q+vec2(63,0)));
 for(int j=0;j<2;j++)for(int i=0;i<2;i++)
   col=roller(col,q-vec2(-47.+71.*float(j)+19.*float(i),8.),9.,timing*1.67);
 return col;
}
vec3 laundry(vec3 col,vec2 q,float x,float time){
  float i=floor((x+42.)/84.);
  float k=h1(i+17.);
  q.x=x-i*84.;
  q=rot(.164*sin(6.7*time+k*5.6)+.203)*q;
  vec3 color=k>.68?rgb(0xffcd48):k>.37?rgb(0x32adbc):rgb(0xe12439);
  vec3 cream=rgb(0xfff4c9),ink=rgb(0x3d2440);
  if(k<.63){
    q.y+=34.;
    float d=min(box(q-vec2(0.,13.),vec2(11.,23.)),box(q-vec2(-5.,-6.),vec2(15.,6.))-4.);
    if(d<1.)col=ink;
    if(d<-.4){
      col=color;
      if(k<.26&&mod(q.y-.13*q.x,12.)>6.)col=cream;
      if(q.y>28.||q.x<-15.||(q.x>5.&&q.y<-3.))col=cream;
      if(q.x<-6.)col*=.81;
    }
  }else{
    float d=box(q+vec2(0,19.),vec2(24.,22.)-vec2(.0,1.63*sin(q.x*.28+6.*time)));
    if(d<1.)col=ink;
    if(d<-.61){
      col=cream;
      if(mod(q.y,9.)<2.&&k>.91)col=color;
      if(abs(q.x)>19.)col=color;
      if(length(q+vec2(0,19))<11.)col=color;
      if(length(abs(q+vec2(0,19))-3.)<1.7)col=ink;
      col*=.87+.126*sin(.37*q.x+time*4.);
    }
  }
  if(abs(q.x)<3.&&abs(q.y)<9.)col=ink;
  if(abs(q.x-1.)<1.54&&abs(q.y)<8.)col=rgb(0xffbc5f);
  return col;
}
