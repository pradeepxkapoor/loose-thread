uniform vec2 res,offset;
uniform float T,t,duration;
uniform sampler2D randoms;
#ifndef VERTEX
#ifndef PARTICLE
in vec2 vUV;
#endif
out vec4 frag;
#endif
const vec2 aspect=vec2(1.77777777778,1);
const float PI=3.14159265359,TAU=6.28318530718;
#define sat(x) clamp(x,0.,1.)
#define sq(x) ((x)*(x))
#define S(a,b,x) smoothstep(float(a),float(b),x)
float ease(float a,float b,float x){float v=sat((x-a)/(b-a));return v*v*(3.-2.*v);}
float step5(float x){x=sat(x);return x*x*x*(x*(x*6.-15.)+10.);}
float h1(float p){p=fract(p*.1031);p*=p+33.33;p*=p+p;return fract(p);}
vec3 h3(float p){uvec3 j=uvec3(floatBitsToUint(p))+uvec3(1,54853,791953);j=(j^(j>>16u))*0x7feb352du;j=(j^(j>>15u))*0x846ca68bu;return vec3(j^(j>>16u))/4294967296.;}
float h2(vec2 p){vec3 q=fract(p.xyx*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec2 h22(vec2 p){vec3 q=fract(p.xyx*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);return fract((q.xx+q.yz)*q.zy);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
vec2 dir(float a){return vec2(cos(a),sin(a));}
float box(vec2 p,vec2 b){vec2 d=abs(p)-b;return length(max(d,vec2(0)))+min(max(d.x,d.y),0.);}
float seg(vec2 p,vec2 a,vec2 b){vec2 d=b-a;return length(p-a-d*sat(dot(p-a,d)/dot(d,d)));}
float sd(vec2 p){return dot(p,p);}
float sd(vec3 p){return dot(p,p);}
float n2(vec2 p){vec2 f=fract(p); return textureLod(randoms,(floor(p)+f*f*(3.-2.*f)+.5)/512.,0.).r;}
vec2 nx(vec2 p){vec2 f=fract(p);return textureLod(randoms,(floor(p)+f*f*(3.-2.*f)+.5)/512.,0.).gb;}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);vec2 uv=i.xy+f.xy+i.z*vec2(37,17)+.5;return mix(textureLod(randoms,uv/512.,0.).r,textureLod(randoms,(uv+vec2(37,17))/512.,0.).r,f.z);}
const mat2 turn=mat2(.8,.6,-.6,.8);
float fb(vec2 p){float s=0.,a=.51;for(int i=0;i<6;i++){s+=a*n2(p);p=turn*p*2.02+31.7;a*=.5;}return s;}
float fb3(vec3 p){float s=0.,a=.51;for(int i=0;i<5;i++){s+=a*n3(p);p=p.yzx*2.03+31.7;a*=.5;}return s;}
float flick(vec2 p){return textureLod(randoms,p/512.,0.).r;}
vec3 rgb(int c){return vec3((c>>16)&255,(c>>8)&255,c&255)/255.;}
vec3 over(vec3 col,vec4 a){return mix(col,a.rgb,a.a);}
vec4 stamp(sampler2D art,vec2 uv){
 vec4 b=texture(art,uv); b.a*=step(max(abs(uv.x-.5),abs(uv.y-.5)),.5);return b;
}
vec3 spectrum(float t0){return .55+.45*cos(TAU*(t0+vec3(0.,.67,.34)));}
vec3 ray(vec3 ro,vec3 to,vec2 p,float lens){vec3 f=normalize(to-ro),r=normalize(cross(f,vec3(0,1,0)));return normalize(r*p.x+cross(r,f)*p.y+f*lens);}
float aa(float d){return 1.-smoothstep(-.64/res.y,.64/res.y,d);}
float gauss(float x){return exp(-x*x);}
float star(vec2 p,float r){vec2 v=abs(p/r);return exp(-length(v)*2.)+.5*exp(-sqrt(v.x*v.y)*4.-length(v)*.24);}
float sunFlare(vec2 p){float l=length(p);return .15*exp(-8.*l)+.4*exp(-34.*l)+.5*exp(-220.*abs(p.y)-abs(p.x)*8.)+2.*exp(-154.*l);}
vec3 skyPoints(vec2 p,float sc,float time){
 vec2 f=fract(p*sc),i=floor(p*sc);vec2 r=h22(i);float d=length(f-.1-.8*r);float k=h2(i+1.8);
 return mix(vec3(.54,.72,1),vec3(1.,.77,.54),r.x)*S(.81,1.,k)*(.65+.35*sin(time*3.+r.y*38.))*(1.2*gauss(d*sc*830./res.y)+.32*exp(-21.*d));}
