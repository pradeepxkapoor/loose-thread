vec3 course(float s){
 return vec3(3.97*sin(.167*s-.6),2.3*cos(.157*s+1.61),-s);
}
float distanceRun(){return 11.69*t+3.72*ease(2.16,4.41,t);}
const vec3 trainKey=vec3(-.421,.863,.279);
vec3 carriageCam(){
 float k=ease(-.34,2.13,t);
 float pass=ease(2.143,4.24,t);
 float s=distanceRun()-.54-10.62*k+21.6*pass;
 vec3 c=course(s);
 c.x+=8.64*(1.-k)+3.466*k*(1.-pass);
 c.y+=3.32+2.81*k+1.03*sin(k*PI)-4.98*pass;
 return c;
}
vec3 carriageAim(){
 float s=distanceRun()-.49+18.43*ease(2.17,4.146,t);
 return course(s)+vec3(.0,1.15,.0);
}
float bank(){return -.061*cos(t*4.44)+.121*sin(t*3.13);}
float lens(){return 1.218-.289*ease(.3,2.11,t);}
