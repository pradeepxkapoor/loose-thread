#include "run.inc"
out vec3 color;
void main(){
 float id=float(gl_VertexID/8);
 float u=float(((gl_VertexID%8)+1)/2)/4.;
 vec3 h=h3(id+4.),rnd=h3(id+129.);
 float k=.207*sin(t*2.11);
 float tilt=-.432+.19*cos(t*2.);
 float lens=2.47+.19*sin(t*3.13);
 float speed=.31;
 vec2 z=(h.xy-.5)*vec2(2.93,2.24);
 z.x=mod(z.x+1.465-t*speed,2.93)-1.465;
 vec2 uv=z+vec2(speed*t,0.);
 float phi=5.*z.y+4.*z.x+3.*sin(6.6*z.x+2.*z.y-1.51*t);
 float dist=length((z+vec2(.129-.107*t,.281))*vec2(.743,1.));
 float phase=sin((dist+.041*sin(phi))*22.-8.*t);
 float x=uv.x,y=uv.y;
 vec2 direction=dir(1.403+.81*sin(3.*x+5.*y)+1.8*sin(3.*y-.92*t));
 float lift=.0;
 float wave=sin(10.*y+2.*x+4.*cos(4.*x+1.*y))*.041;
 vec3 dye=mix(rgb(0x021850),rgb(0x0938b4),ease(-.83,.1,phase));
 dye=mix(dye,rgb(0x06c4b6),ease(.0,.66,phase));
 dye=mix(dye,rgb(0x04948b),ease(.61,1.,phase));
 vec2 uz=(z+vec2(.102-.108*t,.044))/.92;
 float frame=runnerId(T);
 vec4 b=pose(uz,frame);
 float w=pose(uz+vec2(.0,-.009),frame).a;
 float h0=pose(uz+vec2(.018,.031),frame).a;
 dye*=1.-.52*h0;
 dye=mix(dye,mix(b.rgb*vec3(1.,.682,.587),vec3(1.,.097,.165),.236),b.a);
 if(b.a>.4){
   direction=dir(3.21+cos(uv.y*16.+2.6*z.x)*.44);
   dye=mix(dye,rgb(0xffce6c),ease(.68,.9,b.g));
   if(b.g<.31)dye*=vec3(.534,.331,.548);
   dye+=vec3(.26,.31,.23)*(1.-w);
 }
 lift=.087*b.a+wave+.02*sin(4.*t+8.*z.x);
 float high=.066+.014*rnd.x+.019*b.a;
 vec3 p=vec3(z,lift);
 vec2 tangent=direction*(.172+.63*u)+.264*(rnd.yz-.5);
 p+=vec3(tangent,.812+.114*cos(h.x))*high*u;
 p.xy=rot(k)*p.xy;
 p.yz=rot(tilt)*p.yz;
 float light=.506+.36*dot(direction,vec2(-.72,.69))+.18*rnd.x;
 color=dye*(.037+.836*u)*(.673+.44*light)*(.69+.514*rnd.z);
 color+=vec3(.072,.061,.102)*pow(sat(light),4.)*u;
 float z0=2.88-p.z;
 vec2 at=p.xy*lens/z0;
 gl_Position=vec4(2.*(at-offset/res)/aspect,-p.z*.71,1.);
}
