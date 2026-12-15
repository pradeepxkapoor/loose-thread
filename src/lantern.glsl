#include "sanctuary.inc"
vec3 scene(vec2 p){
 vec3 rd=ray(carriage(),gaze(),rot(-tiltVault())*p,lensVault());
 vec3 c=mix(vec3(1.217,.895,.738),rgb(0x189fdb),ease(-.2,.59,rd.y));
 return c;
}
