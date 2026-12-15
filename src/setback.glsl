#include "party.inc"
vec3 scene(vec2 p){
 vec3 d=ray(partyFrom(),partyTo(),rot(-roll())*p,optics());
 vec3 sky=mix(rgb(0xff886c),rgb(0xffcf7b),ease(-.31,.058,d.y));
 sky=mix(sky,rgb(0x1aaaca),ease(-.061,.314,d.y+.067*d.x));
 sky=mix(sky,rgb(0x324995),ease(.332,.676,d.y));
 float s=length(d.xy-vec2(-.352,.251));
 sky+=vec3(1.,.781,.48)*(.44*exp(-5.*s)+.782*ease(.149,.138,s));
 sky+=.033*(flick(gl_FragCoord.xy)-.5);
 return sky;
}
