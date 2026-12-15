const vec3 key=vec3(-.520579,.758607,.392169);
float burstTime(float id){return max(0.,T-16.62-(id==0.?.0:h1(id)*.33));}
vec3 potCam(){
 float t0=T-14.;
 float r=6.93-.71*sin(t0*1.7+.54)-1.92*ease(.5,2.48,t0)+1.51*ease(2.57,3.7,t0);
 float a=.28+.54*sin(t0*1.22+.63);
 return vec3(r*sin(a),3.03+1.01*sin(t0*1.67-.97)+1.27*ease(2.11,3.6,t0),r*cos(a));
}
vec3 potAim(){return vec3(.08,1.47+.176*sin(T*3.)+7.48*ease(16.74,18.65,T),0);}
float tiltCam(){return -.125*cos(2.*T-1.)-.18*ease(16.62,18.35,T);}
const float teaLens=1.37;
vec3 potLoc(float id){
 if(id<.1)return vec3(0);
 float i=id-1.;
 float j=mod(i,8.);
 float k=floor(i/8.);
 vec3 h=h3(id);
 float a=(j-3.)*4.83+mod(k,2.)*1.94+.91*sin(T+h.y*6.)+1.93*(h.z-.5);
 return vec3(a,0,-3.7-k*3.18-.87*h.x);
}
