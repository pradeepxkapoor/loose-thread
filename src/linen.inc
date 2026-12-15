vec3 cloth(vec2 uv){
  vec2 k=rot(.73)*uv*286.;
  k+=.081*(nx(k*.32)-.5);
  vec2 wave=pow(abs(cos(PI*k)),vec2(2.3));
  float stitch=mix(wave.x,wave.y,ease(-.5,.5,sin(k.x*PI)*sin(k.y*PI)));
  vec3 c=rgb(0x12223b)+rgb(0x103335)*fb(uv*4.)+.023*sin(27.*uv.y+fb(uv*6.)*6.);
  c*=.7+.57*stitch;
  return c+.035*(flick(uv*945.)-.5);
}
vec3 embroider(vec3 col,vec2 u,float w,float amp){
 float f=.085*sin(u.x*9.3+u.y*17.)+.11*sin(u.x*31.5-u.y*9.);
 vec2 q=vec2(u.x+.75*u.y+.49*u.x*u.x+.009*sin(15.*u.y-4.*u.x)+.004*sin(18.*u.x+26.*u.y),u.y-.4*u.x+.076*sin(7.*u.x-1.8*u.y));
 q*=w;
 float stripe=q.x*244.;
 float row=floor(stripe+.5);
 float r=fract(stripe+.5)-.5;
 float fi=h1(row+52.);
 float phase=q.y*22.+fi*.61+.36*floor(row/9.);
 float l=fract(phase);
 float stroke=pow(max(.0,1.-4.*r*r),.42);
 float bump=sin(l*PI)*stroke;
 float fine=sin(stripe*19.+phase*6.8+fi*TAU);
 float spec=pow(sat(1.-sq((r-.12+.108*fine)*2.58)),9.)*sat(.41+.51*sin(l*5.+1.1)+.31*f);
 float t0=.76+.31*stroke+.096*fi+.074*fine+.215*bump-.16*pow(1.-sin(l*PI),4.);
 vec3 shiny=col*t0+.182*spec*(col+.3);
 shiny*=.944+.122*sin(3.*u.y+u.x*6.+(T>85.?T-90.:T)*.54+f*2.);
 return mix(col,shiny,amp);
}
