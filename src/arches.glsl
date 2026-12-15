// The clothesline becomes a cord, unspooling through an illustrated model.
float solid(vec3 p,vec3 b){
 vec3 h=abs(p)-b;
 return min(max(h.x,max(h.y,h.z)),0.)+length(max(h,0.));
}
float camz(){return -3.35+7.6*t;}
vec2 lineAt(float z){
 return vec2(.93*sin(z*1.19-1.42*t),1.46+.83*sin(z*.89-1.89*t-.69));
}
vec2 map0(vec3 p){
 vec2 q0=p.xy-lineAt(p.z);
 float cord=(length(q0)-.083)*.593;
 p.z=mod(p.z+2.,4.)-2.;
 vec3 q=vec3(abs(p.x)-2.16,p.y-2.01,p.z);
 float arch=length(vec2(p.x,max(q.y,0.)))-1.86;
 float d=max(-arch,solid(q,vec3(.39,2.89,.35)));
 d=min(d,max(-arch,solid(p-vec3(0,3.71,0),vec3(2.31,1.11,.34))));
 d=min(d,solid(q+vec3(0,.13,0),vec3(.491,.13,.429)));
 d=min(d,solid(q+vec3(0,1.76,0),vec3(.552,.262,.462)));
 d=min(d,solid(vec3(abs(p.x)-2.31,p.y-4.4,p.z),vec3(.245,.48,2.)));
 d-=.013;
 if(cord<min(p.y,d))return vec2(cord,3.);
 if(p.y<d)return vec2(p.y,1.);
 return vec2(d,2.);
}
float lineMask=0.;
vec3 scene(vec2 uv){
 vec3 ro=vec3(.078*sin(t*2.2),2.24+.316*cos(3.16*t),camz());
 ro.x=-.35*lineAt(ro.z).x;
 ro.y=max(ro.y,lineAt(ro.z).y+.44);
 vec3 target=vec3(.12*sin(t*2.53),1.54+.34*sin(3.28*t),ro.z+4.32);
 vec3 rd=ray(ro,target,rot(.289*sin(t*3.141+.3))*uv,.861);
 vec3 l=normalize(vec3(-.829,.637,.482));
 float z=.0;
 vec2 hit;
 vec3 p;
 for(int i=0;i<150;i++){
   p=ro+z*rd;hit=map0(p);
   if(hit.x<.001||z>62.)break;
   z+=hit.x*.966;
 }
 vec3 c;
 vec3 sky=mix(rgb(0xffe5bb),rgb(0x3492cc),ease(-.09,.54,rd.y));
 if(hit.x>.003||z>61.)return sky;
 vec2 a=vec2(.00081,0);
 vec3 n=normalize(vec3(map0(p+a.xyy).x,map0(p+a.yxy).x,map0(p+a.yyx).x)-hit.x);
 float s=.021,shade=1.,occl=0.;
 for(int i=0;i<29;i++){
   float d=map0(p+l*s+n*.009).x;
   shade=min(shade,d*23./s);
   if(d<0.||s>9.)break;
   s+=d;
 }
 for(int i=1;i<5;i++){
   float h=.19*float(i);
   occl+=sat(1.-map0(p+n*h).x/h)*.17;
 }
 float grain=fb3(p*34.);
 vec3 red=rgb(0xf24434),ivory=rgb(0xffe1b8),turq=rgb(0x208e96),sunny=rgb(0xffb82e);
 vec3 stone=red;
 float w=abs(p.x);
 if(hit.y==1.){
    vec2 q=vec2(w,p.z);
    float u=abs(fract(p.z*1.3)-.5);
    stone=mix(ivory,turq,ease(1.14,1.155,w));
    if(abs(w-1.084)<.021||abs(w-1.266)<.048)stone=red;
    if(w<.041&&u<.33)stone=sunny;
    if(w>1.34&&w<1.69)stone=mix(turq,ivory,ease(.174,.158,abs(w-1.51)+.39*u));
    stone*=1.-.18*ease(.01,.0,abs(fract(p.z*.5+.5)-.5));
 }else if(hit.y==2.){
    vec2 q=p.xy-vec2(0.,2.01); float r=length(q);
    float b=abs(fract(atan(q.y,q.x)*9.23)-.5);
    if(p.y>2.){
      if(r<2.37)stone=mix(ivory,turq,ease(.233,.243,b));
      if(r<1.914||abs(r-2.354)<.027)stone=sunny;
      if(r>2.4&&abs(n.z)>.9){
         vec2 a0=q*3.64;vec2 v=abs(fract(a0+.5)-.5);
         if(length(v)<.097)stone=ivory;
      }
    }else{
      float a0=abs(fract(p.y*2.29)-.5);
      if(p.y<.52||p.y>1.751)stone=turq;
      else if(abs(n.z)>.9&&abs(w-2.137)+a0*.4<.261)stone=mix(ivory,sunny,step(.162,a0));
      if(abs(p.y-.46)<.036||abs(p.y-1.84)<.032)stone=sunny;
    }
 }
 stone*=1.+(grain-.5)*.26;
 float sun=sat(dot(l,n))*sat(shade);
 vec3 lit=vec3(.468,.392,.521)+vec3(.0,.089,.119)*sat(n.y)+vec3(.783,.712,.55)*sun;
 c=lit*stone*(1.-occl)+vec3(.014,.016,.04);
 if(hit.y==3.){
    lineMask=1.;
    vec2 a0=p.xy-lineAt(p.z);
    float twist=atan(a0.y,a0.x)*4.+52.*(p.z-t*4.56);
    float rib=.5+.5*cos(twist);
    c=rgb(0xf50b29)*(.784+.31*sun+.209*n.y+.103*rib);
    c+=vec3(.84,.428,.294)*(.072+.18*rib)*pow(sat(dot(n,normalize(l-rd))),6.);
    c+=vec3(.372,.155,.054)*sq(1.-abs(dot(n,rd)));
 }
 return mix(c,vec3(1.,.789,.621),1.-exp(-min(56.,z)*.043));
}
void main(){
 vec3 c=scene((vUV+offset/res-.5)*aspect);
 frag=vec4(c,lineMask);
}
