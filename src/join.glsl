uniform sampler2D A,B;
uniform int mode;
uniform float phase;
vec3 speed(sampler2D tx,vec2 q,float f){
 vec3 c=vec3(0);
 vec2 dr=(q-.5)*f*.024;
 for(int i=0;i<16;i++){
 vec2 uv=q+dr*(float(i)-7.5);
 c+=vec3(texture(tx,uv-dr).r,texture(tx,uv).g,texture(tx,uv+dr).b);}
 return c/16.;
}
void main(){
 vec2 q=vUV,p=(q-.5)*aspect;
 float f=phase,e=ease(0.,1.,f),v=sin(f*PI),r=length(p),a=atan(p.y,p.x);
 vec3 A0=texture(A,q).rgb,B0=texture(B,q).rgb;
 vec3 col=mix(A0,B0,e);
 if(mode==1){
   float d=r+.27*(fb(p*8.)-.5);
   float u=e*1.6-.26;
   col=mix(A0,B0,ease(d-.12,d+.32,u));
   col+=vec3(1.,.69,.38)*(.85*gauss((u-d)*5.)+.4*pow(v,8.));
 }else if(mode==2){
   vec2 z=p-vec2(.16,.1);
   float d=length(z)+.48*(fb(z*5.)-.5)+.08*fb(z*75.);
   float u=e*1.9-.34;
   col=mix(A0,B0,ease(d-.07,d+.15,u));col=mix(col,rgb(0xc32218),v*.55*gauss((u-d)*12.));
 }else if(mode==3){
   float g=v*v*(1.-ease(.18,.58,r))/(1.+r*1.83);
   vec2 qp=rot(-g*2.4)*p;
   float w=ease(-.2,.2,e*1.8-.36-r-.15*sin(3.*a+r*16.));
   col=mix(texture(A,qp*(1.-g*.38)/aspect+.5).rgb,texture(B,qp*(1.-g*.21)/aspect+.5).rgb,w);
 }else if(mode==4){
   float z=.12*sin(p.x*6.+T*2.)+.26*fb(p*5.+T)+.07*fb(73.*p)+p.y;
   float d=e*2.-.78-z;
   col=mix(A0,B0,ease(-.08,.12,d));
   col+=vec3(.56,.84,1.)*.37*gauss(11.*d);
 }else if(mode==5){
   float w=ease(.12,.88,f+.56*(fb(p*3.+T*.26)-.5));
   col=mix(A0,B0,w)+min(A0,B0)*v*.54;
 }else if(mode==6||mode==10||mode==16){
   float z=r;
   if(mode==6)z+=.04*sin(a*5.+r*14.)+.06*fb(p*5.);
   if(mode==16)z*=1.+.18*cos(a*12.-f*2.);
   float d=e*1.56-.2-z;
   float s=v*.05*gauss(d*12.);
   vec2 u=normalize(p)*s/aspect;
   col=mix(texture(A,q-u).rgb,texture(B,q+u).rgb,ease(-.015,.015,d));
   col+=s*(mode==10?vec3(1.):(.4+spectrum(d*12.))*5.);
 }else if(mode==7||mode==15){
   col=mix(speed(A,q,v*v),speed(B,q,v*v),ease(.18,.82,f));
   col+=pow(v,8.)*(mode==7?vec3(.81,.73,.64):vec3(.3,.43,.57))*exp(-r*2.8);
 }else if(mode==8){
   float z=sin(38.*(p.y+.25*sin(p.x*6.+T*3.)));
   col=mix(A0,B0,ease(-.01,.01,z+p.x+4.*e-2.));
 }else if(mode==9){
   vec2 u=q*vec2(12,7);float g=length(fract(u)-.5);
   float z=(e*1.44-.01-q.x*.52-.18*h2(floor(u)))-g;
   col=mix(A0,B0,ease(0.,.014,z));
 }else if(mode==11){
   float z=r*(.85+.24*sin(a*19.)+.21*sin(a*39.))-.02;
   col=mix(A0,B0,ease(-.01,.01,e*1.65-.06-z));
 }else if(mode==12){
   float stepper=exp2(floor(v*5.));
   vec2 u=(floor(q*res/stepper)+.5)*stepper/res;
   float g=2.*e-q.y-.75*h2(floor(q*vec2(80,45)));
   col=mix(texture(A,u).rgb,texture(B,u).rgb,ease(.04,.17,g));
 }else if(mode==13){
   float s=p.x*.4+p.y*.42;
   float g=e*2.-.65-s-.6*fract((p.y-p.x*.27)*6.);
   col=mix(A0,B0,ease(-.02,.025,g));
 }else if(mode==14){
   float k=h1(floor(q.y*60.));float d=1.6*e-.5*k-q.y;
   vec2 off=vec2(.12*v*k*gauss(d*7.),0.);
   col=mix(texture(A,q+off).rgb,texture(B,q-off).rgb,ease(-.03,.03,d))+.38*vec3(0,1,1)*gauss(d*44.);
 }else if(mode==18){
   vec2 z=p-vec2(.03,.026);
   float m=length(z)*(.91+.09*n2(vec2(83.*a,0.)));
   float d=1.41*e-.15-m;
   vec2 shift=.059*z*v*(.91+sin(a*26.)*.08);
   col=mix(texture(A,q-shift).rgb,texture(B,q+shift).rgb,ease(-.167,.16,d));
   col+=.39*mix(vec3(1.,.068,.5),vec3(.11,.68,1.),sat(.5+p.x))*gauss(d*32.)*v;
 }else if(mode==19){
   float wave=p.x-.04*T;
   float h=p.y-.35*p.x+.063*abs(sin(16.*wave))+.006*cos(wave*97.);
   float tooth=n2(vec2(wave*134.,4.));
   float gap=2.31*e-1.153+h;
   col=mix(A0,B0,ease(-.027,.016,gap));
   col=mix(col,mix(rgb(0xc81124),rgb(0xfece8a)*(.87+.26*tooth),ease(.021,.026,gap)),v*ease(0.,.004,gap)*ease(.113,.089,gap));
 }else if(mode==20){
   float rad=r*(1.+.142*sin(8.*a-3.33))+.031*fb(p*33.);
   float gap=e*1.66-.216-rad;
   float edge=smoothstep(-.128,.132,gap);
   col=mix(A0,B0,edge);
   col+=vec3(1.,.597,.184)*(.319*gauss(gap*22.)+.062*gauss(gap*6.))*v;
 }else if(mode==17){
   float n=fb(turn*p*vec2(1.7,24.))+.18*fb(turn*p*vec2(7.,119.));
   col=mix(A0,B0,ease(-.03,.04,2.5*e-p.x*.77-n-.65));
 }
 frag=vec4(col,1);
}
