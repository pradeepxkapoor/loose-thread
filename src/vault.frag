#include "sanctuary.inc"
#include "shaving.inc"
uniform int shadowPass,layer;
in vec3 world,vn,texcoord;
flat in float unitId;
void main(){
 if(shadowPass!=0){frag=vec4(0.);return;}
 vec3 c=carriage();
 vec3 n=normalize(vn);
 vec3 v=normalize(c-world);
 vec3 L=lamp;
 if(dot(n,v)<0.)n=-n;
 float ndl=dot(n,L);
 float sun=visibility(world+.023*L-c-vec3(0.,4.,-9.),L,23.,.00051);
 float id=texcoord.z;
 vec3 albedo=cedar(texcoord.xy,id+unitId,1.);
 float light=max(0.,ndl)*sun;
 float scatter=(.246+.52*sun)*sat(-ndl);
 float ambience=.401+.092*n.y;
 vec3 lit=vec3(.913,.723,.874)*ambience+vec3(1.21,1.075,1.014)*light+vec3(.945,.524,.425)*scatter;
 vec3 color=albedo*lit+.136*albedo+.116*sq(1.-abs(dot(n,v)))*vec3(1.,.413,.245);
 if(id>=16.){
   albedo=vec3(.973,.733,.471);
   if(id>28.)albedo=lacquer(unitId+id);
   if(id==23.)albedo=vec3(.91,.508,.138);
   if(id==40.){
     vec2 z=world.xz*.319;
     vec2 p=abs(fract(z+.5)-.5);
     float m=p.x+p.y;
     albedo=mix(rgb(0xe09148),rgb(0xf4be72),step(.5,m));
     albedo=mix(albedo,rgb(0x075464),ease(.74,.761,m));
     albedo=mix(albedo,rgb(0x703f29),ease(.01,.0,abs(m-.816)));
     albedo*=.71+.49*fb(world.xz*vec2(38.,2.2));
     if(abs(world.x)<2.46){
       float w=abs(world.x);
       albedo=mix(rgb(0x701d29),rgb(0xc51923),.32+.38*cos(m*8.));
       float d=abs(w-2.03);
       if(d<.076||abs(w-2.284)<.038||d<.173&&m<.336)albedo=rgb(0xf2a24f);
     }
   }
   float k=pow(sat(dot(n,normalize(v+L))),28.);
   color=albedo*(vec3(.423,.456,.642)+.146*n.y+vec3(1.24,1.04,.774)*light)+k*(.054+.621*sun);
   if(id==23.)color+=vec3(.5,.306,.23)*pow(1.-abs(dot(n,v)),2.);
 }
 float distance0=length(c-world);
 vec3 air=vec3(.484,.509,.633);
 float high=exp(-.004*sq(world.y-9.));
 color=mix(color,air,1.-exp(-.025*distance0));
 color+=vec3(.762,.714,.603)*ease(24.,51.,distance0)*(.431+.264*high);
 frag=vec4(color,distance0/74.);
}
