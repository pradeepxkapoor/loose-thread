// A tiny storm in a bead of glass, sitting on a wet table.
vec2 orbHit(vec3 o,vec3 d){
 float b=dot(o,d); float h=b*b-dot(o,o)+1.;
 if(h<0.)return vec2(-1.);
 return vec2(-b-sqrt(h),-b+sqrt(h));
}
float strike(float k){
 float f=t-k;
 return (.83*exp(-9.*abs(f))+.44*gauss((f-.122)*21.)+.25*exp(-4.273*abs(f)))*ease(-.174,-.011,f);
}
float voltage(){return .093+strike(.495)+strike(1.685)+strike(2.506)+strike(3.744);}
vec3 room(vec3 d){
 float r=atan(d.x,-d.z);
 vec3 c=mix(rgb(0x070715),rgb(0x572443),exp(-5.4*abs(d.y-.15)));
 c+=rgb(0x382e74)*gauss(d.y*3.4-.46);
 for(int j=0;j<29;j++){
  float i=float(j);
  vec3 h=h3(i+917.);
  vec2 delta=vec2(sin(r+h.x*2.318-1.37),d.y-h.y*.223-.17);
  float a=length(delta);
  vec3 bokeh=h.z>.5?vec3(.94,.227,.043):vec3(.058,.296,.73);
  float m=.043+.045*h.y;
  c+=bokeh*(.34+h.x*.53)*(.71*gauss(a*9.)+.69*ease(m,m*.78,a)+.36*gauss((a-m)*158.))*(.73+.213*sin(3.4*t+68.*h.x));
 }
 c+=vec3(.056,.166,.27)*max(d.y,0.);
 return c;
}
float branches(vec2 p,float seed,float side){
 float y=p.y;
 float v=seed*61.+.3*t;
 float x=.343*side+.136*sin(5.7*y+seed)+.24*(n2(vec2(y*6.,v))-.5)+.078*(n2(vec2(y*27.,v))-.5)+.041*(n2(vec2(64.*y,v))-.5)+.017*(n2(vec2(y*154.,v))-.5);
 float off=p.x-x;
 float c=1.82*gauss(off*137.)+.771*gauss(off*51.)+.47*gauss(off*19.)+.29*gauss(off*4.);
 for(int i=0;i<9;i++){
   float z=float(i);
   vec3 h=h3(z+seed);
   float u=y-(.51-h.x*.76);
   float n=off+u*(h.z-.5)*3.62;
   n+=.13*(n2(vec2(u*17.,43.*h.y))-.5)*ease(0.,-.091,u);
   float w=ease(.02,-.009,u)*ease(-.403,-.13,u);
   c+=w*(1.13*gauss(n*227.)+.23*gauss(n*48.));
 }
 return c*ease(.806,.25,y)*ease(-.94,-.36,y);
}
vec3 weather(vec3 p, vec3 d, float vol){
 vec2 u=p.xy-.063*d.xy+.024*vec2(sin(t),cos(t));
 float horizon=-.53+.052*sin(u.x*7.+.87*t);
 vec3 sky=mix(rgb(0x353775),rgb(0x0b0c27),ease(-.554,.72,u.y));
 sky+=rgb(0xbc5446)*gauss((u.y-horizon)*6.);
 float flow=t*.31;
 vec3 v=vec3(u*vec2(2.53,5.64),p.z*.49+t*.515);
 v.x+=flow;
 float cl=fb3(v+.57*fb3(v*2.8)+.42);
 float level=u.y-.381+.641*cl;
 float flash=vol*gauss(u.x*1.425)*gauss((u.y+.088)*1.81);
 vec3 cloud=mix(rgb(0x171844),rgb(0x959ddd),sq(cl+.153));
 cloud+=vec3(.55,.64,.93)*flash*1.37*(1.1-cl);
 cloud+=vec3(.67,.22,.164)*gauss(level*7.);
 float mask=ease(-.15,.22,level);
 sky=mix(sky,cloud*(1.-.87*ease(.21,1.,u.y)),mask);
 for(int j=0;j<3;j++){
   float i=float(j);
   vec2 b=(u+vec2(.249*t,t*2.67)*(.7+.269*i))*vec2(59.+48.*i,11.+5.*i);
   b.x+=u.y*13.;
   vec2 w=h22(floor(b));
   vec2 a=fract(b)-.11-.78*w;
   sky+=vec3(.26,.63,.93)*sq(w.x)*gauss(a.x*18.)*gauss(a.y*4.)*(1.031-mask)*(.17+vol*.24);
 }
 float a=branches(u,11.,-.46)*(.06+.74*strike(.495))+branches(u,39.,-.76)*(.013+.8*strike(2.506));
 float b=branches(u,49.,.62)*(.031+.73*strike(1.685))+branches(u,37.,.51)*(.016+.7*strike(3.744));
 sky+=vec3(.496,.69,1.31)*(a+b)*(1.13-.91*mask)*2.11;
 float ripple=fb(u*vec2(4.,182.)+t*2.);
 vec3 sea=vec3(.113,.142,.286)*(.38+.81*ripple);
 sea+=vec3(1.,.42,.24)*gauss((u.y-horizon)*13.)*(.3+ripple);
 sea+=vec3(.47,.6,1.33)*sq(ripple)*vol*.97*gauss((u.x+ripple*.23)*3.88);
 sky=mix(sky,sea,ease(.01,-.046,u.y-horizon));
 return sky;
}
vec3 globe(vec3 o,vec3 d,vec2 hit,float vol){
 vec3 x=o+hit.x*d;
 vec3 n=normalize(x);
 vec3 r=reflect(d,n);
 float facing=-dot(d,n);
 float fres=pow(1.-sat(facing),3.61);
 vec3 ins=refract(d,n,.727);
 vec3 ex=x-ins*(2.*dot(x,ins));
 vec3 outD=refract(ins,-normalize(ex),1.378);
 vec3 ref=room(outD);
 vec3 middle=x-dot(ins,x)*ins;
 vec3 sky=weather(middle*1.245,ins,vol);
 sky=mix(ref,sky,.18+.82*ease(.03,.444,facing));
 vec3 rim=room(r)*.729;
 float high=ease(.23,.261,r.y)*ease(.717,.698,r.y)*ease(-.864,-.844,r.x)*ease(-.36,-.378,r.x);
 high*=.91+.06*cos(r.x*155.);
 high+=1.24*gauss((r.y-.74)*41.)*ease(.561,-.52,r.x);
 high+=.77*gauss((r.y-.652)*133.)*gauss((r.x+.381)*2.);
 high+=.37*gauss((r.x-.679)*44.)*gauss(r.y*3.7);
 rim+=vec3(1.3,1.7,2.1)*high;
 float g=gauss((facing-.118)*12.);
 vec3 c=mix(sky,rim,.061+.91*fres);
 c+=vec3(.38,.65,1.)*high*(.266+.47*fres);
 c+=vec3(.17,.59,1.09)*g*(.36+.197*vol);
 c+=vec3(1.5,.63,.33)*gauss((facing-.39)*23.)*ease(.05,-.69,n.y);
 c+=vec3(.81,.91,1.)*pow(sat(dot(r,normalize(vec3(-.59,.566,.811)))),131.)*2.;
 return c;
}
vec3 scene(vec2 p){
 float a=-.194+.296*sin(t*1.37-.47);
 vec3 ro=vec3(4.6*sin(a),.4+.369*sin(1.622*t),4.6*cos(a));
 ro*=1.+.137*sin(t*1.72-.47)-.109*ease(3.,4.31,t);
 vec3 rd=ray(ro,vec3(.09*sin(t*2.06),-.11,0),p,1.619);
 vec2 h=orbHit(ro,rd);
 float vol=voltage();
 if(h.x>.0)return globe(ro,rd,h,vol);
 vec3 c=room(rd);
 float z=(-1.003-ro.y)/rd.y;
 if(z>.0){
   vec3 floorPt=ro+rd*z;
   vec2 q=floorPt.xz;
   vec3 ref=rd*vec3(1,-1,1);
   vec2 rip=nx(floorPt.xz*vec2(7,282));
   ref=normalize(ref+.053*(rip.xyx-.5));
   vec2 b=orbHit(floorPt,ref);
   vec3 ink=room(ref);
   if(b.x>0.)ink=globe(floorPt,ref,b,vol);
   vec3 floorCol=rgb(0x10132a)+.036*rip.x;
   float r=length(q);
   floorCol+=vec3(.156,.365,.873)*gauss((r-.71)*3.)*vol;
   floorCol+=ink*(.51+.43*rip.y);
   floorCol*=1.-.84*gauss(r*1.328);
   float y0=q.y-.6*sin(2.64*q.x-.5)-1.61;
   float f=ease(.067,.034,abs(y0));
   floorCol=mix(floorCol,rgb(0xee2131)*(.61+.27*cos(q.x*103.-y0*35.)+.19*sin(54.*y0)),f);
   c=mix(floorCol,c,ease(6.,17.,z));
 }
 return c;
}
