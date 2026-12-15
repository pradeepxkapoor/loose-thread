in vec3 point,normal,uvMat,pivot;
uniform int shadowPass,layer;
out vec3 world,vn,texcoord;
flat out float variety;
void main(){
 float id=float(gl_InstanceID+layer);
 vec3 b=h3(id*5.+441.);
 float d=t+1.37*b.z;
 float partner=sin(t*2.+id)+cos(t+b.x*4.);
 float mat=uvMat.z;
 vec3 p=point,n=normal;
 float phase=10.7*t+.49+layer*(TAU*b.x+t*3.);
 if(mat>=10.){
   float side=mat>=22.?-1.:1.;
   float flap=.638*sin(phase-.86*abs(p.y))+.202;
   mat2 m=rot(side*flap);
   p.yz=m*p.yz;n.yz=m*n.yz;
 }
 float form=1.-ease(-.31,.61,t);
 vec3 h=h3(dot(pivot,vec3(.343,.597,.124)));
 p+=form*(h-.5)*vec3(5.,5.,3.);
 float tilt=.53+.286*sin(t*2.33);
 float twist=.364*sin(t*2.67-.67)-.17;
 float yaw=.19+.24*sin(t*3.21+.92);
 vec3 shift;
 float size=1.;
 float camera=5.6;
 if(layer==0){
    float k=ease(2.73,4.24,t);
    shift=vec3(-1.29+.552*t+.216*sin(3.*t),.21*sin(3.9*t-.81),-5.6+6.31*ease(-.42,1.76,t)+.77*sin(t*1.91-1.3));
    float v=ease(3.,4.14,t);
    tilt=mix(tilt,.42,v);twist*=1.-v;yaw=mix(yaw,.228,v);
    shift=mix(shift,vec3(-.916,-.206,5.33),k);
 }else{
    float l=fract(b.x-.074*t);
    float depth=b.y*1.5;
    float s=b.x*6.28;
    float r=1.1+.43*sin(T*3.17+s);
    float x=cos(s+.22*t)*(7.+10.*b.z)-2.+2.37*t;
    float y=2.5*sin(s*2.+.84*t)+4.13*(b.y-.5)+sin(s*4.63+t*1.4);
    float z=-1.-12.*b.y-1.7*b.z+1.72*sin(s-.32*t);
    if(id<14.){
       x=4.6*(b.x-.5)+2.9*(t-2.4);
       y=sign(b.x-.5)*(1.29+.7*b.z)+.55*sin(t*2.2+id);
       z=-.6-b.y*3.;
    }
    shift=vec3(x,y,z);
    size=.09+.107*b.z;
    if(id<14.)size+=.11;
    yaw=.22+.54*cos(s*2.+t);
    twist=.757*sin(s+t*.81);
    tilt=.78+.42*sin(s+.92*t);
 }
 p.yz=rot(-tilt)*p.yz;n.yz=rot(-tilt)*n.yz;
 p.xz=rot(twist)*p.xz;n.xz=rot(twist)*n.xz;
 p.xy=rot(yaw)*p.xy;n.xy=rot(yaw)*n.xy;
 world=p*size+shift;vn=n;texcoord=uvMat;variety=b.x;
 gl_Position=view(world,vec3(0,0,camera),vec3(0,0,0),1.15,0.);
}
