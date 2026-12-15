const vec3 lamp=vec3(.67559,.64139,-.36153);
vec3 carriage(){
 float u=t+.35;
 float x=1.173*sin(1.88*t)*sin(.81*t+.26);
 float y=1.54+2.722*ease(.03,1.42,u)-2.88*ease(1.51,2.46,u)+5.353*ease(2.75,4.6,u);
 return vec3(x,y,2.63-11.27*u-2.6*ease(2.37,4.6,t));
}
vec3 gaze(){
 vec3 c=carriage();
 return c+vec3(-c.x*.79,1.51+2.57*sin(1.53*t-.317)+7.62*ease(2.36,4.55,t),-9.4);
}
float tiltVault(){return .14*sin(2.65*t)*sin(.83*t)+.35*ease(3.08,4.38,t);}
float lensVault(){return .693+.211*sq(cos(t*1.617));}
