#include "tea.inc"
#include "studio.inc"
uniform sampler2D art_delft;
uniform int shadowPass;
in vec3 world,vn,coord,local;
flat in float obj,material,partSeed;
void main(){
 if(shadowPass>0){frag=vec4(1);return;}
 mat3 frame=mat3(1.);
 vec3 n=normalize(vn);
 vec3 eye=potCam()-world;
 vec3 v=normalize(eye);
 vec3 w=reflect(-v,n);
 float shadow=visibility(world+n*.012,key,12.,.000184);
 float ndl=sat(dot(n,key));
 float spec=pow(sat(dot(w,key)),79.);
 vec3 col=rgb(0xfff7ed);
 float gold=0.;
 float rough=.16;
 float shade=1.;
 int mat=int(material);
 bool floor0=mat==20;
 if(mat==1){
    vec2 uv=vec2(fract(coord.x*2.+.0),sat((local.y+.78)/1.514));
    col=textureGrad(art_delft,uv,dFdx(coord.xy*vec2(2.,1.)),dFdy(coord.xy*vec2(2.,1.))).rgb;
    gold=step(.698,local.y);
    if(dot(v,n)<-.13&&burstTime(obj)<.029){col=rgb(0x371a21);gold=0.;}
    shade=(1.-.49*ease(.612,.751,local.y))*(1.-.32*ease(.1,-.699,local.y));
 }
 if(mat==2||mat==4||mat==6)gold=1.;
 if(mat==3){
    float a=coord.x*TAU;
    col=mix(rgb(0xfefae7),rgb(0x0f3381),ease(.31,.47,sin(a*27.+coord.y*3.))*ease(.328,.49,coord.y));
    if(coord.y<.51)gold=1.;
 }
 if(mat==5||mat==8){
    float v=coord.y;
    float f=sq(sin(v*41.+coord.x*7.));
    col=mix(rgb(0xfff9ea),rgb(0x214387),step(.82,f));
    if(mat==8)col=mix(rgb(0xeceafa),rgb(0x0e2774),ease(.3,.6,sin(v*3.14159)));
    if(min(v,1.-v)<.17)gold=1.;
 }
 if(mat==7)col=rgb(0x080a1d);
 if(mat>=10&&mat<14)gold=1.;
 if(mat>=14&&mat<20)col=rgb(0xc71a1e);
 if(obj>.1 && !floor0){
    float h=h1(obj+31.);
    if(h<.33)col=mix(rgb(0xb82123),rgb(0xffeed2),col.r);
    else if(h<.66)col=mix(rgb(0x116756),rgb(0xfcffff),col.r);
 }
 if(floor0){
   vec2 z=(world.xz+vec2(T*4.27,0))*.57;
   vec2 m=fract(z)-.5;
   float pattern=mod(floor(z.x)+floor(z.y),2.);
   col=mix(rgb(0xfcb281),rgb(0xffdec4),pattern);
   float uv=max(abs(m.x),abs(m.y));
   col*=.94+.06*ease(.499,.492,uv);
   col=mix(col,rgb(0xbb685a),ease(.459,.467,uv)*ease(.478,.465,uv)*.47);
   if(abs(m.x)+abs(m.y)>.847)col=rgb(0x38818f);
   col*=.93+.117*n2(world.xz*42.+T);
   float ao=0.;
   for(int i=0;i<40;i++){
     float j=float(i);
     vec3 p=potLoc(j);
     ao+=gauss(length((world.xz-p.xz)*vec2(.74,1.08)));
   }
   shade*=1.-.54*sat(ao)*(1.-ease(16.62,17.42,T));
   rough=.81;
 }
 float sparkle=pow(sat(dot(w,normalize(vec3(.26,.58,.81)))),151.);
 vec3 env=studio(w);
 float fres=pow(1.-abs(dot(n,v)),3.);
 vec3 lit=vec3(.418,.477,.603)+.266*n.y+vec3(.686,.57,.415)*sqrt(ndl)*shadow;
 lit+=vec3(.44,.25,.155)*sat(-n.y);
 vec3 a=col*lit*shade;
 a+=(spec*shadow+sparkle)*vec3(.87,.718,.521);
 a+=env*(.112+.311*fres)*(1.-rough);
 a=mix(a,vec3(1.,.647,.196)*(.153+.764*env+.32*ndl*shadow+.42*spec),gold);
 if(floor0)a=col*(vec3(.71,.71,.85)+vec3(.339,.357,.21)*shadow)*shade;
 a=mix(a,rgb(0xffcb98),.81*ease(5.1,26.1,length(eye)));
 frag=vec4(a,clamp(length(eye)/36.,.022,.99));
}
