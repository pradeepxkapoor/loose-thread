#include "tea.inc"
vec3 scene(vec2 p){
 vec3 d=ray(potCam(),potAim(),rot(-tiltCam())*p,teaLens);
 vec3 sky=mix(rgb(0xffdfa2),rgb(0xf8756d),ease(-.07,.51,d.y));
 float n=fb(d.xy*vec2(2.,11.)+d.z+T*.083);
 sky+=.224*ease(.39,.65,n);
 sky=mix(sky,rgb(0x383173),ease(.12,.91,d.y)*ease(16.65,18.42,T));
 return sky;
}
