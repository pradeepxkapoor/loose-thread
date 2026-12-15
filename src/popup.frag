#include "party.inc"
uniform sampler2D art_facade;
uniform int shadowPass,layer;
in vec3 world,texcoord,rest;
in float reveal;
vec3 hue(float k){
 int j=int(k+.3);
 if(j==17)return rgb(0xfa1c39);
 if(j==18)return rgb(0xffb723);
 if(j==19)return rgb(0x08788e);
 if(j==20)return rgb(0xff8e91);
 if(j==21)return rgb(0x2457ac);
 if(j==22)return rgb(0x18a87d);
 if(j==23)return rgb(0xa21446);
 if(j==24)return rgb(0xfd5849);
 if(j==25)return rgb(0x3cd8b8);
 if(j==26)return rgb(0x172c55);
 if(j==27)return rgb(0xe3092d);
 if(j==28)return rgb(0xffbcb0);
 if(j==29)return rgb(0xffd298);
 return rgb(0xfff3cc);
}
vec3 page(vec2 p){
 float x=abs(p.x);
 float w=abs(fract(p.x/2.5+.5)-.5);
 vec3 c=mix(rgb(0xffebbf),rgb(0xffc778),step(.5,fract(p.x/5.)));
 c=mix(c,rgb(0x59c6b5),ease(.91,.934,x));
 if(w<.032)c=rgb(0xf8df98);
 float r=abs(fract(p.y*.83)-.5);
 if(w<.008&&r<.325)c=hue(17.);
 if(abs(x-.92)<.042||abs(x-1.096)<.028)c=hue(17.);
 if(x<.84&&x>.774)c=hue(18.);
 vec2 d=vec2(w,r);
 if(x>.932&&d.x>.068&&dot(d-vec2(.25),d-vec2(.25))<.005)c=mix(c,hue(16.),.35);
 return c;
}
void main(){
 if(shadowPass!=0){frag=vec4(1.);return;}
 vec3 eye=partyFrom();
 vec3 n=normalize(cross(dFdx(world),dFdy(world)));
 vec3 v=normalize(eye-world);
 if(dot(n,v)<0.)n=-n;
 float id=texcoord.z;vec2 uv=texcoord.xy;
 vec3 col=hue(id);
 if(layer==0)col=page(rest.xz);
 if(layer==1){
   if(id<15.5){
     vec2 tile=vec2(mod(id,4.),3.-floor(id*.25));
     col=texture(art_facade,(tile+.005+.99*uv)*.25).rgb;
   }else if(id>=32.){
     col=hue(id-16.);
     vec2 q=uv*vec2(10.,8.);
     q.x+=.5*mod(floor(q.y),2.);
     float l=length(vec2(fract(q.x)-.5,fract(q.y)-.795));
     col=mix(col,col*.67,ease(.084,.029,abs(l-.722)));
   }
   col=mix(mix(hue(16.),col,.58),col,reveal);
 }
 if(layer==3){
   col=rgb(0xee1128)*(.96+.117*sin(uv.x*TAU*3.-uv.y*1400.+T*22.));
 }
 float paper=.61*n3(rest*106.)+.39*n3(rest*218.);
 col*=.883+.225*paper;
 vec3 L=lamp;
 float cosine=dot(n,L);
 float sun=visibility(world+.022*L+.017*n-vec3(0,3,0),L,23.,.00037);
 vec3 lit=vec3(.52,.459,.607)+.091*n.y;
 lit+=vec3(.743,.682,.484)*sat(cosine)*sun+vec3(.462,.179,.123)*sat(-cosine)*sun;
 lit+=.078*sat(1.-abs(n.y));
 vec3 c=col*lit+.032*vec3(1.,.4,.6);
 if(layer==2||layer==3)c+=col*.104;
 if(layer==6)c=col*(.854+.142*sun);
 float far0=length(eye-world);
 vec3 air=rgb(0xffccd0);
 c=mix(c,air,.541*ease(18.,54.,far0));
 frag=vec4(c,far0/54.);
}
