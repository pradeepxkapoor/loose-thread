#include "studio.inc"
uniform sampler2D art_delft;
in vec3 world,vn,texcoord;
flat in float variety;
void main(){
 vec3 v=normalize(vec3(0,0,5.6)-world);
 vec3 n=normalize(vn);
 vec3 r=reflect(-v,n);
 float mat=texcoord.z;
 vec3 light=studio(r);
 vec3 metal=vec3(.084,.05,.17)+light*vec3(.856,.788,.881)+vec3(.85,.46,.217)*gauss(r.y*2.+r.x*.31);
 vec3 c=metal;
 vec2 f=texcoord.xy;
 if(mat==1.){
   float ring=ease(.894,.951,f.y);
   float w=fb3(2.*r+t*.53)+.183*fb(r.xy*8.+t*.44);
   vec3 oil=spectrum(w*1.37+t*.31+.127*r.z);
   c=mix(c,(.1+.97*oil)*(.46+.781*light)*1.55,.18+.83*ease(2.88,4.21,t));
   c=mix(c,metal*vec3(1.12,.68,.26),ring);
 }
 if(mat==2.){
   float lines=sin(f.x*36.*PI+cos(24.*f.y)*4.);
   c*=.74+.33*lines;
   if(f.y>.74)c=mix(c,vec3(.11,.413,.64),ease(.03,.81,lines));
 }
 if(mat==4.)c=metal*vec3(1.1,.732,.38);
 if(mat==3.)c=vec3(.97,.042,.154)*(.73+.56*light.g);
 if(mat>=10.){
   float k=mod(mat-10.,12.);
   vec2 uv=vec2(.35*f.x+.195+.053*sin(k),f.y);
   vec3 pigment=texture(art_delft,uv).rgb;
   float irid=ease(.24,.85,f.y);
   pigment=mix(pigment*.833,pigment.zxy*vec3(.25,1.03,1.43)+vec3(.0,.23,.32),.54*irid);
   c=pigment*(.525+.35*abs(n.z)+.21*f.y)+.093*light;
   c*=.74+.26*ease(.02,.37,f.x);
   if(min(f.x,1.-f.x)<.057||f.y>.912)c=metal*vec3(1.18,.682,.224);
 }
 c=mix(c,rgb(0x785890),.79*ease(1.,14.,-world.z));
 frag=vec4(c*.866,1.);
}
