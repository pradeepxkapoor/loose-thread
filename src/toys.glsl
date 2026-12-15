float cube(vec3 p,vec3 b){vec3 q=abs(p)-b;return length(max(q,0.))+min(max(max(q.x,q.y),q.z),0.);}
float cyl(vec3 p,float r,float h){return box(vec2(length(p.xz),p.y),vec2(r,h));}
float ring(vec3 p,float r,float w){return length(vec2(length(p.xy)-r,p.z))-w;}
vec2 op(vec2 a,float b,float id){return b<a.x?vec2(b,id):a;}
float spring(vec3 p){
 float theta=atan(p.z,p.x);
 float d=p.y*3.15-theta/TAU;
 float y=(floor(d+.5)+theta/TAU)/3.15;
 float z=length(vec2(length(p.xz)-.35,(p.y-y)))-.072;
 return max(z,abs(p.y)-.649);
}
float stroke(){return 1.-ease(.01,.324,abs(fract(t*2.+.5)-.5));}
vec2 shape(vec3 p){
 vec2 f=vec2(p.y+1.36,1.);
 f=op(f,p.z+2.6,2.);
 float hit=stroke();
 // Continuous conveyor. Each metered step positions one blank under the ram.
 vec3 q=p+vec3(0,.788,0);
 f=op(f,cube(q,vec3(3.55,.262,.79))-.068,7.);
 q.x=mod(q.x+.17,.35)-.17;
 q.yz-=vec2(.009,.858);
 f=op(f,length(q)-.084,5.);
 q=p;
 float slide=floor(2.*t)+ease(.179,.813,fract(2.*t));
 q.x-=1.78*slide;
 q.x=mod(q.x+.89,1.78)-.89;
 q.y+=.268;
 float raw=cyl(q,.706,.139)-.04;
 float bore=cyl(vec3(abs(q.x)-.199,q.y,abs(q.z)-.199),.093,.42);
 float groove=length(vec2(length(q.xz)-.542,q.y-.177))-.033;
 float k=ease(-.012,.029,p.x-q.x+(fract(2.*t)>.5?-.086:.076)+.221*hit);
 raw=max(raw,-bore-(1.-k)*.88);
 raw=max(raw,-groove);
 f=op(f,raw,3.);
 // Spring-loaded press with yellow cap and four rounded punches.
 q=p-vec3(0,.952-.864*hit,0.);
 f=op(f,cyl(q,.744,.139)-.032,4.);
 f=op(f,cyl(q-vec3(0,.231,0),.612,.091)-.031,5.);
 f=op(f,cyl(q-vec3(0,1.18,0),.228,.897)-.012,6.);
 f=op(f,cyl(vec3(abs(q.x)-.199,q.y+.352,abs(q.z)-.199),.072,.182)-.014,5.);
 q.y-=.9;
 q.y*=1.13-.41*hit;
 f=op(f,spring(q)*.823,9.);
 // Coral overhead crank and green gantry.
 q=p+vec3(0.,.022,1.37);
 f=op(f,max(ring(q,2.07,.192),-q.y-.6),6.);
 q=p-vec3(-1.84,.888+.11*sin(t*6.29),-1.31);
 q.xy=rot(3.14159*t)*q.xy;
 f=op(f,ring(q,.684,.147),4.);
 f=op(f,cube(q,vec3(.581,.057,.05))-.052,5.);
 f=op(f,cube(q,vec3(.064,.682,.05))-.042,5.);
 f=op(f,length(q)-.201,3.);
 q=p-vec3(1.86,.87,-1.09);
 q.xy=rot(-t*4.)*q.xy;
 f=op(f,ring(q,.537,.15),8.);
 f=op(f,cube(q,vec3(.524,.059,.073))-.031,5.);
 f=op(f,length(q)-.198,6.);
 q=p-vec3(2.01,1.937,-1.45);
 f=op(f,cube(q,vec3(.582,.16,.378))-.069,4.);
 q=p-vec3(-2.,-.32,-1.494);
 f=op(f,cube(q,vec3(.371,.716,.402))-.088,8.);
 return f;
}

vec3 scene(vec2 u){
 vec3 ro=vec3(2.12*sin(t*1.84-1.7),2.26+1.318*cos(t*3.4),5.47);
 vec3 rd=ray(ro,vec3(0,.21,0),u,2.04);
 vec3 p;float z=.0;vec2 f;
 for(int i=0;i<132;i++){p=ro+rd*z;f=shape(p);if(f.x<.0006)break;z+=f.x*.87;}
 vec2 a=vec2(.0015,0);
 vec3 n=normalize(vec3(shape(p+a.xyy).x,shape(p+a.yxy).x,shape(p+a.yyx).x)-f.x);
 vec3 l=normalize(vec3(-.54,1.,.47));
 float shadow=1.;
 float dist=.012;
 for(int i=0;i<42;i++){
   float d=shape(p+n*.006+l*dist).x;
   shadow=min(shadow,5.*d/dist);dist+=clamp(d,.014,.23);if(d<.0002||dist>4.)break;
 }
 float ao=0.;
 for(int i=1;i<=5;i++){
   float r=.047*float(i*i);
   ao+=sat(1.-shape(p+n*r).x/r)*.16;
 }
 int id=int(f.y);
 vec3 pigment=rgb(0xffb6ad);
 if(id==2)pigment=rgb(0xff91b7);
 if(id==3)pigment=rgb(0xff4420);
 if(id==4)pigment=rgb(0x194ddf);
 if(id==5)pigment=rgb(0xffbc13);
 if(id==6)pigment=rgb(0x16cbb0);
 if(id==7)pigment=mix(rgb(0x271d3a),rgb(0xffedda),mod(floor((p.x-1.78*(floor(2.*t)+ease(.179,.813,fract(2.*t))))*4.22)+floor(p.y*4.22),2.));
 if(id==8)pigment=rgb(0xbc63e4);
 if(id==9)pigment=mix(rgb(0xeb4889),rgb(0xffecd3),step(0.,sin(36.*(rot(t*2.)*p.xy).y)));
 float lit=max(dot(n,l),.0);
 float gloss=pow(sat(dot(n,normalize(l-rd))),39.)*.39*sat(shadow);
 vec3 base=pigment*(vec3(.63,.47,.59)+.1*n.y+.53*sqrt(lit*sat(shadow)))+gloss;
 return (base+vec3(.18,.13,.24)*pow(sat(1.+dot(rd,n)),3.))*(1.-ao);
}
