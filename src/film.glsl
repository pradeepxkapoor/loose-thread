#include "studio.inc"
vec3 scene(vec2 p){
 float zoom=1.14+.17*t+.84*ease(1.05,2.29,t);
 vec2 q=rot(.19*t+.32)*p*(3.15/zoom)+vec2(.43,.59)+vec2(.081*t,-.116*t);
 q+=.047*(nx(q*1.83+.27*t)-.5)+.05*sin(3.8*q.yx+t);
 vec2 i=floor(q),uv=fract(q);
 float d=10.,d2=10.;
 vec2 best,cell;
 for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++){
  vec2 j=vec2(x,y);
  vec2 k=h22(j+i);
  vec2 v=uv-j-.5-.41*sin(k*TAU+t*.78);
  float l=length(v)-.26*k.y;
  if(l<d){d2=d;d=l;best=v;cell=k;}
  else d2=min(d2,l);
 }
 float l=d2-d;
 float h=.21-.55*sd(best)-.0088*exp(-l*8.)-.0057*exp(-l*83.);
 vec3 n=normalize(vec3(-dFdx(h),-dFdy(h),3.05/(res.y*zoom)));
 vec3 r=reflect(vec3(0,0,-1),n);
 vec2 v=best+cell*11.;
 vec2 m=nx(2.*v+vec2(.24*t,.21*t));
 float w=fb(v*2.3+1.4*m+vec2(.21*t,-.44*t));
 float oil=fb(v*2.44+w*1.48+.12*t);
 float layer=1.72+1.02*cell.x+.38*w+.31*oil+.24*best.y;
 layer+=.014*fb(v*36.+oil);
 float thick=layer*mix(.65,1.,n.z);
 vec3 irid=.5+.5*cos(TAU*(thick*vec3(2.48,2.95,3.48)+.051));
 vec3 env=studio(r);
 vec3 c=(irid*.86+.12)*(.5+.51*(1.-n.z)+env*.42)+.19*env*env;
 c+=vec3(.18,.24,.42)*(.22+best.y*.3);
 c*=.5+.5*ease(0.,.082,l);
 c+=vec3(.66,.81,.93)*gauss(194.*(l-.012));
 c=mix(vec3(.04,.023,.12),c,ease(.001,.009,l));
 return c;
}
