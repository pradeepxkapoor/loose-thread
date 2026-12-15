#include "train.inc"
vec3 scene(vec2 p){
 vec3 cam=carriageCam();
 vec3 d=ray(cam,carriageAim(),rot(-bank())*p,lens());
 vec3 sky=mix(rgb(0xffbc9a),rgb(0xfff5c9),ease(-.37,.017,d.y));
 sky=mix(sky,rgb(0x2dbbdb),ease(.012,.441,d.y));
 sky=mix(sky,rgb(0x07439b),ease(.26,.887,d.y));
 float n=fb3(vec3(3.,9.,4.)*d+t*.027);
 sky=mix(sky,vec3(.993,.91,.808),ease(.55,.615,n)*ease(.01,.29,d.y));
 return sky;
}
