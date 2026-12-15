const vec3 lamp=vec3(-.52667,.79155,.30846);
const vec3 spindle=vec3(0,6.86,-1.665);
float age(){return T-80.;}
float push(){return ease(5.26,6.226,age());}
vec3 partyFrom(){
 float a=age();
 float wide=ease(1.43,4.95,a);
 float m=ease(-.48,1.57,a);
 vec3 front=vec3(-.33*sin(3.5*a)-m*.39,1.739+.973*m,11.7-6.09*m);
 vec3 back=vec3(8.76*sin(1.134*a+1.397),9.41-.762*max(.0,a-4.3),20.57);
 vec3 pos=mix(front,back,wide);
 return mix(pos,spindle+vec3(0.,0.,5.15),push());
}
vec3 partyTo(){
 float a=age();
 return mix(vec3(.16*sin(3.21*a),.657+.426*ease(.34,1.,a)+2.76*ease(1.54,4.82,a),-1.38-2.41*ease(-.53,1.46,a)+3.725*ease(1.52,4.6,a)),spindle,push());
}
float optics(){return .86+.253*ease(2.,4.8,age())+.238*push();}
float roll(){return .184*sin(3.32*age()+1.)*(1.-ease(.8,2.91,age()))-.067*sin(age()*2.023)*ease(1.7,3.41,age())*(1.-push());}
float openLand(){return ease(-.244,1.314,age());}
float foldAngle(){return .99*(1.-openLand());}
vec3 onPage(vec3 p){
 float a=foldAngle();
 float x=abs(fract(p.x/5.+.5)-.5)*5.;
 return vec3(p.x*cos(a),x*sin(a)+p.y,p.z);
}
float bounce(float u){
 float k=sat(u);
 float d=k-1.;
 return 1.+d*d*(2.12*d+1.12);
}
