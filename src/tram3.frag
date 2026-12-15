#include "train.inc"
in vec3 world,vn,texcoord;
uniform int shadowPass,layer;
vec3 colorFor(int id){
 if(id==1||id==13)return rgb(0xe62336);
 if(id==2||id==12)return rgb(0xffad14);
 if(id==3||id==11)return rgb(0x132449);
 if(id==4)return rgb(0x8b172b);
 if(id==5)return mix(rgb(0x066f96),rgb(0xffefa3),ease(.23,.29,texcoord.y));
 if(id==6)return vec3(2.,1.63,1.2);
 if(id==7)return rgb(0x066e7b);
 if(id==17)return rgb(0xf71432);
 if(id==18)return rgb(0x69334a);
 if(id==24)return rgb(0xfff1dd);
 if(id==43)return rgb(0xffce87);
 const int color[10]=int[](0xff4f39,0xffb00b,0x00848b,0x127366,0x5848bb,0x3d8bea,0x7dcc4d,0xed246b,0xc63a21,0xf38817);
 return rgb(color[(id-30)%10]);
}
void main(){
 if(shadowPass!=0){frag=vec4(0.);return;}
 vec3 o=carriageCam();
 vec3 L=trainKey;
 vec3 n=normalize(vn);
 vec3 v=normalize(o-world);
 float shadow=visibility(world+.026*n-course(distanceRun()),L,26.,.00051);
 vec3 col=colorFor(int(texcoord.z));
 float diffuse=max(0.,dot(n,L));
 vec3 light=vec3(.50,.49,.676)+.184*n.y+vec3(.852,.707,.387)*shadow*diffuse;
 float rim=pow(1.-abs(dot(n,v)),4.);
 vec3 c=col*light+.263*rim*col;
 c+=vec3(1.3,1.06,.627)*.434*pow(sat(dot(normalize(v+L),n)),32.)*shadow;
 c+=vec3(.25,.16,.084)*sat(-n.y);
 if(texcoord.z==5.)c+=vec3(.38,.21,.04);
 if(texcoord.z==43.)c*=.811+.209*fb(texcoord.xy*vec2(14.,2.));
 if(layer==3)c*=.718+.363*ease(-9.,2.,world.y);
 float depth=length(o-world);
 if(layer==4)c=mix(c,vec3(1.,.94,.84),.62);
 vec3 sky=mix(rgb(0xffc389),rgb(0xffefd3),ease(-15.,1.,world.y));
 c=mix(c,sky,.973*ease(5.23,44.9,depth));
 c=mix(c,vec3(1.,.773,.613),ease(-1.61,-14.1,world.y));
 frag=vec4(c,1.);
}
