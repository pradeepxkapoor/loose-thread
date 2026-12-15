#include "shaving.inc"
in vec3 world,vn,texcoord;
flat in float variety;
uniform int shadowPass,layer;
void main(){
 if(shadowPass!=0){frag=vec4(1);return;}
 vec3 l=normalize(vec3(.44,.79,.39));
 vec3 n=normalize(vn);
 vec3 v=normalize(vec3(0,0,4.)-world);
 float diff=dot(n,l);
 float shadow=visibility(world+.00281*l,l,5.,.0000841);
 if(dot(n,v)<0.)n=-n;
 vec3 s=cedar(texcoord.xy,variety,1.);
 float fk=abs(dot(n,v));
 float hl=pow(sat(dot(n,normalize(v+l))),116.);
 if(layer==0){
    s=rgb(0xd81911)+.035*(n2(texcoord.xy*vec2(139.,11.))-.5);
    if(texcoord.z==3.)s=mix(rgb(0xeb9952),rgb(0xffd299),fb(texcoord.xy*vec2(37.,2.)));
    if(texcoord.z==4.)s=rgb(0x2c2830)+.184*fb(texcoord.xy*vec2(41.,11.));
    if(texcoord.z>5.)s=rgb(0xffb427);
    s+=.081*ease(.061,.019,texcoord.x);
 }
 vec3 color=s*(vec3(.564,.519,.627)+max(0.,dot(n,l))*vec3(.91,.824,.691)*shadow);
 color+=vec3(.16,.224,.428)*pow(1.-fk,2.7);
 if(layer!=0)color+=s*vec3(1.,.467,.164)*sat(-dot(n,l))*shadow*.8;
 color+=hl*shadow;
 if(layer==2)color=mix(color,rgb(0x072539),.42);
 if(layer!=0&&T>49.22&&(.77-.116*world.x+.24*(fb(world.xy*3.)-.5))<1.28*ease(49.23,50.039,T))discard;
 frag=vec4(color,1.);
}
